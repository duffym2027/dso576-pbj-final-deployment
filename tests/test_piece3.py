import csv
import json
from pathlib import Path

import duckdb
import pyarrow.parquet as pq
import pytest

from src.config import load_config
from src.contracts import validate_table
from src.data import connect, normalize_pbj, normalize_quarter, stream_utf8
from src.sources import PBJ_COLUMNS, SourceError, sha256

ROOT = Path(__file__).resolve().parents[1]


def row(**kwargs):
    values = dict(PROVNUM='015009', STATE='AL', COUNTY_FIPS='001', CY_Qtr='2025Q1',
                  WorkDate='20250101', MDScensus='10', Hrs_RN_ctr='0', Hrs_LPN_ctr='0', Hrs_CNA_ctr='0')
    return values | kwargs


def source(tmp, rows, q='CY2025Q1', encoding='cp1252'):
    p = tmp / f'{q}.csv'
    with p.open('w',encoding=encoding,newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return dict(path=str(p),version=q,encoding=encoding)


def execute(tmp, rows):
    record=source(tmp,rows)
    before=sha256(Path(record['path']))
    out=tmp/'out'
    out.mkdir()
    con=connect(tmp/'test.duckdb',tmp/'spill',0.25)
    try:
        report=normalize_quarter(con,record,{'AL':'01'},{'01001','01003'},out)
    finally:
        con.close()
    assert sha256(Path(record['path']))==before
    daily=pq.read_table(out/'pbj_daily.parquet')
    validate_table('pbj_daily',daily)
    return report,daily.to_pylist(),pq.read_table(out/'observations.parquet').to_pylist()


def test_identity_encoding_exact_duplicates_and_zero(tmp_path):
    r=row(PROVNAME='Café')
    report,daily,obs=execute(tmp_path,[r,r,row(PROVNUM='01A001',WorkDate='20250102')])
    assert report['exact_duplicate_rows']==1
    assert report['raw_rows']==3 and report['observed_days']==2
    assert report['valid_zero_contract_days']==2
    assert daily[0]['county_fips']=='01001' and daily[0]['provider_id']=='015009'
    assert {x['provider_id'] for x in daily}=={'015009','01A001'}
    assert sum(x['observed_days'] for x in obs)==2


@pytest.mark.parametrize('patch',[{'PROVNAME':'B'},{'COUNTY_FIPS':'003'},{'Hrs_RN_ctr':'1'}])
def test_conflicts_include_changes_to_nonmeasure_columns(tmp_path,patch):
    with pytest.raises(SourceError,match='conflicting duplicates'):
        execute(tmp_path,[row(PROVNAME='A'),row(**({'PROVNAME':'A'} | patch))])


@pytest.mark.parametrize('patch,stage',[
    ({'PROVNUM':'15009'},'identity'),({'PROVNUM':''},'identity'),
    ({'WorkDate':'20250230'},'date'),({'WorkDate':'20250401'},'date'),
    ({'WorkDate':'2025011'},'date'),({'CY_Qtr':'2026Q1'},'date'),
    ({'STATE':'XX'},'geography'),({'COUNTY_FIPS':'1234'},'geography'),
    ({'COUNTY_FIPS':'000'},'geography'),({'COUNTY_FIPS':'A01'},'geography'),
    ({'MDScensus':''},'census'),({'MDScensus':'0'},'census'),
    ({'MDScensus':'-1'},'census'),({'MDScensus':'inf'},'census'),
    ({'Hrs_RN_ctr':''},'contract_hours'),({'Hrs_LPN_ctr':'-1'},'contract_hours'),
    ({'Hrs_CNA_ctr':'NaN'},'contract_hours'),({'Hrs_CNA_ctr':'inf'},'contract_hours'),
])
def test_rejections(tmp_path,patch,stage):
    report,daily,obs=execute(tmp_path,[row(**patch)])
    assert report['rejection_stages'][stage]==1
    assert not daily
    assert report['observed_days']==int(stage in {'census','contract_hours'})
    assert report['zero_valid_providers']==int(stage in {'census','contract_hours'})


def test_first_rejection_and_multiple_flags(tmp_path):
    report,_,_=execute(tmp_path,[row(MDScensus='0',Hrs_RN_ctr='-1')])
    assert report['rejection_stages']['census']==1
    assert report['rejection_stages']['contract_hours']==0
    assert report['reason_counts']['invalid_rn_ctr']==1


def test_unmatched_is_retained_and_outlier_not_trimmed(tmp_path):
    report,daily,_=execute(tmp_path,[row(COUNTY_FIPS='999',MDScensus='1.5',Hrs_RN_ctr='1000000')])
    assert report['valid_days']==1 and daily[0]['rn_ctr']==1000000
    assert report['unresolved_geography']==[dict(county_fips='01999',observed_days=1,providers=1)]
    assert report['noninteger_census_flagged']==1


def test_strict_transcoding_utf8_and_errors(tmp_path):
    r=source(tmp_path,[row(PROVNAME='Café')],encoding='utf-8')
    stream_utf8(r['path'],'utf-8',tmp_path/'decoded')
    assert 'Café' in (tmp_path/'decoded').read_text(encoding='utf-8')
    Path(r['path']).write_bytes(b'\x81')
    with pytest.raises(UnicodeError):
        stream_utf8(r['path'],'cp1252',tmp_path/'decoded')


def test_moves_coverage_atomic_run_and_idempotence(tmp_path):
    config_path=tmp_path/'config.yaml'
    config_path.write_bytes((ROOT/'config.yaml').read_bytes())
    cfg=load_config(config_path)
    r1=source(tmp_path,[row(),row(WorkDate='20250102',COUNTY_FIPS='003'),
        row(WorkDate='20250103',COUNTY_FIPS='003'),row(PROVNUM='015010',MDScensus='0')])
    r2=source(tmp_path,[row(WorkDate='20260101',CY_Qtr='2026Q1',COUNTY_FIPS='003'),row(PROVNUM='GU0001',STATE='GU',WorkDate='20260102',CY_Qtr='2026Q1')],q='CY2026Q1')
    for r in (r1,r2):
        r.update(source_id='pbj_'+r['version'],sha256=sha256(Path(r['path'])),status='available')
    aux=tmp_path/'auxiliary.txt'
    aux.write_text('fixture')
    records=[r1,r2]+[dict(source_id=s,path=str(aux),sha256=sha256(aux),status='available',inventory=i) for s,i in
        [('states',{'identities':{'AL':'01','GU':'66'}}),('counties',{'identities':{'01001':'a','01003':'b'}})]]
    manifest=tmp_path/'data/source_manifest.json'
    manifest.parent.mkdir()
    manifest.write_text(json.dumps(dict(complete=True,mode='full',config_sha256=sha256(config_path),sources=records)))
    run,reused=normalize_pbj(cfg,config_path,manifest)
    assert not reused
    evidence=pq.read_table(run/'provider_county_observations.parquet').to_pylist()
    mover=[x for x in evidence if x['provider_id']=='015009' and x['quarter']=='CY2025Q1']
    assert {x['county_fips']:x['valid_days'] for x in mover}=={'01001':1,'01003':2}
    assert all(x['moved_within_quarter'] and x['moved_across_quarters'] for x in mover)
    excluded=[x for x in evidence if x['provider_id']=='015010'][0]
    assert (excluded['observed_days'],excluded['valid_days'])==(1,0)
    hashes={str(p):sha256(p) for p in run.rglob('*') if p.is_file()}
    assert normalize_pbj(cfg,config_path,manifest)==(run,True)
    assert hashes=={str(p):sha256(p) for p in run.rglob('*') if p.is_file()}
    assert json.loads((run/'quality_report.json').read_text())['quarters']['CY2026Q1']['rejection_stages']['geography']==1
    original_config=config_path.read_bytes()
    config_path.write_text(config_path.read_text().replace('demand_min: 0.00','demand_min: 1.00'))
    manifest.write_text(json.dumps(dict(complete=True,mode='full',config_sha256=sha256(config_path),sources=records)))
    changed_run,reused=normalize_pbj(load_config(config_path),config_path,manifest)
    assert changed_run!=run and not reused
    assert normalize_pbj(load_config(config_path),config_path,manifest)==(changed_run,True)
    config_path.write_bytes(original_config)
    manifest.write_text(json.dumps(dict(complete=True,mode='full',config_sha256=sha256(config_path),sources=records)))
    assert normalize_pbj(cfg,config_path,manifest)==(run,True)
    # A new failed source set cannot replace the prior complete publication.
    prior_pointer=(run.parent/'current.json').read_bytes()
    original=Path(r1['path']).read_bytes()
    source(tmp_path,[row(),row(Hrs_RN_ctr='1')])
    records[0]['sha256']=sha256(Path(r1['path']))
    manifest.write_text(json.dumps(dict(complete=True,mode='full',config_sha256=sha256(config_path),sources=records)))
    with pytest.raises(SourceError,match='conflicting duplicates'):
        normalize_pbj(cfg,config_path,manifest)
    assert (run.parent/'current.json').read_bytes()==prior_pointer
    assert list((run.parent/'failures').glob('*.json'))
    Path(r1['path']).write_bytes(original)
    records[0]['sha256']=sha256(Path(r1['path']))
    manifest.write_text(json.dumps(dict(complete=True,mode='full',config_sha256=sha256(config_path),sources=records)))
    # Corruption is detected rather than accepted by the cache.
    (run/'provider_county_observations.parquet').write_bytes(b'broken')
    with pytest.raises(SourceError,match='Corrupt'):
        normalize_pbj(cfg,config_path,manifest)


def test_duplicate_headers_stop(tmp_path):
    record=source(tmp_path,[row()])
    p=Path(record['path'])
    p.write_text(p.read_text().replace('PROVNUM,STATE','PROVNUM,PROVNUM'),encoding='cp1252')
    out=tmp_path/'out'
    out.mkdir()
    con=connect(tmp_path/'test.duckdb',tmp_path/'spill',0.25)
    try:
        with pytest.raises(SourceError,match='missing/duplicate PBJ headers'):
            normalize_quarter(con,record,{'AL':'01'},{'01001'},out)
    finally:
        con.close()
