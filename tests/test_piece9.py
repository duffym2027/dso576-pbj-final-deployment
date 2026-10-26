import json
import math
from pathlib import Path
import pyarrow.parquet as pq
from src.artifacts import current
from src.config import load_config
from src.contracts import RunMetadata
from src.views import detail_model,detail_action,display,LIMITATIONS


def test_real_detail_reconciles_saved_evidence():
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
    screening=pq.read_table(run/'screening.parquet');facility=pq.read_table(run/'facility_quarter.parquet')
    metadata=RunMetadata.model_validate_json((run/'metadata.json').read_text())
    assert metadata.quarters==('CY2025Q1','CY2026Q1') and metadata.labor_year==2025
    for c in ('01001','01003','01005'):
        m=detail_model(screening,facility,c)
        for q in m['quarters']:
            rows=[r for r in m['facilities'] if r['quarter']==q['quarter'] and r['valid_days']>0]
            assert abs(math.fsum(r['contract_hours'] for r in rows)-q['contract_hours'])<=1e-9
            assert abs(math.fsum(r['resident_days'] for r in rows)-q['resident_days'])<=1e-9
            assert len(rows)==q['reporting_homes']
        assert {r['soc'] for r in m['labor']}=={'29-1141','29-2061','31-1131'}
    assert detail_model(screening,facility,None) is None
    assert detail_action('01001',frozenset()).kind=='add'
    assert detail_action('01001',{'01001'}).kind=='remove'
    assert detail_action('01001',frozenset()).county_fips=='01001'
    assert display(None)=='unavailable'
    assert all(x in LIMITATIONS for x in ('floor','four months','annual','available recruits','profitability','catchments'))
