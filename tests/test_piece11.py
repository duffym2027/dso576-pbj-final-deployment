from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from src.runtime import load_bundle,load_prepared_bundle,cache_key
from src.sources import SourceError


def test_runtime_compatible_and_stale_code(monkeypatch):
    import src.runtime as runtime
    bundle=load_prepared_bundle(Path('config.yaml'))
    assert len(bundle.screening)==3223 and bundle.metadata.reference_n==2792
    original=runtime.sha256
    monkeypatch.setattr(runtime,'sha256',lambda p:'0'*64 if Path(p).name=='scoring.py' else original(p))
    with pytest.raises(SourceError,match='Stale screening processing code'):
        load_prepared_bundle(Path('config.yaml'))


def test_app_sessions_filters_shortlist_and_no_raw_network(monkeypatch):
    import src.sources as sources
    import src.data as data
    import src.normalize as normalization
    import src.views as views
    import streamlit as st
    st.cache_data.clear()
    map_builds=[]
    original_map=views.map_chart
    def counted_map(screening,counties,eligible_ids,selected=None):
        map_builds.append((eligible_ids,selected))
        return original_map(screening,counties,eligible_ids,selected)
    monkeypatch.setattr(views,'map_chart',counted_map)
    def no_preparation(*args,**kwargs):
        raise AssertionError('raw preparation during UI')
    monkeypatch.setattr(data,'normalize_pbj',no_preparation)
    monkeypatch.setattr(normalization,'prepare_geography',no_preparation)
    monkeypatch.setattr(sources,'inspect_pbj',no_preparation)
    monkeypatch.setattr(sources,'urlopen',lambda *a,**k:(_ for _ in ()).throw(AssertionError('network during UI')))
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=20).run()
    assert not app.exception
    assert 'eligible 717' in app.info[0].value
    assert all(x.disabled for x in app.get('download_button'))
    assert len(map_builds)==1
    app.run()
    assert len(map_builds)==1  # Repeated view reuses a checked, identical map.
    app.multiselect[0].set_value([]).run()
    assert not app.exception and 'eligible 0' in app.info[0].value
    assert len(map_builds)==2 and map_builds[-1][0]==frozenset()
    next(b for b in app.button if b.label=='Reset filters').click().run()
    assert 'eligible 717' in app.info[0].value
    assert len(map_builds)==2  # Reset can reuse the original national view.
    # Inject the same explicit Action through business state to exercise the full
    # detail/add/export adapter; real DOM chart selection is checked in Chrome.
    from src.controls import resolve
    from src.contracts import Action
    bundle=load_bundle(Path('config.yaml'))
    state=resolve(bundle.screening,app.session_state['business'],Action(kind='select',county_fips='06055')).state
    app.session_state['business']=state
    app.run()
    assert not app.exception
    assert any('unavailable' in x.value for x in app.markdown)
    next(b for b in app.button if b.label=='Add to shortlist').click().run()
    assert app.session_state['business'].shortlist=={'06055'}
    app.multiselect[0].set_value([]).run()
    assert app.session_state['business'].selected_county is None
    assert app.session_state['business'].shortlist=={'06055'}
    assert all(not x.disabled for x in app.get('download_button'))
    second=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=20).run()
    assert second.session_state['business'].shortlist==frozenset()
    assert app.session_state['business'].shortlist=={'06055'}


def test_missing_artifact_instructions(monkeypatch):
    import src.runtime as runtime
    def missing(*args):
        raise FileNotFoundError('prepared artifacts missing')
    monkeypatch.setattr(runtime,'cache_key',missing)
    app=AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=20).run()
    assert not app.exception
    assert 'unavailable or incompatible' in app.error[0].value
    commands = [block.value for block in app.code]
    assert any('uv run python -m src.deployment --config config.yaml --verify' in command for command in commands)
    assert any('uv run python -m src.prepare --config config.yaml' in command for command in commands)
