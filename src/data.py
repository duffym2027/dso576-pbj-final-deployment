"""Piece 3 only: bounded PBJ normalization; no measures, labor transforms or UI.

CMS July 2023 technical specifications, Table 1 (p4): PROVNUM is six
characters, not six digits. Sections 3b/4 explicitly allow extreme daily
values; quarterly all-nursing bounds must not be repurposed as daily or
three-contract-column trimming thresholds.
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from src.contracts import SCHEMA_VERSION, METRIC_VERSION, TABLES, REJECTION_STAGES
from src.sources import PBJ_COLUMNS, SourceError, atomic_json, now, sha256
from src.county_corrections import corrections, metadata as correction_metadata
from src.facility_identity import identity_sql

CMS_SPEC = 'https://data.cms.gov/sites/default/files/2023-06/PBJ_PUF_Documentation_July_2023.pdf'
NORMALIZATION_VERSION = 'pbj-3-v2-address-identities'


def literal(value):
    return "'" + str(value).replace("'", "''") + "'"


def identifier(value):
    return '"' + value.replace('"', '""') + '"'


def stream_utf8(source, encoding, target):
    """Strict bounded transcode; the original never opens for writing."""
    with Path(source).open(encoding=encoding, errors='strict', newline='') as src:
        with target.open('w', encoding='utf-8', newline='') as dest:
            shutil.copyfileobj(src, dest, length=1024 * 1024)


def connect(path, spill, memory_gb):
    spill.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(path))
    con.execute(f"SET memory_limit={literal(str(memory_gb) + 'GB')}")
    con.execute(f'SET temp_directory={literal(spill)}')
    con.execute('SET threads=2')
    con.execute('SET preserve_insertion_order=false')
    return con


def write_parquet(con, sql, path, schema=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if schema is None:
        con.execute(f'COPY ({sql}) TO {literal(path)} (FORMAT PARQUET, COMPRESSION ZSTD)')
    else:
        # Enforce the nonnullable canonical Arrow schema one bounded batch at a time.
        with pq.ParquetWriter(path, schema, compression='zstd') as writer:
            for batch in con.sql(sql).to_arrow_reader(batch_size=65536):
                table = pa.Table.from_batches([batch]).cast(schema)
                if any(table[f.name].null_count for f in schema if not f.nullable):
                    raise SourceError('Null in canonical daily output')
                writer.write_table(table)


def normalize_quarter(con, record, states, known_counties, out):
    """SQL does deduplication, rejection stages, flags and coverage in bounded storage."""
    quarter = record['version']
    utf8 = out / 'decoded.csv'
    stream_utf8(record['path'], record['encoding'], utf8)
    with utf8.open(encoding='utf-8', newline='') as f:
        header = next(csv.reader(f, strict=True), [])
    if len(header) != len(set(header)) or not set(PBJ_COLUMNS.values()) <= set(header):
        raise SourceError(f'{quarter}: missing/duplicate PBJ headers')
    con.execute('DROP TABLE IF EXISTS raw')
    con.execute(f"CREATE TABLE raw AS SELECT * FROM read_csv({literal(utf8)}, header=true, all_varchar=true, strict_mode=true, null_padding=false, nullstr='', max_line_size=1048576)")
    cols = [r[0] for r in con.execute('DESCRIBE raw').fetchall()]
    if not set(PBJ_COLUMNS.values()) <= set(cols):
        raise SourceError(f'{quarter}: missing PBJ columns')
    raw_rows, raw_providers = con.execute('SELECT count(*), count(DISTINCT PROVNUM) FROM raw').fetchone()
    con.execute('CREATE OR REPLACE TABLE unique_raw AS SELECT DISTINCT * FROM raw')
    unique_rows = con.execute('SELECT count(*) FROM unique_raw').fetchone()[0]
    conflicts = con.execute('SELECT PROVNUM, WorkDate, count(*) n FROM unique_raw GROUP BY ALL HAVING n>1 ORDER BY 1,2 LIMIT 20').fetchall()
    if conflicts:
        raise SourceError(f'{quarter}: conflicting duplicates (provider, source date, variants): {conflicts}')
    write_parquet(con,f'SELECT *, {literal(quarter)} AS quarter FROM ({identity_sql(cols)})',out/'facility_identity.parquet')
    state_case = 'CASE STATE ' + ' '.join(f'WHEN {literal(s)} THEN {literal(v)}' for s,v in sorted(states.items())) + ' END'
    con.execute(f'''CREATE OR REPLACE TABLE typed AS SELECT
        PROVNUM provider_id, STATE state, CY_Qtr source_quarter, WorkDate source_date,
        COUNTY_FIPS county_component, {literal(quarter)} AS quarter,
        CASE WHEN regexp_full_match(WorkDate, '[0-9]{{8}}') THEN try_strptime(WorkDate, '%Y%m%d')::DATE END work_date,
        {state_case} || lpad(COUNTY_FIPS, 3, '0') county_fips,
        try_cast(MDScensus AS DOUBLE) census,
        try_cast(Hrs_RN_ctr AS DOUBLE) rn_ctr, try_cast(Hrs_LPN_ctr AS DOUBLE) lpn_ctr,
        try_cast(Hrs_CNA_ctr AS DOUBLE) cna_ctr FROM unique_raw''')
    address_rows=corrections()
    con.register('reviewed_counties',pa.Table.from_pylist(address_rows))
    con.execute('''CREATE OR REPLACE TABLE typed AS
        SELECT t.* EXCLUDE(county_fips),t.county_fips source_county_fips,
               coalesce(c.county_fips,t.county_fips) county_fips
        FROM typed t LEFT JOIN reviewed_counties c USING(provider_id)''')
    corrected=con.execute('SELECT count(DISTINCT provider_id) FROM typed WHERE county_fips IS DISTINCT FROM source_county_fips').fetchone()[0]
    write_parquet(con,'''SELECT DISTINCT provider_id,quarter,source_county_fips,county_fips
        FROM typed WHERE county_fips IS DISTINCT FROM source_county_fips ORDER BY provider_id''',out/'county_corrections.parquet')
    con.execute('CREATE OR REPLACE TABLE county_codes(code VARCHAR PRIMARY KEY)')
    con.executemany('INSERT INTO county_codes VALUES (?)', [(x,) for x in sorted(known_counties)])
    flags = {
        'invalid_provider': "provider_id IS NULL OR length(provider_id)<>6 OR trim(provider_id)<>provider_id",
        'invalid_date': f"work_date IS NULL OR year(work_date)<>{int(quarter[2:6])} OR month(work_date) NOT BETWEEN 1 AND 3 OR source_quarter IS DISTINCT FROM {literal(quarter[2:])}",
        'invalid_geography': "county_fips IS NULL OR NOT coalesce(regexp_full_match(county_component, '[0-9]{1,3}'),false) OR county_component IN ('0','00','000')",
        'invalid_census': 'census IS NULL OR NOT isfinite(census) OR census<=0',
        'invalid_rn_ctr': 'rn_ctr IS NULL OR NOT isfinite(rn_ctr) OR rn_ctr<0',
        'invalid_lpn_ctr': 'lpn_ctr IS NULL OR NOT isfinite(lpn_ctr) OR lpn_ctr<0',
        'invalid_cna_ctr': 'cna_ctr IS NULL OR NOT isfinite(cna_ctr) OR cna_ctr<0',
    }
    con.execute('CREATE OR REPLACE TABLE checked AS SELECT *, ' + ', '.join(f'({sql}) {name}' for name,sql in flags.items()) + ' FROM typed')
    con.execute('''CREATE OR REPLACE TABLE ledger AS SELECT *,
        CASE WHEN invalid_provider THEN 'identity' WHEN invalid_date THEN 'date'
        WHEN invalid_geography THEN 'geography' WHEN invalid_census THEN 'census'
        WHEN invalid_rn_ctr OR invalid_lpn_ctr OR invalid_cna_ctr THEN 'contract_hours' ELSE 'accepted' END first_rejection_stage,
        CASE WHEN invalid_geography THEN 'invalid_code'
        WHEN county_fips IN (SELECT code FROM county_codes) THEN 'source_identity_matched'
        ELSE 'source_geography_unresolved' END geography_status,
        list_filter([''' + ', '.join(f"CASE WHEN {name} THEN '{name}' END" for name in flags) + ''',
        CASE WHEN NOT invalid_geography AND county_fips NOT IN (SELECT code FROM county_codes) THEN 'source_geography_unresolved' END,
        CASE WHEN isfinite(census) AND census>0 AND census<>trunc(census) THEN 'noninteger_census' END], lambda x: x IS NOT NULL) quality_flags
        FROM checked''')
    # Persist only exclusions/flags; source key/text and all reasons remain auditable.
    write_parquet(con, '''SELECT provider_id, source_date, source_quarter, state, county_component,
        county_fips, quarter, first_rejection_stage, geography_status, quality_flags,
        census, rn_ctr, lpn_ctr, cna_ctr FROM ledger
        WHERE first_rejection_stage<>'accepted' OR len(quality_flags)>0 ORDER BY provider_id, source_date''', out/'quality_rows.parquet')
    write_parquet(con, '''SELECT provider_id, work_date, county_fips, state, quarter,
        census, rn_ctr, lpn_ctr, cna_ctr FROM ledger WHERE first_rejection_stage='accepted'
        ORDER BY provider_id, work_date''', out/'pbj_daily.parquet', TABLES['pbj_daily'].schema)
    # U includes all valid identities/dates/geography even if every measure is excluded.
    con.execute('''CREATE OR REPLACE TABLE observed AS SELECT * FROM ledger
        WHERE first_rejection_stage IN ('accepted','census','contract_hours')''')
    con.execute('''CREATE OR REPLACE TABLE evidence AS SELECT provider_id, county_fips, quarter,
        count(*)::BIGINT observed_days, count(*) FILTER (WHERE first_rejection_stage='accepted')::BIGINT valid_days,
        count(*) FILTER (WHERE first_rejection_stage<>'accepted')::BIGINT excluded_days,
        bool_or(geography_status='source_geography_unresolved') source_geography_unresolved,
        bool_or(list_contains(quality_flags,'noninteger_census')) noninteger_census
        FROM observed GROUP BY ALL''')
    write_parquet(con, 'SELECT * FROM evidence ORDER BY provider_id, county_fips', out/'observations.parquet')
    counts = dict(con.execute('SELECT first_rejection_stage, count(*) FROM ledger GROUP BY 1').fetchall())
    reasons = {f: con.execute(f'SELECT count(*) FROM ledger WHERE {f}').fetchone()[0] for f in flags}
    observed, valid, observed_providers, valid_providers, counties = con.execute('''SELECT count(*), count(*) FILTER (WHERE first_rejection_stage='accepted'),
        count(DISTINCT provider_id), count(DISTINCT provider_id) FILTER (WHERE first_rejection_stage='accepted'), count(DISTINCT county_fips) FROM observed''').fetchone()
    wholly = con.execute('SELECT count(*) FROM (SELECT provider_id FROM observed GROUP BY 1 HAVING count(*) FILTER (WHERE first_rejection_stage=\'accepted\')=0)').fetchone()[0]
    unresolved = con.execute("SELECT county_fips, count(*), count(DISTINCT provider_id) FROM observed WHERE geography_status='source_geography_unresolved' GROUP BY 1 ORDER BY 1").fetchall()
    zero_hours = con.execute("SELECT count(*) FROM ledger WHERE first_rejection_stage='accepted' AND rn_ctr=0 AND lpn_ctr=0 AND cna_ctr=0").fetchone()[0]
    assert raw_rows == raw_rows-unique_rows + sum(counts.values())
    assert observed == valid + counts.get('census',0) + counts.get('contract_hours',0)
    utf8.unlink()
    return dict(raw_rows=raw_rows, raw_distinct_providers=raw_providers,
                exact_duplicate_rows=raw_rows-unique_rows, deduplicated_rows=unique_rows,
                rejection_stages={s:counts.get(s,0) for s in REJECTION_STAGES}, reason_counts=reasons,
                valid_days=valid, observed_days=observed, excluded_days=observed-valid,
                observed_providers=observed_providers, valid_providers=valid_providers,
                zero_valid_providers=wholly, observed_counties=counties, valid_zero_contract_days=zero_hours,
                unresolved_geography=[dict(county_fips=c,observed_days=n,providers=p) for c,n,p in unresolved],
                noninteger_census_flagged=con.execute("SELECT count(*) FROM ledger WHERE list_contains(quality_flags,'noninteger_census')").fetchone()[0],
                address_county_corrections=corrected,reconciliation_passed=True)


def normalize_pbj(config, config_path, manifest_path):
    manifest_path = Path(manifest_path)
    manifest = json.loads(manifest_path.read_text())
    if not manifest.get('complete') or manifest['mode'] != config.mode or manifest['config_sha256'] != sha256(config_path):
        raise SourceError('Source manifest incomplete or config/mode mismatch; rerun Piece 2 inventory explicitly.')
    records = {r['source_id']:r for r in manifest['sources']}
    # Validate the existing inventory rather than re-running BLS acquisition/inspection.
    for r in records.values():
        if r['status'] != 'available' or sha256(Path(r['path'])) != r['sha256']:
            raise SourceError(f"Source changed/missing: {r['source_id']}; rerun source inventory.")
    key_inputs = dict(config=config.model_dump(mode='json'), sources={k:r['sha256'] for k,r in records.items()},
                      manifest_sha256=sha256(manifest_path), schema=SCHEMA_VERSION, metric=METRIC_VERSION,
                      normalization=NORMALIZATION_VERSION,
                      address_county_corrections=correction_metadata(),
                      code={f:sha256(Path(__file__).with_name(f)) for f in ('data.py','config.py','contracts.py','sources.py','county_corrections.py','facility_identity.py')})
    key = hashlib.sha256(json.dumps(key_inputs,sort_keys=True).encode()).hexdigest()
    root = config.resolve_path(config.storage.processed,config_path)/config.mode/'pbj'
    run = root/key
    pointer = root/'current.json'
    if (run/'run_manifest.json').is_file():
        saved = json.loads((run/'run_manifest.json').read_text())
        if saved.get('complete') and all((run/f).is_file() and sha256(run/f)==h for f,h in saved['artifacts'].items()):
            atomic_json(pointer,dict(run=key,manifest='run_manifest.json'))
            atomic_json(manifest_path.parent/'quality_report.json',json.loads((run/'quality_report.json').read_text()))
            return run, True
        raise SourceError(f'Corrupt existing artifacts at {run}; preserve for inspection and remove explicitly before rebuild.')
    root.mkdir(parents=True,exist_ok=True)
    spill = config.resolve_path(config.storage.spill,config_path)
    with tempfile.TemporaryDirectory(prefix='.pbj-',dir=root) as tmp:
        stage = Path(tmp)
        con = connect(stage/'work.duckdb',spill,config.storage.duckdb_memory_gb)
        report = dict(stage='piece3_pbj_only', mode=config.mode, run_key=key, quarters={},
                      cms_documentation=CMS_SPEC, provider_validation='CMS Table 1: six characters; preserve text, reject blank/outer whitespace, no digits-only assumption',
                      geography_policy='Malformed/zero county components or unknown states rejected; unmatched nonzero codes retained unresolved, never relocated.',
                      outliers=dict(policy='Flag noninteger census; retain finite positive values. No trimming.',
                                    advisory_range='No source-defined daily three-contract-hour or census upper cutoff. CMS quarterly all-nursing bounds do not apply to these daily contract fields.'),
                      coverage='U=deduplicated valid identity/date/geography days before measure exclusions; V=accepted days; not calendar completeness')
        try:
            for q in config.quarters:
                output = stage/f'quarter={q}'
                output.mkdir()
                report['quarters'][q] = normalize_quarter(con,records[f'pbj_{q}'],{s:v for s,v in records['states']['inventory']['identities'].items() if s in config.scope},records['counties']['inventory']['identities'],output)
            evidence = str(stage/'quarter=*'/'observations.parquet')
            con.execute(f"CREATE TABLE all_observed AS SELECT * FROM read_parquet({literal(evidence)}, hive_partitioning=false)")
            # Flags use observed days so measure exclusions cannot hide a county-code change.
            moves_sql = '''WITH within_q AS (SELECT provider_id, quarter, count(DISTINCT county_fips)>1 moved_within_quarter
                FROM all_observed GROUP BY 1,2), across AS (SELECT provider_id, count(DISTINCT county_fips)>1 AND count(DISTINCT quarter)>1 moved_across_quarters
                FROM all_observed GROUP BY 1)
                SELECT a.*, w.moved_within_quarter, b.moved_across_quarters FROM all_observed a
                JOIN within_q w USING(provider_id,quarter) JOIN across b USING(provider_id)'''
            write_parquet(con,moves_sql+' ORDER BY provider_id,quarter,county_fips',stage/'provider_county_observations.parquet')
            report['moves'] = dict(zip(('within_quarter_providers','across_quarters_providers'),con.execute(f'''SELECT count(DISTINCT provider_id) FILTER (WHERE moved_within_quarter),
                count(DISTINCT provider_id) FILTER (WHERE moved_across_quarters) FROM ({moves_sql})''').fetchone()))
            for r in records.values():
                if sha256(Path(r['path'])) != r['sha256']:
                    raise SourceError(f"Raw source changed during normalization: {r['source_id']}")
            report['all_source_hashes_unchanged'] = True
        except Exception as exc:
            report.update(complete=False,error=str(exc))
            atomic_json(root/'failures'/f'{key}.json', report)
            raise
        finally:
            con.close()
        (stage/'work.duckdb').unlink()
        report['complete'] = True
        atomic_json(stage/'quality_report.json',report)
        artifacts = {str(p.relative_to(stage)):sha256(p) for p in sorted(stage.rglob('*')) if p.is_file()}
        atomic_json(stage/'run_manifest.json',dict(complete=True,stage='piece3_pbj_only',run_key=key,
                    completed_at_utc=now(),inputs=key_inputs,artifacts=artifacts))
        stage.rename(run)
    atomic_json(pointer,dict(run=key,manifest='run_manifest.json'))
    atomic_json(manifest_path.parent/'quality_report.json',report)
    return run, False
