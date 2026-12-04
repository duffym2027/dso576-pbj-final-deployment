"""Independent check from original CMS/BLS/Census files; imports no app modules.

python scripts/check_original_results.py --pbj CY2025Q1=/path/file.csv
    --pbj CY2026Q1=/path/file.csv --raw-dir data/raw
Reads the app publication only after computing its own main results.
"""
import argparse
from collections import Counter,defaultdict
import csv
from datetime import date,datetime,timezone
import hashlib
import io
import json
import math
from pathlib import Path
from zipfile import ZipFile

from openpyxl import load_workbook
import pyarrow.parquet as pq
import pyogrio

ROOT=Path(__file__).resolve().parents[1]
SCOPE=set('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR'.split())
QUARTERS=('CY2025Q1','CY2026Q1')
SOC={'rn':'29-1141','lpn':'29-2061','cna':'31-1131'}
HASHES={'CY2025Q1':'2c3df765aeb672de1db178a2594dd79f0d0297e8268eaebfaff8c4f519c4bf96',
        'CY2026Q1':'32873501edc3383edc2177f4ada29e5f055b0d1459bea4cd0c0190e581236e1e',
        'oesm25ma.zip':'cc3e6fa80edf64ab8fd0e8a6472ef1b513a6bcaef2f5018e9649c485793b0b99',
        'area_definitions_m2025.xlsx':'6a0013fb0005c5492de8d13737193dc142806ca560147cd42f2bbae041c3c615',
        'tl_2025_us_county.zip':'9c6e9d9076abce2670d1de255de3710c35ecca00a7005d88e012dec52d95f763',
        'tl_2025_us_state.zip':'59a220888a8d9be8117c4fcd38f542bd02d81abf0d198c78113595ad540dd957'}


def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()


def number(value):
    try:
        v=float(str(value).replace(',',''))
        return v if math.isfinite(v) and v>=0 else None
    except (ValueError,TypeError):
        return None


def original_labor(raw):
    labor={}
    with ZipFile(raw/'oesm25ma.zip') as archive:
        for name in archive.namelist():
            if Path(name).name not in {'MSA_M2025_dl.xlsx','BOS_M2025_dl.xlsx'}:continue
            with archive.open(name) as source:
                wb=load_workbook(io.BytesIO(source.read()),read_only=True,data_only=True)
            try:
                iterator=wb[Path(name).stem].iter_rows(values_only=True)
                header=next(iterator)
                for values in iterator:
                    r=dict(zip(header,values))
                    if r.get('OCC_CODE') not in SOC.values():continue
                    if (str(r['NAICS']),r['I_GROUP'],str(r['OWN_CODE']),r['O_GROUP'])!=('000000','cross-industry','1235','detailed'):continue
                    key=(str(r['AREA']),r['OCC_CODE'])
                    assert key not in labor
                    labor[key]={f:number(r[source]) for f,source in [('employment','TOT_EMP'),('density','JOBS_1000'),('wage','H_MEDIAN')]}
            finally:
                wb.close()
    wb=load_workbook(raw/'area_definitions_m2025.xlsx',read_only=True,data_only=True)
    mapping={}
    try:
        it=wb.active.iter_rows(values_only=True)
        header=next(it)
        for values in it:
            r=dict(zip(header,values))
            if not r.get('FIPS Code'):continue
            fips=r['FIPS Code']+r['County Code']
            area=r['May 2025 Area Code']
            assert fips not in mapping or mapping[fips]==area
            mapping[fips]=area
    finally:
        wb.close()
    return labor,mapping


def ranks(values):
    positions=defaultdict(list)
    for i,v in enumerate(sorted(values),1):positions[v].append(i)
    return {v:100*(sum(p)/len(p)-1)/(len(values)-1) if len(values)>1 else 50. for v,p in positions.items()}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pbj',action='append',required=True)
    parser.add_argument('--raw-dir',type=Path,default=ROOT/'data/raw')
    args=parser.parse_args()
    paths={k:Path(v) for k,v in (item.split('=',1) for item in args.pbj)}
    raw=args.raw_dir.resolve()
    inputs={**paths,**{name:raw/name for name in HASHES if name not in QUARTERS}}
    for key,p in inputs.items():assert sha(p)==HASHES[key],f'Changed original {key}'
    states_df=pyogrio.read_dataframe('/vsizip/'+(raw/'tl_2025_us_state.zip').as_posix()+'/tl_2025_us_state.shp',read_geometry=False)
    states={r.STUSPS:r.STATEFP for r in states_df.itertuples() if r.STUSPS in SCOPE}
    counties_df=pyogrio.read_dataframe('/vsizip/'+(raw/'tl_2025_us_county.zip').as_posix()+'/tl_2025_us_county.shp',read_geometry=False)
    counties={r.GEOID for r in counties_df.itertuples() if r.STATEFP in states.values()}
    labor,mapping=original_labor(raw)
    print('Original BLS occupation/area rows:',len(labor),'Census counties:',len(counties),flush=True)
    with (ROOT/'data/address_county_corrections.csv').open(encoding='utf-8',newline='') as f:
        labels={r['provider_id']:r['county_fips'] for r in csv.DictReader(f)}
    observed=Counter(); valid=Counter(); h=defaultdict(list); census_values=defaultdict(list)
    names=defaultdict(set); examples={}; seen=defaultdict(set); moves=defaultdict(set)
    for q,path in paths.items():
        raw_rows=0
        with path.open(encoding='cp1252',newline='') as f:
            it=csv.reader(f); header=next(it); idx={v:i for i,v in enumerate(header)}
            for values in it:
                raw_rows+=1
                p,s,component,day=(values[idx[k]] for k in ('PROVNUM','STATE','COUNTY_FIPS','WorkDate'))
                if len(p)!=6 or p.strip()!=p or s not in states:continue
                if len(day)!=8 or day[:4]!=q[2:6] or day[4:6] not in {'01','02','03'} or values[idx['CY_Qtr']]!=q[2:]:continue
                try:date(int(day[:4]),int(day[4:6]),int(day[6:]))
                except ValueError:continue
                if not component.isdigit() or not 1<=len(component)<=3 or int(component)==0:continue
                assert day not in seen[p,q],(p,day)
                seen[p,q].add(day)
                source_fips=states[s]+component.zfill(3)
                fips=labels.get(p,source_fips)
                if source_fips!=fips:moves[q].add(p)
                observed[fips,q]+=1
                names[p,q].add((values[idx['PROVNAME']].strip(),values[idx['CITY']].strip()))
                c=number(values[idx['MDScensus']])
                terms=[number(values[idx[k]]) for k in ('Hrs_RN_ctr','Hrs_LPN_ctr','Hrs_CNA_ctr')]
                if c is None or c<=0 or any(v is None for v in terms):continue
                valid[fips,q]+=1
                h[p,fips,q].extend(terms);census_values[p,fips,q].append(c)
                if sum(terms)>0 and (p,q) not in examples:
                    examples[p,q]={k:values[idx[k]] for k in ('PROVNUM','PROVNAME','CITY','STATE','COUNTY_FIPS','WorkDate','MDScensus','Hrs_RN_ctr','Hrs_LPN_ctr','Hrs_CNA_ctr')}
        print(q,'raw rows',raw_rows,'valid rows',sum(v for (f,period),v in valid.items() if period==q),flush=True)
    facility={key:(math.fsum(values),math.fsum(census_values[key])) for key,values in h.items()}
    by_county=defaultdict(list)
    for (p,fips,q),values in facility.items():by_county[fips,q].append((p,*values))
    own={}
    for fips in sorted(counties|{f for f,q in observed}):
        r={'county_fips':fips}
        for q in QUARTERS:
            rows=by_county[fips,q]
            hours=math.fsum(x[1] for x in rows) if rows else None
            days=math.fsum(x[2] for x in rows) if rows else None
            for key,value in [('contract_hours',hours),('resident_days',days),('hprd',hours/days if days else None),
                              ('reporting_homes',len(rows)),('valid_days',valid[fips,q]),('observed_days',observed[fips,q])]:r[key+'_'+q]=value
        area=mapping.get(fips)
        for occupation,soc in SOC.items():
            estimate=labor.get((area,soc),{})
            for field,key in [('employment','employment'),('jobs_per_1000','density'),('median_hourly_wage','wage')]:
                r[occupation+'_'+field]=estimate.get(key)
        estimates=[labor.get((area,soc)) for soc in SOC.values()]
        density=[e['density'] if e else None for e in estimates]
        employment=[e['employment'] if e else None for e in estimates]
        r['supply_density']=math.fsum(density) if all(v is not None for v in density) else None
        r['area_employment']=math.fsum(employment) if all(v is not None for v in employment) else None
        rates=[r['hprd_'+q] for q in QUARTERS]
        r['persistent_demand']=min(rates) if all(v is not None for v in rates) else None
        r['score']=None
        r['reference']=fips in counties and area is not None and all(r[k] is not None for k in ('persistent_demand','supply_density','area_employment'))
        own[fips]=r
    reference=[r for r in own.values() if r['reference']]
    dp=ranks([r['persistent_demand'] for r in reference]);sp=ranks([r['supply_density'] for r in reference])
    for r in reference:
        r['demand_percentile']=dp[r['persistent_demand']];r['supply_percentile']=sp[r['supply_density']]
        r['score']=math.sqrt(r['demand_percentile']*r['supply_percentile'])
    eligible=[r for r in reference if all(r['reporting_homes_'+q]>=5 for q in QUARTERS)]
    ranked=sorted(eligible,key=lambda r:(-r['score'],-r['hprd_CY2026Q1'],r['county_fips']))
    buyer_summary={f:{q:{'buyers':sum(x[1]>0 for x in by_county[f,q]),
        'largest_share_pct':100*max((x[1] for x in by_county[f,q]),default=0)/own[f]['contract_hours_'+q]
            if own[f]['contract_hours_'+q] else None} for q in QUARTERS} for f in own}
    case_providers=('555095','056195','056188','056488','555839','515069','25A123','25A418')
    original_case_facilities=[]
    for provider in case_providers:
        for q in QUARTERS:
            values=[(f,hours,days) for (p,f,period),(hours,days) in facility.items() if p==provider and period==q]
            assert len(values)<=1
            f,hours,days=values[0] if values else (None,None,None)
            original_case_facilities.append({'provider_id':provider,'quarter':q,'present_in_original':(provider,q) in names,
                'county_fips':f,'contract_hours':hours,'resident_days':days,'hprd':hours/days if days else None})
    # Only now read app values, solely to compare with the independently derived results.
    current=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
    release=ROOT/'deployment'/current
    app=pq.read_table(release/'screening.parquet').to_pylist();app_by_id={r['county_fips']:r for r in app}
    assert set(own)==set(app_by_id)
    differences=[];maximum=0.
    for fips,r in own.items():
        actual=app_by_id[fips]
        for key,value in r.items():
            if key in ('county_fips','reference'):continue
            other=actual[key]
            if value is None or other is None:
                assert value is other,(fips,key,value,other)
            else:
                delta=abs(value-other);maximum=max(maximum,delta)
                if delta>1e-9:differences.append((fips,key,value,other))
    assert not differences,differences[:10]
    app_ranked=sorted([r for r in app if r['score'] is not None and r['geography_status']=='mapped' and all(r['reporting_homes_'+q]>=5 for q in QUARTERS)],key=lambda r:(-r['score'],-r['hprd_CY2026Q1'],r['county_fips']))
    assert [r['county_fips'] for r in ranked]==[r['county_fips'] for r in app_ranked]
    app_facilities=pq.read_table(release/'facility_quarter.parquet').to_pylist()
    app_facility_keys={(r['provider_id'],r['county_fips'],r['quarter']) for r in app_facilities if r['valid_days']>0}
    assert app_facility_keys==set(facility),'Original and app valid facility-quarter keys differ'
    for r in app_facilities:
        assert names[r['provider_id'],r['quarter']]=={(r['facility_name'],r['facility_city'])}
        values=facility.get((r['provider_id'],r['county_fips'],r['quarter']))
        if values:assert abs(values[0]-r['contract_hours'])<1e-9 and abs(values[1]-r['resident_days'])<1e-9
    evidence=ROOT/'evidence/final-integration';evidence.mkdir(exist_ok=True)
    with (evidence/'independent-opening-ranking.csv').open('w',encoding='utf-8',newline='') as f:
        fields=['county_fips','score','hprd_CY2025Q1','hprd_CY2026Q1','persistent_demand','supply_density','contract_hours_CY2025Q1','contract_hours_CY2026Q1','reporting_homes_CY2025Q1','reporting_homes_CY2026Q1','resident_days_CY2025Q1','resident_days_CY2026Q1','demand_percentile','supply_percentile']
        writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(ranked)
    with (evidence/'opening-comparison.csv').open('w',encoding='utf-8',newline='') as f:
        pairfields=['rank','county_fips']+[prefix+field for field in fields[1:] for prefix in ('independent_','app_','difference_')]
        writer=csv.DictWriter(f,fieldnames=pairfields);writer.writeheader()
        for rank,r in enumerate(ranked,1):
            pair={'rank':rank,'county_fips':r['county_fips']}
            for field in fields[1:]:
                x,y=r[field],app_by_id[r['county_fips']][field]
                pair.update({'independent_'+field:x,'app_'+field:y,'difference_'+field:y-x if x is not None and y is not None else None})
            writer.writerow(pair)
    cases={f:dict(own[f],county_name=app_by_id[f]['county_name'],buyers={q:buyer_summary[f][q]['buyers'] for q in QUARTERS},
        buyer_summary=buyer_summary[f]) for f in ['06055','27109','28075','27053','27123','54059','06037','28049','28011']}
    app_case_buyers={}
    for f,r in cases.items():
        app_case_buyers[f]={}
        for q in QUARTERS:
            buyers=[x for x in app_facilities if x['county_fips']==f and x['quarter']==q and x['contract_hours'] is not None and x['contract_hours']>0]
            assert len(buyers)==r['buyers'][q]
            share=100*max((x['contract_hours'] for x in buyers),default=0)/app_by_id[f]['contract_hours_'+q] if app_by_id[f]['contract_hours_'+q] else None
            expected=r['buyer_summary'][q]['largest_share_pct']
            assert share is expected or abs(share-expected)<1e-9
            app_case_buyers[f][q]={'buyers':len(buyers),'largest_share_pct':share}
    app_case_facilities=[]
    for original in original_case_facilities:
        matches=[r for r in app_facilities if r['provider_id']==original['provider_id'] and r['quarter']==original['quarter']]
        assert len(matches)<=1
        actual=matches[0] if matches else None
        assert bool(actual)==original['present_in_original']
        app_case_facilities.append(dict(provider_id=original['provider_id'],quarter=original['quarter'],
            present_in_original=bool(actual),county_fips=actual['county_fips'] if actual else None,
            contract_hours=actual['contract_hours'] if actual else None,resident_days=actual['resident_days'] if actual else None,
            hprd=actual['contract_hours']/actual['resident_days'] if actual and actual['resident_days'] else None))
    samples=[]
    for r in ranked[:3]:
        for p,hours,residents in sorted(by_county[r['county_fips'],'CY2026Q1'],key=lambda x:-x[1])[:2]:
            samples.append(dict(county_fips=r['county_fips'],quarter='CY2026Q1',provider_id=p,quarter_hours=hours,
                                sample_original_day=examples.get((p,'CY2026Q1'))))
    result={'status':'PASS','publication':current,'independently_scored_counties':len(reference),'opening_ranked_counties':len(ranked),
            'all_county_rows':len(own),'compared_facility_rows':len(app_facilities),'max_numeric_difference':maximum,
            'full_rank_order_equal':True,'case_results':cases,
            'app_case_results':{f:{k:app_by_id[f][k] for k in own[f] if k not in ('reference',)} for f in cases},
            'original_case_facilities':original_case_facilities,'app_case_facilities':app_case_facilities,
            'app_case_buyers':app_case_buyers,
            'inspected_top_buyer_records':samples,
            'original_files':[{ 'file':p.name,'bytes':p.stat().st_size,'sha256':HASHES[k]} for k,p in inputs.items()],
            'corrected_providers':{q:sorted(ids) for q,ids in moves.items()},'checked_at_utc':datetime.now(timezone.utc).isoformat()}
    (evidence/'original-results-check.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ('case_results','app_case_results','original_case_facilities','app_case_facilities','app_case_buyers','inspected_top_buyer_records','original_files')},indent=2))


if __name__=='__main__':main()
