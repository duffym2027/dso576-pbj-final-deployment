"""Thin Streamlit adapter. Business rules remain in pure modules."""
# Final integrated release: calculations and prepared data are independently checked.
from datetime import datetime,timezone
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.contracts import Action
from src.controls import defaults,resolve
from src.explanations import exclusion_explanations
from src.runtime import cache_key,load_bundle
from src.shortlist import update_shortlist,export_shortlist
from src.contract_status import status_fields
from src.views import render_linked,render_detail,selection_action,small_home_warning,column_labels,LIMITATIONS,map_chart

CONFIG=Path(__file__).with_name('config.yaml')
st.set_page_config(page_title='Nurse Market Explorer',layout='wide')


@st.cache_data(show_spinner='Loading checked local artifacts…')
def cached_bundle(config_path,key):
    return load_bundle(Path(config_path))


@st.cache_data(show_spinner=False,max_entries=16)
def cached_map(publication_key,eligible_ids,selected,_screening,_counties):
    # The checked publication key covers code, configuration and every artifact.
    return map_chart(_screening,_counties,eligible_ids,selected)


def advance(state):
    st.session_state['business']=state
    st.session_state['ui_epoch']=st.session_state.get('ui_epoch',0)+1
    st.session_state['seen_events']={}


def normalize_demand_input():
    # Keep the widget's displayed precision and the applied threshold identical.
    st.session_state['filter_demand']=round(float(st.session_state['filter_demand']),8)


def main():
    st.title('Nurse Market Explorer')
    st.caption('County screening for recruiting research and client calls')
    try:
        key=cache_key(CONFIG)
        bundle=cached_bundle(str(CONFIG),key)
    except (OSError,ValueError,KeyError) as exc:
        st.error(f'Prepared data unavailable or incompatible: {exc}')
        st.write('For a hosted copy, restore the matching deployment directory and verify it with:')
        st.code('uv run python -m src.deployment --config config.yaml --verify')
        st.write('For a private preparation checkout, rebuild explicitly before starting the app:')
        st.code('uv run python -m src.prepare --config config.yaml')
        st.stop()
    t=bundle.screening
    meta=bundle.metadata
    rows=t.to_pylist()
    if 'business' not in st.session_state:
        advance(defaults(t))
    state=st.session_state['business']
    with st.sidebar:
        st.header('Filters')
        st.caption('Fixed comparison: CY2025Q1 / CY2026Q1; all three occupations.')
        if st.button('Reset filters'):
            state=resolve(t,state,Action(kind='reset')).state
            advance(state)
            for name,value in [('states',sorted(state.states)),('demand',state.demand_min),('homes',state.min_homes)]:
                st.session_state['filter_'+name]=value
        loaded_states=sorted({r['state'] for r in rows})
        states=st.multiselect('States',loaded_states,default=sorted(state.states),key='filter_states')
        demand=st.number_input('Minimum current-quarter contract HPRD (CY2026Q1)',min_value=0.,max_value=1000000.,value=state.demand_min,step=.0001,format='%.8f',key='filter_demand',on_change=normalize_demand_input)
        st.caption('This filter uses CY2026Q1. The score uses the lower contract HPRD of CY2025Q1 and CY2026Q1. Two quarters do not show what happened between them.')
        homes=st.number_input('Minimum reporting homes',min_value=1,value=state.min_homes,step=1,key='filter_homes')
        if homes<5:
            st.warning('Below five homes, a county rate may reflect very few facilities; investigate the evidence.')
    controls=resolve(t,state,Action(kind='set_filters',states=frozenset(states),demand_min=demand,min_homes=homes))
    if controls.state!=state:
        advance(controls.state)
    state=controls.state
    st.session_state['business']=state
    geometries=sum(r['geometry'] is not None for r in bundle.counties.to_pylist())
    st.info(f'{meta.mode.upper()} data · PBJ CY2025Q1 / CY2026Q1 · OEWS May {meta.labor_year} · geometry {geometries:,}/{len(rows):,} counties · fixed scorable reference {meta.reference_n:,} · eligible {len(controls.eligible_ids):,}')
    st.caption(LIMITATIONS)
    with st.expander('Score formula and interpretation'):
        st.write('Equal weighting reflects an account manager’s two needs: evidence that homes use contract staffing and a workforce base to investigate for recruitment. Giving both the same exponent prevents either need from dominating by design. This is a screening assumption, not a fitted or validated business return model.')
        st.write(f'Score = sqrt(P(persistent demand) × P(supply density)). Persistent demand = min(both quarterly HPRD); supply density = sum of three occupations’ jobs per 1,000. P = 100 × (average ascending rank − 1) / (n − 1); ties use average rank, singleton P=50. Fixed reference n={meta.reference_n:,} before filters and home/demand thresholds. Relative screening priority, not validated return on investment.')
        if meta.reference_n==0:
            st.warning('No reference population; percentiles and scores are unavailable. No fallback ranking is substituted.')
    left,right=st.columns([2,1],gap='large')
    def select_county(source,widget_key,table_ids=()):
        # Selection callbacks run before the page, so its evidence and outline
        # are drawn once with the new county rather than drawing then rerunning.
        current=st.session_state['business']
        eligible=resolve(t,current).eligible_ids
        action=selection_action(source,st.session_state.get(widget_key,{}),eligible,table_ids)
        if action:
            updated=resolve(t,current,action).state
            if updated!=current:
                advance(updated)

    with left:
        render_linked(st,t,bundle.counties,controls,str(st.session_state.get('ui_epoch',0)),
            on_select=select_county,map_figure=cached_map(key,controls.eligible_ids,state.selected_county,t,bundle.counties))
    with right:
        action=render_detail(st,t,bundle.facilities,state.selected_county,state.shortlist,meta)
        if action:
            st.session_state['business']=update_shortlist(state,action,controls.eligible_ids)
            st.rerun()
    st.subheader(f'Shortlist ({len(state.shortlist)})')
    selected_rows=[r for r in rows if r['county_fips'] in state.shortlist]
    shortlist_display=[{k:r[k] for k in ('county_fips','county_name','state','score','area_id','area_name')}|status_fields(r)|dict(current_filter_eligible=r['county_fips'] in controls.eligible_ids,exclusion_reasons=exclusion_explanations(r,state)) for r in selected_rows]
    if shortlist_display:
        st.dataframe(pd.DataFrame(shortlist_display),column_config=column_labels(),hide_index=True,width='stretch')
        for row in selected_rows:
            warning=small_home_warning(row)
            if warning:
                st.warning(f"{row['county_name'] or row['county_fips']}, {row['state']} ({row['county_fips']}): {warning}")
            explanations=exclusion_explanations(row,state)
            if explanations:
                st.markdown(f"**{row['county_name'] or row['county_fips']}, {row['state']} ({row['county_fips']}) — outside current filters**")
                for explanation in explanations:
                    st.write(explanation)
    else:
        st.caption('Select a county, inspect its evidence, then add it to your shortlist.')
    remove=st.selectbox('County to remove',sorted(state.shortlist),index=None,placeholder='Choose a shortlisted county')
    a,b=st.columns(2)
    if a.button('Remove selected county',disabled=remove is None):
        st.session_state['business']=update_shortlist(state,Action(kind='remove',county_fips=remove),controls.eligible_ids)
        st.rerun()
    if b.button('Clear shortlist',disabled=not state.shortlist):
        st.session_state['business']=update_shortlist(state,Action(kind='clear'),controls.eligible_ids)
        st.rerun()
    out=export_shortlist(state,t,controls,meta,bundle.source,bundle.quality,datetime.now(timezone.utc))
    a,b=st.columns(2)
    a.download_button('Export shortlist CSV',out.csv_bytes or b'',file_name='nurse-market-shortlist.csv',mime='text/csv',disabled=out.csv_bytes is None)
    b.download_button('Export source and quality JSON',out.metadata_json_bytes or b'',file_name='nurse-market-metadata.json',mime='application/json',disabled=out.metadata_json_bytes is None)
    st.caption('Spreadsheet import: set county_fips and area_id to Text to preserve leading zeros. Empty cells mean unavailable; list fields contain JSON arrays. Shortlist belongs only to this browser session.')


main()
