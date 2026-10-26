import json
from pathlib import Path

import pytest
import pyarrow.parquet as pq
from src.normalize import estimate, area_rows
from src.artifacts import current,verify
from src.config import load_config
from src.contracts import validate_table
from src.sources import inspect_definitions, SourceError

@pytest.mark.parametrize('raw,status',[('**','source_marker:**'),('*','source_marker:*'),('#','source_marker:#'),(None,'missing'),('-1','invalid:negative'),('inf','invalid:nonfinite'),('nan','invalid:nonfinite')])
def test_field_unavailable(raw,status):
    assert estimate(raw)==(None,status)


def test_zero_and_unmatched():
    assert estimate('0')==(0.,'available')
    rows=area_rows({'01001','01003','15010'},{'01001':{'area_id':'12345'}},{'15010'})
    assert rows[1]['mapping_status']=='area_unmatched'
    assert rows[2]['mapping_status']=='source_geography_unresolved'
    assert rows[2]['area_id'] is None


def test_real_piece4():
    cfg=load_config('config.yaml')
    run=current(cfg,Path('config.yaml'),'normalized')
    verify(run)
    for name in ('labor','county_area','counties'):
        validate_table(name,pq.read_table(run/f'{name}.parquet'))
    report=json.loads((run/'quality.json').read_text())
    assert report['geometry_counties']==3222
    assert report['counties']==report['county_area_rows']==3223
    assert report['labor_rows']==1575
    assert report['geometry_fips_preserved'] and report['geometry_topology_preserved']
    assert report['ct_nine'] and report['ak_changes'] and report['pr_78']
    assert report['unresolved']==['15010']
    assert len(report['cross_state_areas'])==43
    assert report['field_status_counts']['employment']['source_marker:**']==8
    mapping=pq.read_table(run/'county_area.parquet').to_pylist()
    keys=[r['county_fips'] for r in mapping]
    assert len(keys)==len(set(keys))  # one lookup cannot multiply PBJ days
