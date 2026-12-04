import csv
from datetime import datetime,timezone
import io
import json
from pathlib import Path
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq
from src.artifacts import current
from src.config import load_config
from src.contracts import Action,RunMetadata,EXPORT_COLUMNS,EXPORT_SCHEMA
from src.controls import defaults,resolve
from src.shortlist import update_shortlist,export_shortlist


def test_real_shortlist_and_full_csv_roundtrip():
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
    t=pq.read_table(run/'screening.parquet');controls=resolve(t,defaults(t));s=controls.state
    ids=[r['county_fips'] for r in t.to_pylist() if r['county_fips'] in controls.eligible_ids and r['county_fips'].startswith('0')][:2]
    ids=[next(c for c in ids if c!='06055'),'06055']  # real Napa missing wage, retained as eligible
    assert len(ids)==2
    for c in ids+ids:
        s=update_shortlist(s,Action(kind='add',county_fips=c),controls.eligible_ids)
    assert len(s.shortlist)==2
    assert update_shortlist(s,Action(kind='add',county_fips='15010'),controls.eligible_ids).shortlist==s.shortlist
    filtered=resolve(t,s,Action(kind='set_filters',states=frozenset()))
    s=filtered.state
    m=RunMetadata.model_validate_json((run/'metadata.json').read_text())
    source=json.loads((run/'source_manifest.json').read_text());quality=json.loads((run/'quality_report.json').read_text())
    when=datetime(2026,10,26,tzinfo=timezone.utc)
    out=export_shortlist(s,t,filtered,m,source,quality,when)
    assert out.shortlist.schema==EXPORT_SCHEMA and len(out.shortlist)==2
    csv_rows=list(csv.DictReader(io.StringIO(out.csv_bytes.decode())))
    assert tuple(csv_rows[0])==EXPORT_COLUMNS
    # Independently require the one-shot evidence/provenance fields, not only a row count.
    required={'county_fips','county_name','state','score','delta','supply_density','area_employment','area_id','area_name','labor_year','reference_n','current_filter_eligible','exclusion_reasons','active_states','demand_min','min_homes','mode','source_manifest_hash','exported_at_utc','demand_percentile','supply_percentile'}
    for q in ('CY2025Q1','CY2026Q1'):
        required.update(f+'_'+q for f in ('hprd','contract_hours','resident_days','reporting_homes','coverage','observed_days','valid_days','excluded_days','observed_providers','zero_valid_providers'))
    for o in ('rn','lpn','cna'):
        for f in ('employment','jobs_per_1000','median_hourly_wage'):
            required.update((o+'_'+f,o+'_'+f+'_status'))
        required.add(o+'_status')
    assert required<=set(EXPORT_COLUMNS)
    types={f.name:(pa.string() if pa.types.is_list(f.type) else f.type) for f in EXPORT_SCHEMA}
    back=pacsv.read_csv(pa.BufferReader(out.csv_bytes),convert_options=pacsv.ConvertOptions(column_types=types,strings_can_be_null=True))
    assert back['county_fips'].to_pylist()==[r['county_fips'] for r in out.shortlist.to_pylist()]
    assert all(c.startswith('0') for c in back['county_fips'].to_pylist())
    for f in EXPORT_SCHEMA:
        if pa.types.is_list(f.type):
            assert [json.loads(x) for x in back[f.name].to_pylist()]==out.shortlist[f.name].to_pylist()
        else:
            assert back[f.name].to_pylist()==out.shortlist[f.name].to_pylist()
    assert any(out.shortlist[o+'_median_hourly_wage'].null_count for o in ('rn','lpn','cna'))
    assert all(json.loads(r['exclusion_reasons']) for r in csv_rows)
    adjacent=json.loads(out.metadata_json_bytes)
    assert adjacent['run']['source_manifest_hash']==m.source_manifest_hash
    assert adjacent['quality_report']==quality
    public=adjacent['source_manifest']
    assert public['mode']==source['mode']
    assert len(public['sources'])==len(source['sources'])
    for actual,original in zip(public['sources'],source['sources']):
        assert actual['source_id']==original['source_id']
        assert actual['sha256']==original['sha256']
        assert actual['version']==original['version']
        from pathlib import PureWindowsPath
        assert actual['filename']==original.get('filename',PureWindowsPath(original.get('path','')).name)
        assert 'path' not in actual and 'inventory' not in actual
    assert '/Users/' not in out.metadata_json_bytes.decode()
    assert adjacent['settings']['active_states']==[]
    cleared=update_shortlist(s,Action(kind='clear'),filtered.eligible_ids)
    assert export_shortlist(cleared,t,filtered,m,source,quality,when).csv_bytes is None
    removed=update_shortlist(s,Action(kind='remove',county_fips=ids[0]),filtered.eligible_ids)
    assert len(removed.shortlist)==1
    assert update_shortlist(removed,Action(kind='remove',county_fips=ids[0]),filtered.eligible_ids)==removed
