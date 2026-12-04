"""Piece 5: sums before division, observation coverage, recorded-county evidence."""
from collections import defaultdict
import math
from pathlib import Path

import duckdb
import pyarrow as pa
import pyarrow.parquet as pq

from src.artifacts import publish,verify,write_table
from src.data import connect
from src.sources import sha256,atomic_json
from src.facility_identity import attach_identities


def change(prior,current):
    if prior is None or current is None:
        return None,None
    return current-prior,min(prior,current)


def aggregate(con, daily_path, observations, universe, quarters):
    # DuckDB aggregates national daily rows; Python receives only facility sums.
    sums=con.execute('''SELECT provider_id,county_fips,quarter,fsum(census) r,
        fsum(rn_ctr)+fsum(lpn_ctr)+fsum(cna_ctr) h FROM read_parquet(?,hive_partitioning=false)
        GROUP BY 1,2,3''',[str(daily_path)]).fetchall()
    totals={(p,c,q):(r,h) for p,c,q,r,h in sums}
    facility=[]
    by_county=defaultdict(list)
    for o in observations:
        key=(o['provider_id'],o['county_fips'],o['quarter'])
        r,h=totals.get(key,(None,None))
        u,v=o['observed_days'],o['valid_days']
        flags=[f for f in ('moved_within_quarter','moved_across_quarters','source_geography_unresolved','noninteger_census') if o.get(f)]
        if u>v:
            flags.append('measure_exclusions')
        row=dict(provider_id=key[0],county_fips=key[1],quarter=key[2],resident_days=r,contract_hours=h,
            observed_days=u,valid_days=v,excluded_days=u-v,coverage=v/u if u else None,
            moved_within_quarter=o.get('moved_within_quarter',False),moved_across_quarters=o.get('moved_across_quarters',False),quality_flags=flags)
        facility.append(row)
        by_county[key[1],key[2]].append(row)
    county=[]
    for c in sorted(universe):
        for q in quarters:
            rows=by_county[c,q]
            valid=[r for r in rows if r['valid_days']>0]
            u=sum(r['observed_days'] for r in rows)
            v=sum(r['valid_days'] for r in rows)
            h=math.fsum(r['contract_hours'] for r in valid) if valid else None
            r=math.fsum(r['resident_days'] for r in valid) if valid else None
            county.append(dict(county_fips=c,quarter=q,contract_hours=h,resident_days=r,hprd=h/r if r else None,
                reporting_homes=len(valid),observed_providers=len(rows),zero_valid_providers=len(rows)-len(valid),
                observed_days=u,valid_days=v,excluded_days=u-v,coverage=v/u if u else None,
                quality_flags=sorted({f for row in rows for f in row['quality_flags']})))
    return facility,county



def reconciliation_counties(lookup,quarters):
    available=sorted({c for c,q in lookup if all(lookup.get((c,period),{}).get('hprd') is not None for period in quarters)})
    preferred=[c for c in ('01001','01003','01005') if c in available]
    return (preferred+[c for c in available if c not in preferred])[:3]

def prepare_measures(config,config_path,pbj,normalized):
    verify(pbj); verify(normalized)
    def build(path):
        universe=pq.read_table(normalized/'counties.parquet')['county_fips'].to_pylist()
        obs=pq.read_table(pbj/'provider_county_observations.parquet').to_pylist()
        con=connect(path/'work.duckdb',config.resolve_path(config.storage.spill,config_path),config.storage.duckdb_memory_gb)
        try:
            facility,county=aggregate(con,pbj/'quarter=*'/'pbj_daily.parquet',obs,universe,config.quarters)
        finally:
            con.close()
        (path/'work.duckdb').unlink()
        identity=[]
        for q in config.quarters:
            identity.extend(pq.read_table(pbj/f'quarter={q}'/'facility_identity.parquet').to_pylist())
        facility=attach_identities(facility,identity)
        write_table(path,'facility_quarter',facility)
        write_table(path,'county_quarter',county)
        lookup={(r['county_fips'],r['quarter']):r for r in county}
        changes=[]
        for c in universe:
            delta,persistence=change(*(lookup[c,q]['hprd'] for q in config.quarters))
            changes.append(dict(county_fips=c,delta=delta,persistent_demand=persistence))
        schema=pa.schema([('county_fips',pa.string()),('delta',pa.float64()),('persistent_demand',pa.float64())])
        pq.write_table(pa.Table.from_pylist(changes,schema=schema),path/'county_change.parquet')
        checks={}
        checked_counties=reconciliation_counties(lookup,config.quarters)
        with duckdb.connect() as con:
            for c in checked_counties:
                for q in config.quarters:
                    h,r,n=con.execute('''SELECT fsum(rn_ctr)+fsum(lpn_ctr)+fsum(cna_ctr),fsum(census),count(DISTINCT provider_id)
                        FROM read_parquet(?,hive_partitioning=false) WHERE county_fips=?''',[str(pbj/f'quarter={q}'/'pbj_daily.parquet'),c]).fetchone()
                    row=lookup[c,q]
                    differences=[abs(h-row['contract_hours']),abs(r-row['resident_days']),abs(h/r-row['hprd'])]
                    assert max(differences)<=1e-9 and n==row['reporting_homes']
                    checks[c+'_'+q]=dict(hours=h,resident_days=r,hprd=h/r,homes=n,max_absolute_difference=max(differences))
        atomic_json(path/'acceptance.json',dict(independent_direct_sql=checks,facility_rows=len(facility),county_rows=len(county),
            valid_days=sum(r['valid_days'] for r in county),observed_days=sum(r['observed_days'] for r in county),checked_counties=checked_counties,
            reconciliation_status='passed' if len(checked_counties)==3 else 'insufficient_observed_counties',passed=len(checked_counties)==3))
    return publish(config,config_path,'measures',dict(pbj=sha256(pbj/'run_manifest.json'),normalized=sha256(normalized/'run_manifest.json')),['metrics.py','facility_identity.py'],build)
