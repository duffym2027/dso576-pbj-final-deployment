"""Cross-contribution regression checks for the final team branch."""
import csv
from datetime import datetime,timezone
import io
import json
from pathlib import Path

import pyarrow.parquet as pq
import pytest
from streamlit.testing.v1 import AppTest

from src.contract_status import contract_status,status_fields
from src.contracts import Action
from src.controls import defaults,resolve
from src.county_corrections import corrections
from src.data import connect,normalize_quarter
from src.facility_identity import attach_identities
from src.runtime import load_bundle
from src.shortlist import export_shortlist
from src.views import map_chart,scatter_chart
from test_piece3 import row,source

ROOT=Path(__file__).resolve().parents[1]


@pytest.mark.parametrize('hours,days,status',[
    (0,100,'Zero reported contract hours'),(0.00001,100,'Positive reported contract hours'),
    (None,100,'Unavailable'),(float('nan'),100,'Unavailable'),(0,0,'Unavailable'),
    (-1,100,'Unavailable'),(1,float('inf'),'Unavailable')])
def test_helens_exact_zero_is_never_confused_with_unavailable(hours,days,status):
    assert contract_status(hours,days)==status


def test_devens_reassignment_and_michaels_identity_precede_aggregation(tmp_path):
    rows=[row(PROVNUM='255101',STATE='MS',COUNTY_FIPS='081',PROVNAME='Quarter name',CITY='McComb',Hrs_RN_ctr='1',Hrs_LPN_ctr='2',Hrs_CNA_ctr='3'),
          row(PROVNUM='255102',STATE='MS',COUNTY_FIPS='081',PROVNAME='Other home',CITY='Tupelo')]
    record=source(tmp_path,rows)
    output=tmp_path/'out'
    output.mkdir()
    con=connect(tmp_path/'work.duckdb',tmp_path/'spill',.25)
    try:
        report=normalize_quarter(con,record,{'MS':'28'},{'28081','28113'},output)
    finally:
        con.close()
    daily=pq.read_table(output/'pbj_daily.parquet').to_pylist()
    corrected=next(r for r in daily if r['provider_id']=='255101')
    assert corrected['county_fips']=='28113'
    assert (corrected['rn_ctr'],corrected['lpn_ctr'],corrected['cna_ctr'],corrected['census'])==(1.,2.,3.,10.)
    assert next(r for r in daily if r['provider_id']=='255102')['county_fips']=='28081'
    assert report['address_county_corrections']==1
    audit=pq.read_table(output/'county_corrections.parquet').to_pylist()
    assert audit==[dict(provider_id='255101',quarter='CY2025Q1',source_county_fips='28081',county_fips='28113')]
    names=pq.read_table(output/'facility_identity.parquet').to_pylist()
    assert next(r for r in names if r['provider_id']=='255101')['facility_city']=='McComb'
    assert next(r for r in corrections() if r['provider_id']=='065191')['county_fips']=='08031'


def test_quarter_identity_conflicts_and_partial_values_are_visible(tmp_path):
    rows=[row(PROVNAME='A',CITY='Town'),row(PROVNAME='B',CITY='Town',WorkDate='20250102'),
          row(PROVNUM='01A001',PROVNAME='Known',CITY='')]
    record=source(tmp_path,rows)
    output=tmp_path/'out'
    output.mkdir()
    con=connect(tmp_path/'work.duckdb',tmp_path/'spill',.25)
    try:
        normalize_quarter(con,record,{'AL':'01'},{'01001'},output)
    finally:
        con.close()
    identities=pq.read_table(output/'facility_identity.parquet').to_pylist()
    conflict=next(r for r in identities if r['provider_id']=='015009')
    assert conflict['facility_name'] is None and conflict['facility_city'] is None
    assert conflict['identity_status']=='Conflicting identities in quarter source'
    partial=next(r for r in identities if r['provider_id']=='01A001')
    assert partial['facility_name']=='Known' and partial['facility_city'] is None
    assert partial['identity_status']=='Incomplete identity in quarter source'
    original=[dict(provider_id='01A001',county_fips='01001',quarter='CY2025Q1',contract_hours=6.)]
    later=dict(partial,quarter='CY2026Q1',facility_name='Later name')
    enriched=attach_identities(original,identities+[later])
    assert enriched[0]['facility_name']=='Known' and enriched[0]['contract_hours']==6.
    assert original==[dict(provider_id='01A001',county_fips='01001',quarter='CY2025Q1',contract_hours=6.)]


def test_published_corrections_names_statuses_and_export_agree():
    bundle=load_bundle(ROOT/'config.yaml')
    facilities=bundle.facilities.to_pylist()
    by_id={r['provider_id']:r['county_fips'] for r in corrections()}
    for r in facilities:
        if r['provider_id'] in by_id:
            assert r['county_fips']==by_id[r['provider_id']]
        assert r['facility_name'] and r['facility_city']
    assert len(facilities)==29038
    rows=bundle.screening.to_pylist()
    candidate=next(r for r in rows if r['score'] is not None and 'Zero reported contract hours' in status_fields(r).values())
    state=defaults(rows).model_copy(update={'shortlist':frozenset({candidate['county_fips']})})
    controls=resolve(rows,state)
    out=export_shortlist(state,rows,controls,bundle.metadata,bundle.source,bundle.quality,datetime.now(timezone.utc))
    exported=next(csv.DictReader(io.StringIO(out.csv_bytes.decode())))
    assert {k:exported[k] for k in status_fields(candidate)}==status_fields(candidate)
    mapdata=[f for trace in map_chart(rows,bundle.counties,controls.eligible_ids).data for f in trace.geojson['features']]
    props=next(r['properties'] for r in mapdata if r['id']==candidate['county_fips'])
    assert {k:props[k] for k in status_fields(candidate)}==status_fields(candidate)
    chart=scatter_chart(rows,frozenset({candidate['county_fips']}))
    assert list(chart.data[0].customdata[0][6:])==list(status_fields(candidate).values())


def test_combined_flow_lauderdale_names_shortlist_filters_and_reset():
    app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=45).run()
    assert not app.exception
    bundle=load_bundle(ROOT/'config.yaml')
    state=resolve(bundle.screening,app.session_state['business'],Action(kind='select',county_fips='28075')).state
    assert state.selected_county=='28075'
    app.session_state['business']=state
    app.run()
    assert not app.exception
    evidence=next(t.value for t in app.dataframe if 'Facility name' in t.value.columns)
    current=evidence[evidence.Quarter.eq('CY2026Q1')].set_index('Provider ID')
    assert 'WHITE' in current.loc['25A123','Facility name'].upper()
    assert 'CHAMPION' in current.loc['25A418','Facility name'].upper()
    assert current.loc['25A123','City'].upper()=='MERIDIAN'
    next(b for b in app.button if b.label=='Add to shortlist').click().run()
    assert '28075' in app.session_state['business'].shortlist
    app.multiselect(key='filter_states').set_value(['VT']).run()
    assert not app.exception and '28075' in app.session_state['business'].shortlist
    assert any('Minimum reporting homes from 5 to 4 would return 4 counties' in x.value for x in app.info)
    assert all(not b.disabled for b in app.get('download_button'))
    app.number_input(key='filter_homes').set_value(4).run()
    assert not app.exception
    assert len(resolve(bundle.screening,app.session_state['business']).eligible_ids)==4
    next(b for b in app.button if b.label=='Reset filters').click().run()
    assert not app.exception
    assert app.number_input(key='filter_homes').value==5
