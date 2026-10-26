"""Piece 6: a fixed full-population screening score, never reranked by filters."""
import json
import math
from pathlib import Path
import shutil

import pyarrow.parquet as pq

from src.artifacts import publish,verify,write_table,digest
from src.contracts import SOCs,RunMetadata
from src.config import QUARTERS
from src.metrics import change
from src.sources import atomic_json,sha256,now,SourceError


def percentiles(values):
    n=len(values)
    if not n:
        return []
    if n==1:
        return [50.]
    groups={}
    for rank,(_,value) in enumerate(sorted(enumerate(values),key=lambda x:x[1]),1):
        groups.setdefault(value,[]).append(rank)
    return [100*(sum(groups[v])/len(groups[v])-1)/(n-1) for v in values]


def geometric_score(demand_percentile,supply_percentile):
    return math.sqrt(demand_percentile*supply_percentile)


def ranked(rows):
    return sorted(rows,key=lambda r:(-(r['score'] if r['score'] is not None else -1),
        -(r['hprd_CY2026Q1'] if r['hprd_CY2026Q1'] is not None else -1),r['county_fips']))


def screening_rows(counties,county_quarters,county_area,labor):
    measures={(r['county_fips'],r['quarter']):r for r in county_quarters}
    areas={r['county_fips']:r for r in county_area}
    estimates={(r['area_id'],r['soc']):r for r in labor}
    if len(areas)!=len(county_area) or len(estimates)!=len(labor):
        raise SourceError('Ambiguous mapping/labor keys would multiply evidence')
    rows=[]
    for c in counties:
        fips=c['county_fips']
        a=areas.get(fips,dict(area_id=None,mapping_status='area_unmatched'))
        row={k:c[k] for k in ('county_fips','county_name','state')}
        flags=set()
        for q in QUARTERS:
            m=measures[fips,q]
            for field,value in m.items():
                if field not in ('county_fips','quarter','quality_flags'):
                    row[field+'_'+q]=value
            flags.update(m['quality_flags'])
        row['delta'],row['persistent_demand']=change(*(row['hprd_'+q] for q in QUARTERS))
        row.update(area_id=a['area_id'],area_name=None,labor_year=2025)
        names=set()
        for occupation,soc in SOCs.items():
            e=estimates.get((a['area_id'],soc))
            if e:
                names.add(e['area_name'])
            row[occupation+'_status']=e['status'] if e else 'missing_source_row'
            for field in ('employment','jobs_per_1000','median_hourly_wage'):
                row[occupation+'_'+field]=e[field] if e else None
                row[occupation+'_'+field+'_status']=e[field+'_status'] if e else 'missing_source_row'
        if len(names)>1:
            raise SourceError(f'Conflicting labor area names for {a["area_id"]}')
        row['area_name']=next(iter(names),None)
        for target,field in [('supply_density','jobs_per_1000'),('area_employment','employment')]:
            values=[row[o+'_'+field] for o in SOCs]
            row[target]=math.fsum(values) if all(v is not None for v in values) else None
        geography=c['geometry_status']
        if geography=='mapped' and a['mapping_status']!='mapped':
            geography=a['mapping_status']
        if geography=='mapped' and (row['supply_density'] is None or row['area_employment'] is None):
            geography='labor_unavailable'
        row['geography_status']=geography
        if c['geometry_status']!='mapped': flags.add(c['geometry_status'])
        if a['mapping_status']!='mapped': flags.add(a['mapping_status'])
        for o in SOCs:
            for f in ('employment','jobs_per_1000','median_hourly_wage'):
                if row[o+'_'+f+'_status']!='available':
                    flags.add(o+'_'+f+':'+row[o+'_'+f+'_status'])
        row['quality_flags']=sorted(flags)
        row.update(score=None,demand_percentile=None,supply_percentile=None)
        rows.append(row)
    reference=[r for r in rows if r['persistent_demand'] is not None and r['supply_density'] is not None and r['area_employment'] is not None and r['geography_status']=='mapped']
    for r in rows:
        r.update(reference_n=len(reference),score_status='missing_inputs' if reference else 'no_reference_population')
    d=percentiles([r['persistent_demand'] for r in reference])
    s=percentiles([r['supply_density'] for r in reference])
    for r,dp,sp in zip(reference,d,s):
        r.update(demand_percentile=dp,supply_percentile=sp,score=geometric_score(dp,sp),score_status='available')
    return ranked(rows)


def prepare_scores(config,config_path,pbj,normalized,measures,source_manifest):
    for run in (pbj,normalized,measures): verify(run)
    def build(path):
        read=lambda run,name:pq.read_table(run/f'{name}.parquet').to_pylist()
        rows=screening_rows(read(normalized,'counties'),read(measures,'county_quarter'),read(normalized,'county_area'),read(normalized,'labor'))
        write_table(path,'screening',rows)
        for run,names in [(normalized,['counties','county_area','labor']),(measures,['facility_quarter','county_quarter'])]:
            for name in names:
                shutil.copyfile(run/f'{name}.parquet',path/f'{name}.parquet')
        shutil.copyfile(source_manifest,path/'source_manifest.json')
        atomic_json(path/'quality_report.json',dict(pbj=json.loads((pbj/'quality_report.json').read_text()),geography=json.loads((normalized/'quality.json').read_text())))
        metadata=RunMetadata(code_version=digest({f:sha256(Path(__file__).with_name(f)) for f in ('scoring.py','metrics.py','normalize.py')}),
            mode=config.mode,quarters=config.quarters,labor_year=2025,geometry_year=2025,
            source_manifest_hash=sha256(source_manifest),config_hash=sha256(config_path),artifact_hash=sha256(path/'screening.parquet'),
            geometry_hash=sha256(path/'counties.parquet'),reference_n=rows[0]['reference_n'] if rows else 0,completed_at_utc=now())
        atomic_json(path/'metadata.json',metadata.model_dump(mode='json'))
        atomic_json(path/'acceptance.json',dict(rows=len(rows),reference_n=metadata.reference_n,scored=sum(r['score'] is not None for r in rows),
            min_score=min((r['score'] for r in rows if r['score'] is not None),default=None),max_score=max((r['score'] for r in rows if r['score'] is not None),default=None)))
    return publish(config,config_path,'screening',dict(pbj=sha256(pbj/'run_manifest.json'),normalized=sha256(normalized/'run_manifest.json'),measures=sha256(measures/'run_manifest.json'),source_manifest=sha256(source_manifest)),['scoring.py'],build)
