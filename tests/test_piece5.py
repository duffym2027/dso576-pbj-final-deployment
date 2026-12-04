import json
from pathlib import Path
import duckdb
import pyarrow as pa
import pyarrow.parquet as pq
from src.metrics import aggregate,change
from src.config import load_config
from src.contracts import TABLES,validate_table
from src.artifacts import current,verify


def test_sums_coverage_missing_and_movers(tmp_path):
    from datetime import date
    daily=[]
    observations=[]
    # A: 8/10 days from two homes; B: wholly excluded; C: no observations.
    for p,c,n,census,hours in [('015009','01001',4,2.5,.5),('015010','01001',4,7.5,3.),('015009','01003',2,10.,0.)]:
        for i in range(n):
            daily.append(dict(provider_id=p,work_date=date(2025,1,i+1+(10 if c=='01003' else 0)),county_fips=c,state='AL',quarter='CY2025Q1',census=census,rn_ctr=hours,lpn_ctr=0.,cna_ctr=0.))
        observations.append(dict(provider_id=p,county_fips=c,quarter='CY2025Q1',observed_days=n+(1 if c=='01001' else 0),valid_days=n,moved_within_quarter=p=='015009',moved_across_quarters=False))
    observations.append(dict(provider_id='015011',county_fips='01005',quarter='CY2025Q1',observed_days=2,valid_days=0))
    p=tmp_path/'daily.parquet'
    pq.write_table(pa.Table.from_pylist(daily,schema=TABLES['pbj_daily'].schema),p)
    with duckdb.connect() as con:
        facility,county=aggregate(con,p,observations,{'01001','01003','01005','01007'},('CY2025Q1','CY2026Q1'))
    lookup={(r['county_fips'],r['quarter']):r for r in county}
    a=lookup['01001','CY2025Q1']
    assert (a['contract_hours'],a['resident_days'],a['hprd'],a['reporting_homes'])==(14,40,.35,2)
    assert a['coverage']==.8
    b=lookup['01005','CY2025Q1']
    assert (b['coverage'],b['reporting_homes'],b['hprd'],b['zero_valid_providers'])==(0,0,None,1)
    assert lookup['01007','CY2025Q1']['coverage'] is None
    assert lookup['01001','CY2026Q1']['hprd'] is None
    assert lookup['01003','CY2025Q1']['valid_days']==2
    assert change(.25,.35)==(.35-.25,.25)
    assert change(None,.35)==(None,None)


def test_real_measures():
    run=current(load_config('config.yaml'),Path('config.yaml'),'measures')
    verify(run)
    for name in ('facility_quarter','county_quarter'):
        validate_table(name,pq.read_table(run/f'{name}.parquet'))
    report=json.loads((run/'acceptance.json').read_text())
    assert report['passed'] and len(report['independent_direct_sql'])==6
    assert report['county_rows']==6446
    assert report['observed_days']==2613420
    assert report['valid_days']==2612447


def test_reconciliation_selects_actual_observed_counties():
    from src.metrics import reconciliation_counties
    q=('CY2025Q1','CY2026Q1')
    lookup={(c,period):{'hprd':.1 if c in ('06055','27109','28075') else None} for c in ('01001','06055','27109','28075') for period in q}
    assert reconciliation_counties(lookup,q)==['06055','27109','28075']
    assert reconciliation_counties({('01001',p):{'hprd':None} for p in q},q)==[]


def test_all_three_contract_occupations_and_sum_before_division(tmp_path):
    from datetime import date
    daily=[dict(provider_id=p,county_fips='01001',quarter='CY2025Q1',state='AL',work_date=date(2025,1,1),
                census=c,rn_ctr=rn,lpn_ctr=lpn,cna_ctr=cna)
           for p,c,rn,lpn,cna in [('015001',10.,1.,2.,3.),('015002',30.,4.,5.,6.)]]
    path=tmp_path/'all_licenses.parquet'
    pq.write_table(pa.Table.from_pylist(daily,schema=TABLES['pbj_daily'].schema),path)
    obs=[dict(provider_id=r['provider_id'],county_fips='01001',quarter='CY2025Q1',observed_days=1,valid_days=1) for r in daily]
    with duckdb.connect() as con:
        facilities,counties=aggregate(con,path,obs,{'01001'},('CY2025Q1',))
    r=counties[0]
    assert r['contract_hours']==21.  # RN 5 + LPN 7 + CNA 9.
    assert r['resident_days']==40.
    assert r['hprd']==.525  # 21/40, not the average of the two home rates.
    assert r['reporting_homes']==2
