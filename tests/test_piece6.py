import json
from pathlib import Path
import pyarrow.parquet as pq
from src.artifacts import current,verify
from src.config import load_config
from src.contracts import validate_table
from src.scoring import percentiles,geometric_score,screening_rows


def fixture(rate=.35,supply=1.):
    counties=[dict(county_fips='01001',county_name='fixture',state='AL',geometry_status='mapped')]
    q=[dict(county_fips='01001',quarter=period,hprd=rate,quality_flags=[],contract_hours=14.,resident_days=40.,reporting_homes=2,observed_providers=2,zero_valid_providers=0,observed_days=2,valid_days=2,excluded_days=0,coverage=1.) for period in ('CY2025Q1','CY2026Q1')]
    areas=[dict(county_fips='01001',area_id='12345',mapping_status='mapped')]
    labor=[dict(area_id='12345',soc=soc,area_name='fixture',status='available',employment=10.,jobs_per_1000=supply,median_hourly_wage=None,employment_status='available',jobs_per_1000_status='available',median_hourly_wage_status='source_marker:*') for soc in ('29-1141','29-2061','31-1131')]
    return counties,q,areas,labor


def test_formula_ties_singleton_and_empty():
    assert geometric_score(25,100)==50
    assert percentiles([1,2,2,4])==[0.,50.,50.,100.]
    assert percentiles([1])==[50.] and percentiles([])==[]
    assert screening_rows(*fixture())[0]['score']==50
    row=screening_rows(*fixture(rate=None))[0]
    assert (row['reference_n'],row['score'],row['score_status'])==(0,None,'no_reference_population')
    args=fixture();args[3][0]['employment']=None
    row=screening_rows(*args)[0]
    assert row['score'] is None and row['area_employment'] is None


def test_real_fixed_scores():
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
    verify(run)
    t=pq.read_table(run/'screening.parquet')
    validate_table('screening',t)
    rows=t.to_pylist()
    assert len(rows)==3223
    assert len({r['reference_n'] for r in rows})==1
    assert rows[0]['reference_n']==sum(r['score'] is not None for r in rows)
    # Repeated area estimates are identical; no county apportionment/summing.
    areas={}
    for r in rows:
        if r['area_id'] in areas:
            assert areas[r['area_id']]==(r['supply_density'],r['area_employment'])
        areas[r['area_id']]=(r['supply_density'],r['area_employment'])
    assert next(r for r in rows if r['county_fips']=='15010')['score'] is None
