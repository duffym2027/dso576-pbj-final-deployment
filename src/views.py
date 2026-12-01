"""Linked presentation; explicit data/state in, selection actions out."""
import json

import pandas as pd
import plotly.graph_objects as go
import pydeck as pdk

from src.contracts import Action
from src.scoring import ranked
from src.controls import records
from src.explanations import empty_result_guidance

class LocalDeck(pdk.Deck):
    """Pinned Streamlit 1.66.1 no-basemap sentinel prevents its Carto fallback."""
    def to_json(self, *args, **kwargs):
        spec=json.loads(super().to_json(*args, **kwargs))
        spec.update(mapProvider=None,mapStyle='__MAP_STYLE__')
        return json.dumps(spec)


LAYER_ID='county-polygons' 
CURRENT='CY2026Q1'


def display(value,digits=3):
    return 'unavailable' if value is None else (f'{value:,.{digits}f}' if isinstance(value,float) else str(value))


def eligible_rows(screening,eligible_ids):
    return ranked([r for r in records(screening) if r['county_fips'] in eligible_ids])


def map_chart(screening,counties,eligible_ids,selected=None):
    lookup={r['county_fips']:r for r in records(screening)}
    features=[]
    for c in records(counties):
        if c['geometry'] is None:
            continue
        r=lookup[c['county_fips']]
        eligible=c['county_fips'] in eligible_ids
        unavailable=r['score'] is None
        t=(r['score'] or 0)/100
        color=([150,140,165,150] if unavailable else [210,215,220,100]) if not eligible else [int(220-200*t),int(240-150*t),int(245-100*t),230]
        props=dict(county_fips=c['county_fips'],county_name=c['county_name'],state=c['state'],eligible=eligible,
            score=display(r['score'],1),hprd=display(r['hprd_'+CURRENT]),homes_prior=r['reporting_homes_CY2025Q1'],homes_current=r['reporting_homes_CY2026Q1'],
            area_id=r['area_id'] or 'unavailable',area_name=r['area_name'] or 'unavailable',
            fill=color,line=[255,150,0,255] if selected==c['county_fips'] else [245,245,245,150],line_width=3 if selected==c['county_fips'] else .5)
        features.append(dict(type='Feature',id=c['county_fips'],properties=props,geometry=json.loads(c['geometry'])))
    layer=pdk.Layer('GeoJsonLayer',dict(type='FeatureCollection',features=features),id=LAYER_ID,
        pickable=True,stroked=True,filled=True,get_fill_color='properties.fill',get_line_color='properties.line',
        get_line_width='properties.line_width',line_width_units='pixels',line_width_min_pixels=.5,auto_highlight=False)
    return LocalDeck(layers=[layer],initial_view_state=pdk.ViewState(latitude=38,longitude=-98,zoom=2.3),
        map_provider=None,map_style=None,tooltip={'html':'<b>{county_name}, {state}</b> ({county_fips})<br/>Score {score} / 100<br/>Current HPRD {hprd}<br/>Homes 2025Q1 / 2026Q1: {homes_prior} / {homes_current}<br/>Area {area_id}: {area_name}'})


def scatter_chart(screening,eligible_ids,selected=None):
    rows=eligible_rows(screening,eligible_ids)
    fig=go.Figure(go.Scatter(x=[r['hprd_'+CURRENT] for r in rows],y=[r['supply_density'] for r in rows],
        mode='markers',customdata=[[r['county_fips'],r['county_name'],r['state'],r['area_id'],r['area_employment']] for r in rows],
        marker=dict(size=9,color=[r['score'] for r in rows],cmin=0,cmax=100,colorscale='Blues',colorbar=dict(title='Score / 100'),
                    line=dict(color=['orange' if r['county_fips']==selected else 'white' for r in rows],width=[3 if r['county_fips']==selected else 1 for r in rows])),
        hovertemplate='%{customdata[1]}, %{customdata[2]} (%{customdata[0]})<br/>Current HPRD %{x:.3f}<br/>Supply %{y:.2f} jobs / 1,000<br/>Area %{customdata[3]}<br/>Area employment %{customdata[4]:,.0f}<br/>Score %{marker.color:.1f}<extra></extra>'))
    fig.update_layout(xaxis_title='Current contract hours per resident-day (CY2026Q1)',yaxis_title='Supply density (jobs per 1,000)',height=400,margin=dict(l=10,r=10,t=20,b=10))
    return fig


def selection_action(source,event,eligible_ids,table_ids=()):
    selection=event.get('selection',{}) if event else {}
    candidate=None
    if source=='map':
        objects=selection.get('objects',{}).get(LAYER_ID,[])
        if objects:
            candidate=objects[0].get('properties',{}).get('county_fips')
    elif source=='scatter':
        points=selection.get('points',[])
        if points and points[0].get('customdata'):
            candidate=points[0]['customdata'][0]
    elif source=='table':
        rows=selection.get('rows',[])
        if rows and 0<=rows[0]<len(table_ids):
            candidate=table_ids[rows[0]]
    return Action(kind='select',county_fips=candidate) if candidate in eligible_ids else None


def render_linked(st,screening,counties,controls,widget_suffix=''):
    ids=controls.eligible_ids
    selected=controls.state.selected_county
    st.subheader('County opportunity screen')
    st.caption('Score 0–100: pale blue → dark blue. Gray = filtered; purple = unavailable. Orange outline = selected. Pan/zoom for AK, HI and PR.')
    map_event=st.pydeck_chart(map_chart(screening,counties,ids,selected),key='map_'+widget_suffix,on_select='rerun',selection_mode='single-object',height=430)
    st.subheader('Demand vs. labor supply')
    st.caption('Compare realized contract use with workforce concentration. Counties sharing an OEWS area repeat its estimates and form horizontal bands; these are screening signals, not profitability estimates.')
    scatter_event=st.plotly_chart(scatter_chart(screening,ids,selected),key='scatter_'+widget_suffix,on_select='rerun',selection_mode='points',width='stretch')
    rows=eligible_rows(screening,ids)
    st.subheader('Ranked counties — selection fallback')
    if not rows:
        st.info(empty_result_guidance(screening, controls.state))
    columns=['county_fips','county_name','state','score','hprd_CY2026Q1','reporting_homes_CY2025Q1','reporting_homes_CY2026Q1','area_id']
    table_event=st.dataframe(pd.DataFrame(rows,columns=columns),hide_index=True,on_select='rerun',selection_mode='single-row',key='table_'+widget_suffix,width='stretch')
    return [('map',map_event),('scatter',scatter_event),('table',table_event)],[r['county_fips'] for r in rows]


LIMITATIONS=('PBJ realized contract hours are a floor on need, not unfilled orders or addressable demand. '
    'PBJ is delayed roughly four months; OEWS is annual. CMS publication exclusions, absent homes/days and '
    'zeros versus reporting gaps limit coverage. Valid days / observed days is not calendar or population completeness. '
    'Area employment is not available recruits; shared area estimates repeat across counties. '
    'These sources do not establish agency costs, commute patterns or profitability. '
    'Counties are screening units, not proven branch catchments; investigate before investing.')


def detail_model(screening,facility_evidence,selected):
    row=next((r for r in records(screening) if r['county_fips']==selected),None)
    if row is None:
        return None
    quarters=[]
    for q in ('CY2025Q1','CY2026Q1'):
        quarters.append(dict(quarter=q,**{f:row[f+'_'+q] for f in ('hprd','contract_hours','resident_days','reporting_homes','observed_providers','zero_valid_providers','observed_days','valid_days','excluded_days','coverage')}))
    labor=[]
    from src.contracts import SOCs
    for occupation,soc in SOCs.items():
        labor.append(dict(occupation=occupation.upper(),soc=soc,**{f:row[occupation+'_'+f] for f in ('employment','jobs_per_1000','median_hourly_wage','employment_status','jobs_per_1000_status','median_hourly_wage_status')}))
    evidence=[r for r in records(facility_evidence) if r['county_fips']==selected]
    return dict(row=row,quarters=quarters,labor=labor,facilities=evidence)


def detail_action(selected,shortlist):
    return Action(kind='remove' if selected in shortlist else 'add',county_fips=selected)


def render_detail(st,screening,facility_evidence,selected,shortlist,metadata):
    model=detail_model(screening,facility_evidence,selected)
    st.subheader('County evidence')
    if model is None:
        st.info('Select an eligible county from the map, scatterplot or ranked table.')
        return None
    r=model['row']
    st.markdown(f"**{r['county_name'] or 'Unresolved county'}, {r['state']} · {r['county_fips']}**")
    st.caption(f"PBJ CY2025Q1 / CY2026Q1 · OEWS May {metadata.labor_year}")
    for col,q in zip(st.columns(2),model['quarters']):
        with col:
            st.markdown('**'+q['quarter']+'**')
            st.metric('Contract HPRD',display(q['hprd']))
            st.write(f"Hours H: {display(q['contract_hours'],2)}")
            st.write(f"Resident-days R: {display(q['resident_days'],0)}")
            st.write(f"Reporting homes N: {q['reporting_homes']}")
            st.write(f"Valid / observed days: {q['valid_days']:,} / {q['observed_days']:,}")
            st.write(f"V/U: {display(q['coverage'])}; excluded days: {q['excluded_days']:,}")
            st.write(f"Observed homes: {q['observed_providers']}; zero-valid homes: {q['zero_valid_providers']}")
    st.write(f"Absolute HPRD change: {display(r['delta'])}")
    st.write(f"Score {display(r['score'],1)} / 100 · fixed reference {r['reference_n']:,} counties")
    st.write(f"Persistent demand {display(r['persistent_demand'])}; supply density {display(r['supply_density'],2)} jobs / 1,000")
    st.write(f"Demand percentile {display(r['demand_percentile'],2)}; supply percentile {display(r['supply_percentile'],2)}")
    st.markdown(f"**Labor area {r['area_id'] or 'unavailable'}: {r['area_name'] or 'unavailable'}**")
    st.caption('Shared area estimates, not county employment or available applicants. Counties in the same area repeat the complete estimate.')
    st.write('Area employment (three occupations): '+display(r['area_employment'],0))
    for labor in model['labor']:
        st.markdown(f"**{labor['occupation']} · {labor['soc']}**")
        st.write('Employment: '+display(labor['employment'],0)+' ('+labor['employment_status']+')')
        st.write('Jobs per 1,000: '+display(labor['jobs_per_1000'],2)+' ('+labor['jobs_per_1000_status']+')')
        st.write('Median hourly wage: '+display(labor['median_hourly_wage'],2)+' ('+labor['median_hourly_wage_status']+')')
    st.caption('Quality flags: '+(', '.join(r['quality_flags']) or 'none recorded'))
    with st.expander('Facility evidence by quarter'):
        st.dataframe(pd.DataFrame(model['facilities']),hide_index=True,width='stretch')
    if st.button('Remove from shortlist' if selected in shortlist else 'Add to shortlist',key='detail_shortlist'):
        return detail_action(selected,shortlist)
    return None
