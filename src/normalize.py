"""Piece 4: exact-vintage labor and geography; no workforce allocation."""
from collections import Counter
import json
import math
from pathlib import Path
import shutil
import tempfile
from zipfile import ZipFile

import duckdb
from openpyxl import load_workbook
import pyogrio
from shapely.geometry import mapping

from src.artifacts import publish, verify, write_table
from src.contracts import SOCs
from src.sources import SourceError, sha256, atomic_json, inspect_definitions

GEOMETRY_VERSION='tiger2025-simplify-0.01deg-topology-v1'


def estimate(value):
    if value is None or value=='':
        return None,'missing'
    raw=str(value).strip()
    if raw in ('*','**','#','~'):
        return None,'source_marker:'+raw
    try:
        number=float(raw.replace(',',''))
    except ValueError:
        return None,'invalid:'+raw
    if not math.isfinite(number):
        return None,'invalid:nonfinite'
    if number<0:
        return None,'invalid:negative'
    return number,'available'


def labor_rows(record):
    rows=[]
    seen=set()
    with ZipFile(record['path']) as archive, tempfile.TemporaryDirectory() as tmp:
        for item in record['inventory']['members']:
            path=Path(tmp)/Path(item['member']).name
            with archive.open(item['member']) as src,path.open('wb') as dest:
                shutil.copyfileobj(src,dest,1024*1024)
            if sha256(path)!=item['member_sha256']:
                raise SourceError('BLS member changed since validated inventory')
            wb=load_workbook(path,read_only=True,data_only=True)
            try:
                it=wb[item['sheet']].iter_rows(values_only=True)
                headers=next(it)
                for values in it:
                    raw=dict(zip(headers,values))
                    if raw.get('OCC_CODE') not in SOCs.values():
                        continue
                    if (str(raw['NAICS']),raw['I_GROUP'],str(raw['OWN_CODE']),raw['O_GROUP'])!=('000000','cross-industry','1235','detailed'):
                        raise SourceError('Labor row is not detailed all-industry/all-ownership')
                    key=(raw['AREA'],raw['OCC_CODE'])
                    if key in seen:
                        raise SourceError(f'Duplicate labor key {key}')
                    seen.add(key)
                    row=dict(area_id=key[0],soc=key[1],labor_year=2025,area_name=raw['AREA_TITLE'])
                    for target,source in [('employment','TOT_EMP'),('jobs_per_1000','JOBS_1000'),('median_hourly_wage','H_MEDIAN')]:
                        row[target],row[target+'_status']=estimate(raw[source])
                    row['status']='available' if all(row[x+'_status']=='available' for x in ('employment','jobs_per_1000','median_hourly_wage')) else 'partial'
                    rows.append(row)
            finally:
                wb.close()
    return rows


def area_rows(universe, definitions, unresolved):
    return [dict(county_fips=c,labor_year=2025,area_id=definitions[c]['area_id'] if c in definitions else None,
        mapping_status='mapped' if c in definitions else ('source_geography_unresolved' if c in unresolved else 'area_unmatched')) for c in sorted(universe)]


def prepare_geography(config,config_path,pbj,manifest_path):
    verify(pbj)
    m=json.loads(manifest_path.read_text())
    records={r['source_id']:r for r in m['sources']}
    inputs=dict(pbj=sha256(pbj/'run_manifest.json'),source_manifest=sha256(manifest_path),geometry=GEOMETRY_VERSION)
    def build(path):
        for r in records.values():
            if sha256(Path(r['path']))!=r['sha256']:
                raise SourceError(f"Changed source: {r['source_id']}")
        labor=write_table(path,'labor',labor_rows(records['labor']))
        definitions=inspect_definitions(Path(records['county_area']['path']))
        crosswalk={v:k for k,v in records['states']['inventory']['identities'].items() if k in config.scope}
        with duckdb.connect() as con:
            observed=con.execute('SELECT DISTINCT county_fips FROM read_parquet(?)',[str(pbj/'provider_county_observations.parquet')]).fetchall()
        observed={x[0] for x in observed}
        frame=pyogrio.read_dataframe(f"/vsizip/{records['counties']['path']}/tl_2025_us_county.shp")
        frame=frame[frame.STATEFP.isin(crosswalk)].to_crs('EPSG:4326')
        original_ids=set(frame.GEOID)
        if len(original_ids)!=len(frame):
            raise SourceError('Duplicate geometry identities')
        shapes={}
        for r in frame.itertuples():
            simplified=r.geometry.simplify(0.01,preserve_topology=True)
            # Per-polygon topology preserves components/holes; do not silently repair or drop.
            if simplified.is_empty or not simplified.is_valid or simplified.geom_type!=r.geometry.geom_type:
                raise SourceError(f'Geometry simplification changed topology/validity for {r.GEOID}')
            def topology(g):
                polys=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
                return len(polys),sum(len(p.interiors) for p in polys)
            if topology(simplified)!=topology(r.geometry):
                raise SourceError(f'Geometry component/hole loss: {r.GEOID}')
            shapes[r.GEOID]=dict(county_name=r.NAME,state=crosswalk[r.STATEFP],geometry=json.dumps(mapping(simplified),separators=(',',':')))
        assert set(shapes)==original_ids
        unresolved=observed-original_ids
        universe=observed|original_ids
        counties=[dict(county_fips=c,**shapes.get(c,dict(county_name=None,state=crosswalk[c[:2]],geometry=None)),
            geometry_status='mapped' if c in shapes else 'source_geography_unresolved',geometry_year=2025) for c in sorted(universe)]
        write_table(path,'counties',counties)
        mappings=area_rows(universe,definitions['county_mappings'],unresolved)
        write_table(path,'county_area',mappings)
        ct={f'09{x}' for x in range(110,200,10)}
        assert ct<=original_ids and ct<=definitions['county_mappings'].keys()
        assert {'02063','02066'}<=original_ids
        assert sum(c.startswith('72') for c in original_ids)==78
        assert set(definitions['county_mappings'])==original_ids
        assert all(definitions['state_postal'][s]==sf for sf,s in crosswalk.items())
        available={(r['area_id'],r['soc']) for r in labor.to_pylist()}
        missing={a:sorted(set(SOCs.values())-{soc for area,soc in available if area==a}) for a in definitions['area_states']}
        report=dict(labor_rows=len(labor),counties=len(counties),geometry_counties=len(shapes),county_area_rows=len(mappings),
            exact_duplicate_mappings=definitions['exact_duplicate_mappings'],unresolved=sorted(unresolved),
            missing_soc_rows={a:s for a,s in missing.items() if s},cross_state_areas={a:s for a,s in definitions['area_states'].items() if len(s)>1},
            field_status_counts={f:dict(Counter(r[f+'_status'] for r in labor.to_pylist())) for f in ('employment','jobs_per_1000','median_hourly_wage')},
            geometry_fips_preserved=True,geometry_topology_preserved=True,ct_nine=True,ak_changes=True,pr_78=True,
            loss_policy='No PBJ rows removed or remapped. Unknown geography retained unresolved. No workforce allocation.',
            pbj_coverage_losses={q:json.loads((pbj/'quality_report.json').read_text())['quarters'][q]['unresolved_geography'] for q in config.quarters})
        atomic_json(path/'quality.json',report)
    return publish(config,config_path,'normalized',inputs,['normalize.py'],build)
