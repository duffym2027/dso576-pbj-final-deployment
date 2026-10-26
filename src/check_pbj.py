"""Independent Piece 3 acceptance: stream original CSVs with Python + disk SQLite.

No normalization SQL or transformation helpers are reused. Small provider/county
counters fit in memory; duplicate identities are checked in a temporary disk DB.
Also verifies Parquet schema, counts, allocation, moves and artifact checksums.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import json
import math
from pathlib import Path
import re
import sqlite3
import tempfile
import hashlib

import duckdb
import pyarrow.parquet as pq

from src.config import load_config
from src.contracts import TABLES
from src.sources import atomic_json, sha256


def check(config_path):
    config=load_config(config_path)
    manifest_path=config_path.resolve().parent/'data/source_manifest.json'
    manifest=json.loads(manifest_path.read_text())
    records={r['source_id']:r for r in manifest['sources']}
    root=config.resolve_path(config.storage.processed,config_path)/config.mode/'pbj'
    run=root/json.loads((root/'current.json').read_text())['run']
    saved=json.loads((run/'run_manifest.json').read_text())
    assert saved['complete']
    assert saved['inputs']['manifest_sha256']==sha256(manifest_path)
    assert all(sha256(run/f)==h for f,h in saved['artifacts'].items())
    quality=json.loads((run/'quality_report.json').read_text())
    states={s:v for s,v in records['states']['inventory']['identities'].items() if s in config.scope}
    expected={}
    all_evidence={}
    provider_counties=defaultdict(set)
    provider_quarters=defaultdict(set)
    within=defaultdict(set)
    results={}
    for q in config.quarters:
        r=records['pbj_'+q]
        assert sha256(Path(r['path']))==r['sha256']
        stages=Counter()
        providers=set()
        observed_providers=set()
        valid_providers=set()
        totals=Counter()
        rows=duplicates=zeros=0
        with tempfile.TemporaryDirectory() as tmp:
            db=sqlite3.connect(Path(tmp)/'duplicates.sqlite')
            db.execute('PRAGMA cache_size=-16384')
            db.execute('CREATE TABLE seen(provider TEXT, day TEXT, digest TEXT, PRIMARY KEY(provider,day)) WITHOUT ROWID')
            with Path(r['path']).open(encoding=r['encoding'],errors='strict',newline='') as f:
                for raw in csv.DictReader(f,strict=True):
                    rows+=1
                    p=raw['PROVNUM']
                    providers.add(p)
                    digest=hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest()
                    try:
                        db.execute('INSERT INTO seen VALUES (?,?,?)',(p,raw['WorkDate'],digest))
                    except sqlite3.IntegrityError:
                        prior=db.execute('SELECT digest FROM seen WHERE provider=? AND day=?',(p,raw['WorkDate'])).fetchone()[0]
                        assert prior==digest, (q,p,raw['WorkDate'],'conflicting duplicate')
                        duplicates+=1
                        continue
                    if len(p)!=6 or p!=p.strip():
                        stages['identity']+=1
                        continue
                    try:
                        assert re.fullmatch('[0-9]{8}',raw['WorkDate'])
                        date=datetime.strptime(raw['WorkDate'],'%Y%m%d')
                        assert date.year==int(q[2:6]) and 1<=date.month<=3 and raw['CY_Qtr']==q[2:]
                    except (ValueError,AssertionError):
                        stages['date']+=1
                        continue
                    component=raw['COUNTY_FIPS']
                    if raw['STATE'] not in states or not re.fullmatch('[0-9]{1,3}',component) or int(component)==0:
                        stages['geography']+=1
                        continue
                    county=states[raw['STATE']]+component.zfill(3)
                    key=(p,county,q)
                    expected.setdefault(key,[0,0])
                    expected[key][0]+=1
                    observed_providers.add(p)
                    provider_counties[p].add(county)
                    provider_quarters[p].add(q)
                    within[p,q].add(county)
                    try:
                        c=float(raw['MDScensus'])
                        assert math.isfinite(c) and c>0
                    except (ValueError,AssertionError):
                        stages['census']+=1
                        continue
                    try:
                        hours=[float(raw[n]) for n in ('Hrs_RN_ctr','Hrs_LPN_ctr','Hrs_CNA_ctr')]
                        assert all(math.isfinite(h) and h>=0 for h in hours)
                    except (ValueError,AssertionError):
                        stages['contract_hours']+=1
                        continue
                    stages['accepted']+=1
                    valid_providers.add(p)
                    expected[key][1]+=1
                    totals[county]+=1
                    zeros+=int(all(h==0 for h in hours))
            db.close()
        report=quality['quarters'][q]
        assert rows==report['raw_rows']
        assert len(providers)==report['raw_distinct_providers']
        assert duplicates==report['exact_duplicate_rows']
        assert {s:stages[s] for s in report['rejection_stages']}==report['rejection_stages']
        assert stages['accepted']==report['valid_days']
        assert len(observed_providers)==report['observed_providers']
        assert len(valid_providers)==report['valid_providers']
        assert len(observed_providers-valid_providers)==report['zero_valid_providers']
        assert zeros==report['valid_zero_contract_days']
        assert sum(v[0] for k,v in expected.items() if k[2]==q)==report['observed_days']
        assert report['excluded_days']==report['observed_days']-report['valid_days']
        assert len({k[1] for k in expected if k[2]==q})==report['observed_counties']
        daily=run/f'quarter={q}'/'pbj_daily.parquet'
        assert pq.ParquetFile(daily).schema_arrow.equals(TABLES['pbj_daily'].schema)
        with duckdb.connect() as con:
            actual=dict(con.execute('SELECT county_fips,count(*) FROM read_parquet(?,hive_partitioning=false) GROUP BY 1',[str(daily)]).fetchall())
            assert actual==dict(totals)
            assert con.execute('SELECT count(*) FROM (SELECT provider_id,work_date,count(*) n FROM read_parquet(?,hive_partitioning=false) GROUP BY 1,2 HAVING n<>1)',[str(daily)]).fetchone()[0]==0
        results[q]=dict(raw_rows=rows,distinct_providers=len(providers),exact_duplicates=duplicates,
                        rejection_stages=dict(stages),county_allocation_checked=len(totals),passed=True)
    for e in pq.ParquetFile(run/'provider_county_observations.parquet').read().to_pylist():
        key=(e['provider_id'],e['county_fips'],e['quarter'])
        assert key not in all_evidence
        all_evidence[key]=[e['observed_days'],e['valid_days']]
        assert e['excluded_days']==e['observed_days']-e['valid_days']
        assert e['moved_within_quarter']==(len(within[e['provider_id'],e['quarter']])>1)
        assert e['moved_across_quarters']==(len(provider_counties[e['provider_id']])>1 and len(provider_quarters[e['provider_id']])>1)
    assert all_evidence==expected
    result=dict(passed=True,run_key=saved['run_key'],quarters=results,
                provider_county_quarter_allocations_checked=len(expected),all_artifact_hashes_verified=True)
    target=root/'acceptance.json'
    atomic_json(target,result)
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=Path('config.yaml'))
    check(parser.parse_args().config)
