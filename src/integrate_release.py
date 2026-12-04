"""Explicit final-team rebuild: original PBJ files plus checked published BLS/geography.

No sources are fetched and no historical bundle is modified. The BLS and geometry
tables are reused from the pinned, previously verified runtime publication; their
values are round-trip checked before PBJ county corrections are incorporated.
"""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

import pyarrow.parquet as pq

from src.artifacts import publish,write_table
from src.config import load_config
from src.contracts import SCHEMA_VERSION,SOCs,TABLES
from src.county_corrections import metadata as correction_metadata
from src.data import connect,literal,normalize_quarter,write_parquet
from src.deployment import FORMAT,FILES,build as deploy
from src.metrics import prepare_measures
from src.scoring import prepare_scores,screening_rows
from src.sources import SourceError,atomic_json,now,sha256

BASELINE='0900d1a2accd16690f8f1aaa4b259a907b9501eb36406a72ef657dad4e8b8cf2'
BASELINE_COMMIT='9e9762d6252521057c696230dffaca2ba25c8b12'


def frozen_reference(root):
    from src.artifacts import digest
    run=root/'deployment'/BASELINE
    manifest=json.loads((run/'manifest.json').read_text())
    if digest(manifest)!=BASELINE or manifest['format']!=FORMAT or set(manifest['artifacts'])!=FILES:
        raise SourceError('Unexpected baseline publication')
    for name,expected in manifest['artifacts'].items():
        if sha256(run/name)!=expected:
            raise SourceError(f'Changed baseline artifact: {name}')
    # Verify the baseline was produced from the known team code, not current code.
    import hashlib
    for name,expected in manifest['code'].items():
        raw=subprocess.check_output(['git','show',f'{BASELINE_COMMIT}:{name}'],cwd=root)
        if hashlib.sha256(raw).hexdigest()!=expected:
            raise SourceError(f'Baseline code differs from recorded team commit: {name}')
    return run,manifest


def reference_tables(run):
    counties=pq.read_table(run/'counties.parquet').to_pylist()
    screening=pq.read_table(run/'screening.parquet').to_pylist()
    mappings=[]
    labor={}
    for r in screening:
        mappings.append(dict(county_fips=r['county_fips'],labor_year=2025,area_id=r['area_id'],
            mapping_status='mapped' if r['area_id'] else ('source_geography_unresolved' if r['geography_status']=='source_geography_unresolved' else 'area_unmatched')))
        for o,soc in SOCs.items():
            if r['area_id'] is None or r[o+'_status']=='missing_source_row':
                continue
            entry=dict(area_id=r['area_id'],soc=soc,labor_year=2025,area_name=r['area_name'],status=r[o+'_status'])
            for field in ('employment','jobs_per_1000','median_hourly_wage'):
                entry[field]=r[o+'_'+field]
                entry[field+'_status']=r[o+'_'+field+'_status']
            key=(entry['area_id'],soc)
            if key in labor and labor[key]!=entry:
                raise SourceError(f'Inconsistent repeated labor estimate {key}')
            labor[key]=entry
    # Independent check that reused BLS/geometry reconstruction preserves all
    # original numeric measures, scores and availability, before any corrections.
    county_quarters=[]
    for r in screening:
        for q in ('CY2025Q1','CY2026Q1'):
            row={'county_fips':r['county_fips'],'quarter':q,'quality_flags':[]}
            row.update({f:r[f+'_'+q] for f in TABLES['county_quarter'].schema.names
                        if f not in ('county_fips','quarter','quality_flags')})
            county_quarters.append(row)
    roundtrip={r['county_fips']:r for r in screening_rows(counties,county_quarters,mappings,list(labor.values()))}
    for r in screening:
        for field,value in r.items():
            if field!='quality_flags' and roundtrip[r['county_fips']][field]!=value:
                raise SourceError(f'Baseline reconstruction mismatch {r["county_fips"]}/{field}')
    return counties,mappings,list(labor.values()),screening


def rebuild(root,pbj_paths):
    config_path=root/'config.yaml'
    config=load_config(config_path)
    baseline,base_manifest=frozen_reference(root)
    counties,mappings,labor,old_screening=reference_tables(baseline)
    source=json.loads((baseline/'source_manifest.json').read_text())
    records={r['source_id']:dict(r) for r in source['sources']}
    for q in config.quarters:
        record=records['pbj_'+q]
        actual=Path(pbj_paths[q]).resolve()
        if sha256(actual)!=record['sha256']:
            raise SourceError(f'{q}: PBJ does not match original recorded source hash')
        record['path']=str(actual)
    source.update(complete=True,config_sha256=sha256(config_path),
        address_county_corrections=correction_metadata(),
        facility_identity=dict(method='Provider ID + quarter; source PROVNAME/CITY; conflicts withheld',
                               historical_labels=True),
        integration_reference=dict(bundle_id=BASELINE,team_commit=BASELINE_COMMIT,
            method='Rebuild both quarters from original hash-verified PBJ; reuse checked published May 2025 OEWS and 2025 Census tables; exact baseline reconstruction passed'))
    source['sources']=list(records.values())
    manifest_path=root/'data/source_manifest.json'
    atomic_json(manifest_path,source)
    states={r['state']:r['county_fips'][:2] for r in counties}
    known={r['county_fips'] for r in counties if r['geometry'] is not None}
    def build_pbj(path):
        report=dict(stage='pbj_final_integration',quarters={},complete=True,
                    address_county_corrections=source['address_county_corrections'],
                    source_hashes_verified=True,
                    coverage='V/U among valid identity/date/geography observations; not calendar completeness')
        con=connect(path/'work.duckdb',root/'data/spill',config.storage.duckdb_memory_gb)
        try:
            for q in config.quarters:
                folder=path/f'quarter={q}'
                folder.mkdir()
                print('Normalizing original PBJ',q,flush=True)
                report['quarters'][q]=normalize_quarter(con,records['pbj_'+q],states,known,folder)
            con.execute(f"CREATE TABLE all_observed AS SELECT * FROM read_parquet({literal(path/'quarter=*'/'observations.parquet')},hive_partitioning=false)")
            moves='''WITH w AS (SELECT provider_id,quarter,count(DISTINCT county_fips)>1 moved_within_quarter FROM all_observed GROUP BY 1,2),
                a AS (SELECT provider_id,count(DISTINCT county_fips)>1 AND count(DISTINCT quarter)>1 moved_across_quarters FROM all_observed GROUP BY 1)
                SELECT o.*,w.moved_within_quarter,a.moved_across_quarters FROM all_observed o
                JOIN w USING(provider_id,quarter) JOIN a USING(provider_id)'''
            write_parquet(con,moves+' ORDER BY provider_id,quarter,county_fips',path/'provider_county_observations.parquet')
            report['moves']=dict(zip(('within_quarter_providers','across_quarters_providers'),con.execute(f'''SELECT count(DISTINCT provider_id) FILTER(WHERE moved_within_quarter),
                count(DISTINCT provider_id) FILTER(WHERE moved_across_quarters) FROM ({moves})''').fetchone()))
        finally:
            con.close()
        (path/'work.duckdb').unlink()
        for q in config.quarters:
            if sha256(Path(records['pbj_'+q]['path']))!=records['pbj_'+q]['sha256']:
                raise SourceError('Raw PBJ changed during preparation')
        atomic_json(path/'quality_report.json',report)
    pbj=publish(config,config_path,'pbj',dict(source_manifest=sha256(manifest_path),
            correction_table=source['address_county_corrections']['sha256']),
            ['data.py','config.py','contracts.py','sources.py','county_corrections.py','facility_identity.py','integrate_release.py'],build_pbj)
    print('PBJ normalization checked',flush=True)
    def build_normalized(path):
        write_table(path,'counties',counties)
        write_table(path,'county_area',mappings)
        write_table(path,'labor',labor)
        original_quality=json.loads((baseline/'quality_report.json').read_text())['geography']
        atomic_json(path/'quality.json',dict(original_quality,method='Reuse prior hash-verified public BLS/geography artifacts',
            baseline_bundle=BASELINE,baseline_roundtrip_all_nonflag_values_equal=True,
            prior_source_hashes={r['source_id']:r['sha256'] for r in source['sources'] if not r['source_id'].startswith('pbj_')},
            county_rows=len(counties),labor_rows=len(labor)))
    normalized=publish(config,config_path,'normalized',dict(pbj=sha256(pbj/'run_manifest.json'),
            baseline_bundle=BASELINE),['normalize.py','integrate_release.py'],build_normalized)
    measures=prepare_measures(config,config_path,pbj,normalized)
    scores=prepare_scores(config,config_path,pbj,normalized,measures,manifest_path)
    target=deploy(config_path)
    from src.deployment import load_deployment
    from src.controls import defaults,resolve
    bundle=load_deployment(config_path)
    assert len(bundle.facilities)==29038
    assert all(r['facility_name'] and r['facility_city'] for r in bundle.facilities.to_pylist())
    audit=dict(baseline=BASELINE,publication=target.name,counties=len(bundle.screening),facility_rows=len(bundle.facilities),
               reference_n=bundle.metadata.reference_n,default_eligible=len(resolve(bundle.screening,defaults(bundle.screening)).eligible_ids),
               baseline_roundtrip='all nonflag values exactly equal',
               pbj_report=json.loads((pbj/'quality_report.json').read_text()),
               measures_acceptance=json.loads((measures/'acceptance.json').read_text()))
    evidence=root/'evidence/final-integration'
    atomic_json(evidence/'rebuild.json',audit)
    print(json.dumps({k:v for k,v in audit.items() if k not in ('pbj_report','measures_acceptance')},indent=2),flush=True)
    return target


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pbj',action='append',required=True,metavar='CY2025Q1=PATH')
    args=parser.parse_args()
    paths=dict(item.split('=',1) for item in args.pbj)
    if set(paths)!={'CY2025Q1','CY2026Q1'}:
        parser.error('Provide each PBJ quarter once')
    rebuild(Path(__file__).resolve().parents[1],paths)


if __name__=='__main__':
    main()
