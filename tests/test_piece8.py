import json
from pathlib import Path
import pyarrow.parquet as pq
from src.artifacts import current
from src.config import load_config
from src.controls import defaults,resolve
from src.views import map_chart,scatter_chart,eligible_rows,selection_action,LAYER_ID


def test_real_linked_ids_styles_events_and_multipolygons():
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
    t=pq.read_table(run/'screening.parquet');counties=pq.read_table(run/'counties.parquet')
    controls=resolve(t,defaults(t));ids=controls.eligible_ids
    selected=next(iter(ids))
    deck=json.loads(map_chart(t,counties,ids,selected).to_json())
    assert deck['mapProvider'] is None and deck['mapStyle']=='__MAP_STYLE__'
    features=deck['layers'][0]['data']['features']
    assert {f['id'] for f in features if f['properties']['eligible']}==ids
    assert any(f['geometry']['type']=='MultiPolygon' for f in features)
    assert next(f for f in features if f['id']==selected)['properties']['line']==[255,150,0,255]
    assert {r['county_fips'] for r in eligible_rows(t,ids)}==ids
    fig=scatter_chart(t,ids)
    assert {r[0] for r in fig.data[0].customdata}==ids
    assert fig.data[0].marker.cmin==0 and fig.data[0].marker.cmax==100
    events=[('map',{'selection':{'objects':{LAYER_ID:[{'properties':{'county_fips':selected}}]}}}),('scatter',{'selection':{'points':[{'customdata':[selected]}]}}),('table',{'selection':{'rows':[0]}})]
    for source,event in events:
        assert selection_action(source,event,ids,[selected]).county_fips==selected
        assert selection_action(source,event,frozenset(),[selected]) is None
    assert selection_action('map',{},ids) is None
    assert len(scatter_chart(t,frozenset()).data[0].x)==0
