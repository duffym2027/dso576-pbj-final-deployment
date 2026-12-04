"""Linked presentation; explicit data/state in, selection actions out."""
import json
from functools import partial

import pandas as pd
import plotly.graph_objects as go

from src.contracts import Action
from src.scoring import ranked
from src.controls import records
from src.explanations import empty_result_guidance
from src.config import QUARTERS
from src.contract_status import contract_status, status_fields, STATUS_HELP

LAYER_ID='county-polygons' 
CURRENT='CY2026Q1'
SMALL_HOME_THRESHOLD=5


def small_home_warning(row):
    """Caution follows each quarter's evidence, independently of user filters."""
    affected=[f"{q}: {row['reporting_homes_'+q]}" for q in QUARTERS
              if row['reporting_homes_'+q]<SMALL_HOME_THRESHOLD]
    if not affected:
        return ''
    return ('Few reporting homes — '+ '; '.join(affected)+'. '
            'Rates and scores can reflect only a few facilities; inspect facility evidence '
            'before prioritizing outreach. Five homes is a screening caution, '
            'not a statistical confidence threshold.')


def display(value,digits=3):
    return 'unavailable' if value is None else (f'{value:,.{digits}f}' if isinstance(value,float) else str(value))


def buyer_summary(facilities,quarter,total_hours):
    """Positive-hour buyers and their concentration on the same valid-day base."""
    homes=[f for f in facilities if f['quarter']==quarter and f['contract_hours'] is not None and f['contract_hours']>0]
    largest=max((f['contract_hours'] for f in homes),default=0.)
    return {'Quarter':quarter,'Homes buying contract hours':len(homes),
            'Largest buyer share (%)':100*largest/total_hours if total_hours else None}


def missing_reason(row):
    """Explain unavailable scores without interpreting missing estimates as zero."""
    missing=[f'{o.upper()} {label}' for o in ('rn','lpn','cna') for field,label in
             [('employment','employment'),('jobs_per_1000','jobs per 1,000')]
             if row.get(o+'_'+field) is None]
    parts=[]
    if missing:
        parts.append('Missing workforce estimate: '+', '.join(missing)+'.')
    for q in QUARTERS:
        if row.get('hprd_'+q) is None:
            parts.append(q+': no usable contract-hours/resident-days rate.')
    if row.get('geography_status') not in ('mapped','labor_unavailable'):
        parts.append('County geometry or labor-area mapping is unavailable.')
    return ' '.join(parts) if row.get('score') is None else ''


def column_labels():
    import streamlit as st
    labels={'county_fips':'County FIPS','county_name':'County','state':'State','score':st.column_config.NumberColumn('Screening score / 100',format='%.1f'),
        'evidence_warning':'Reporting-home caution','hprd_CY2026Q1':st.column_config.NumberColumn('2026Q1 contract hours / resident-day',format='%.6f'),
        'reporting_homes_CY2025Q1':'2025Q1 reporting homes','reporting_homes_CY2026Q1':'2026Q1 reporting homes',
        'area_id':'Shared labor-area ID','area_name':'Shared labor area','current_filter_eligible':'Meets current filters',
        'exclusion_reasons':'Reasons outside current filters','contract_status_CY2025Q1':'2025Q1 contract use','contract_status_CY2026Q1':'2026Q1 contract use'}
    return labels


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
            evidence_warning=small_home_warning(r),
            availability=('Eligible for ranking' if eligible else 'Not scored' if unavailable else 'Outside current filters — score for context only'),
            unavailable_reason=missing_reason(r),
            **status_fields(r),
            fill=color,line=[255,150,0,255] if selected==c['county_fips'] else [245,245,245,150],line_width=3 if selected==c['county_fips'] else .5)
        features.append(dict(type='Feature',id=c['county_fips'],properties=props,geometry=json.loads(c['geometry'])))
    fig=go.Figure()
    for group,color in [('eligible',None),('filtered','#d2d7dc'),('unavailable','#968ca5')]:
        subset=[f for f in features if ('eligible' if f['properties']['eligible'] else 'unavailable' if lookup[f['id']]['score'] is None else 'filtered')==group]
        if not subset:
            continue
        tips=[]
        for f in subset:
            p=f['properties']
            tips.append(f"<b>{p['county_name']}, {p['state']}</b> ({f['id']})<br>{p['availability']}<br>{p['unavailable_reason']}<br>Score {p['score']} / 100<br>Current contract hours / resident-day {p['hprd']}<br>Homes 2025Q1 / 2026Q1: {p['homes_prior']} / {p['homes_current']}<br>CY2025Q1: {p['contract_status_CY2025Q1']}<br>CY2026Q1: {p['contract_status_CY2026Q1']}<br>{p['evidence_warning']}<br>Area {p['area_id']}: {p['area_name']}")
        # Hover text already carries the complete evidence. Avoid sending a
        # second copy of those long labels in unused GeoJSON properties.
        transport=[dict(f,properties={key:f['properties'][key] for key in
            ('county_fips','eligible','line','evidence_warning','contract_status_CY2025Q1','contract_status_CY2026Q1')}) for f in subset]
        fig.add_trace(go.Choroplethmap(name=group,geojson={'type':'FeatureCollection','features':transport},
            locations=[f['id'] for f in subset],customdata=[[f['id']] for f in subset],
            z=[lookup[f['id']]['score'] or 0 for f in subset],zmin=0,zmax=100,
            colorscale=[[0,color],[1,color]] if color else [[0,'#dcf0f5'],[1,'#146091']],
            showscale=False,text=tips,hovertemplate='%{text}<extra></extra>',
            marker={'opacity':.9,'line':{'color':['#ff9600' if f['id']==selected else '#f5f5f5' for f in subset],
                'width':[3 if f['id']==selected else .4 for f in subset]}}))
    # Bundled white background avoids a tile service, token, or external GeoJSON.
    fig.update_layout(map={'style':'white-bg','center':{'lat':38,'lon':-98},'zoom':2.3},
        height=430,margin={'l':0,'r':0,'t':0,'b':0},clickmode='event+select',showlegend=False,uirevision='county-map')
    return fig


def scatter_chart(screening,eligible_ids,selected=None):
    rows=eligible_rows(screening,eligible_ids)
    fig=go.Figure(go.Scatter(x=[r['hprd_'+CURRENT] for r in rows],y=[r['supply_density'] for r in rows],
        mode='markers',customdata=[[r['county_fips'],r['county_name'],r['state'],r['area_id'],r['area_employment'],small_home_warning(r),*status_fields(r).values()] for r in rows],
        marker=dict(size=9,color=[r['score'] for r in rows],cmin=0,cmax=100,colorscale='Blues',colorbar=dict(title='Score / 100'),
                    line=dict(color=['orange' if r['county_fips']==selected else 'white' for r in rows],width=[3 if r['county_fips']==selected else 1 for r in rows])),
        hovertemplate='%{customdata[1]}, %{customdata[2]} (%{customdata[0]})<br/>Current HPRD %{x:.3f}<br/>Supply %{y:.2f} jobs / 1,000<br/>Area %{customdata[3]}<br/>Area employment %{customdata[4]:,.0f}<br/>Score %{marker.color:.1f}<br/>%{customdata[5]}<br/>CY2025Q1: %{customdata[6]}<br/>CY2026Q1: %{customdata[7]}<extra></extra>'))
    fig.update_layout(xaxis_title='Current contract hours per resident-day (CY2026Q1)',yaxis_title='Supply density (jobs per 1,000)',height=400,margin=dict(l=10,r=10,t=20,b=10))
    return fig


def selection_action(source,event,eligible_ids,table_ids=()):
    selection=event.get('selection',{}) if event else {}
    candidate=None
    if source=='map':
        points=selection.get('points',[])
        if points and points[0].get('customdata'):
            candidate=points[0]['customdata'][0]
    elif source=='scatter':
        points=selection.get('points',[])
        if points and points[0].get('customdata'):
            candidate=points[0]['customdata'][0]
    elif source=='table':
        rows=selection.get('rows',[])
        if rows and 0<=rows[0]<len(table_ids):
            candidate=table_ids[rows[0]]
    return Action(kind='select',county_fips=candidate) if candidate in eligible_ids else None


def render_linked(st,screening,counties,controls,widget_suffix='',on_select=None,map_figure=None):
    ids=controls.eligible_ids
    selected=controls.state.selected_county
    st.subheader('County opportunity screen')
    st.caption('Score 0–100: pale blue → dark blue. Gray = filtered; purple = unavailable. Orange outline = selected. Pan/zoom for AK, HI and PR.')
    map_key='map_'+widget_suffix
    map_event=st.plotly_chart(map_figure if map_figure is not None else map_chart(screening,counties,ids,selected),key=map_key,on_select=partial(on_select,'map',map_key) if on_select else 'rerun',selection_mode='points',width='stretch')
    st.subheader('Demand vs. labor supply')
    st.caption('Compare realized contract use with workforce concentration. Counties sharing an OEWS area repeat its estimates and form horizontal bands; these are screening signals, not profitability estimates.')
    scatter_key='scatter_'+widget_suffix
    scatter_event=st.plotly_chart(scatter_chart(screening,ids,selected),key=scatter_key,on_select=partial(on_select,'scatter',scatter_key) if on_select else 'rerun',selection_mode='points',width='stretch')
    rows=[dict(r,evidence_warning=small_home_warning(r),**status_fields(r)) for r in eligible_rows(screening,ids)]
    st.subheader('Ranked counties — selection fallback')
    if not rows:
        st.info(empty_result_guidance(screening, controls.state))
    columns=['county_name','state','score','reporting_homes_CY2025Q1','reporting_homes_CY2026Q1','hprd_CY2026Q1','contract_status_CY2025Q1','contract_status_CY2026Q1','evidence_warning','county_fips','area_id']
    table_key='table_'+widget_suffix
    table_ids=tuple(r['county_fips'] for r in rows)
    table_event=st.dataframe(pd.DataFrame(rows,columns=columns),column_config=column_labels(),hide_index=True,on_select=partial(on_select,'table',table_key,table_ids) if on_select else 'rerun',selection_mode='single-row',key=table_key,width='stretch')
    with st.expander('Why are some counties not scored?'):
        unscored=[dict(county_fips=r['county_fips'],county_name=r['county_name'],state=r['state'],reason=missing_reason(r)) for r in records(screening) if r['score'] is None]
        st.dataframe(pd.DataFrame(unscored),column_config=column_labels()|{'reason':'Why no score'},hide_index=True,width='stretch')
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
    zeros=[q for q,status in status_fields(r).items() if status=='Zero reported contract hours']
    if zeros:
        st.warning('Zero reported contract hours: '+', '.join(q.removeprefix('contract_status_') for q in zeros)+'. Zero reported use does not prove no staffing need.')
    st.caption(STATUS_HELP)
    for col,q in zip(st.columns(2),model['quarters']):
        with col:
            st.markdown('**'+q['quarter']+'**')
            st.write(contract_status(q['contract_hours'],q['resident_days']))
            st.metric('Contract hours / resident-day',display(q['hprd'],6))
            st.write(f"Hours H: {display(q['contract_hours'],2)}")
            st.write(f"Resident-days R: {display(q['resident_days'],0)}")
            st.write(f"Reporting homes N: {q['reporting_homes']}")
            st.write(f"Valid / observed days: {q['valid_days']:,} / {q['observed_days']:,}")
            st.write(f"V/U: {display(q['coverage'])}; excluded days: {q['excluded_days']:,}")
            st.write(f"Observed homes: {q['observed_providers']}; zero-valid homes: {q['zero_valid_providers']}")
    st.write(f"Absolute HPRD change: {display(r['delta'])}")
    st.write(f"Score {display(r['score'],1)} / 100 · fixed reference {r['reference_n']:,} counties")
    warning=small_home_warning(r)
    if warning:
        st.warning(warning)
    st.write(f"Lower of the two quarterly contract rates {display(r['persistent_demand'],6)} hours / resident-day; supply density {display(r['supply_density'],2)} jobs / 1,000")
    st.write(f"Demand percentile {display(r['demand_percentile'],2)}; supply percentile {display(r['supply_percentile'],2)}")
    st.markdown(f"**Labor area {r['area_id'] or 'unavailable'}: {r['area_name'] or 'unavailable'}**")
    st.caption('Shared area estimates, not county employment or available applicants. Counties in the same area repeat the complete estimate.')
    st.write('Area employment (three occupations): '+display(r['area_employment'],0))
    for labor in model['labor']:
        st.markdown(f"**{labor['occupation']} · {labor['soc']}**")
        st.write('Area employment: '+display(labor['employment'],0)+(' jobs' if labor['employment'] is not None else ' — not published by BLS'))
        st.write('Jobs per 1,000: '+display(labor['jobs_per_1000'],2)+('' if labor['jobs_per_1000'] is not None else ' — not published by BLS'))
        st.write('Median hourly wage: '+('$'+display(labor['median_hourly_wage'],2) if labor['median_hourly_wage'] is not None else 'unavailable — BLS did not publish this wage estimate'))
    st.caption('Quality flags: '+(', '.join(r['quality_flags']) or 'none recorded'))
    buyers=[]
    for q in QUARTERS:
        buyers.append(buyer_summary(model['facilities'],q,r['contract_hours_'+q]))
    st.dataframe(pd.DataFrame(buyers),column_config={'Largest buyer share (%)':st.column_config.NumberColumn('Largest buyer share (%)',format='%.1f')},hide_index=True,width='stretch')
    st.caption('Buyer counts are homes with positive observed contract hours. Reporting homes can include zero buyers. A few buyers can dominate a county total.')
    with st.expander('Facility evidence by quarter'):
        st.caption('Facility names and cities are reported in the PBJ file for that quarter. Verify current contact information before outreach. Missing identities are marked unavailable; conflicts are withheld.')
        evidence=pd.DataFrame(model['facilities'])
        first=['provider_id','facility_name','facility_city','quarter','identity_status']
        for field in first:
            if field not in evidence:
                evidence[field]=None
        shown=evidence[first+[field for field in evidence if field not in first]].copy()
        for field in ('facility_name','facility_city','identity_status'):
            shown[field]=shown[field].fillna('Unavailable')
        facility_labels={'provider_id':'Provider ID','facility_name':'Facility name','facility_city':'City','quarter':'Quarter','identity_status':'Identity status',
            'county_fips':'County FIPS','contract_hours':'Contract hours','resident_days':'Resident-days',
            'hprd':'Contract hours / resident-day','observed_days':'Observed days','valid_days':'Valid days',
            'excluded_days':'Excluded days','coverage':'Valid / observed days','quality_flags':'Quality notes'}
        st.dataframe(shown.rename(columns=facility_labels),column_config={
            'Contract hours':st.column_config.NumberColumn(format='%.2f'),
            'Resident-days':st.column_config.NumberColumn(format='%.0f'),
            'Contract hours / resident-day':st.column_config.NumberColumn(format='%.6f'),
            'Valid / observed days':st.column_config.NumberColumn(format='%.3f')},hide_index=True,width='stretch')
    if st.button('Remove from shortlist' if selected in shortlist else 'Add to shortlist',key='detail_shortlist'):
        return detail_action(selected,shortlist)
    return None
