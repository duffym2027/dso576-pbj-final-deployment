"""Account-manager values/thresholds and complete, visible shortlist explanations."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

from src.contracts import Action
from src.controls import defaults, resolve
from src.explanations import exclusion_explanations
from src.runtime import load_bundle


def test_values_thresholds_and_all_failed_filters():
    bundle = load_bundle(Path('config.yaml'))
    rows = {row['county_fips']: row for row in bundle.screening.to_pylist()}
    state = resolve(bundle.screening, defaults(bundle.screening),
        Action(kind='set_filters', states=frozenset({'MS'}), demand_min=.55, min_homes=9)).state
    text = '\n'.join(exclusion_explanations(rows['27109'], state))
    assert 'State MN' in text and 'MS' in text
    assert 'CY2025Q1: 8 reporting homes; minimum 9' in text
    assert 'CY2026Q1: 8 reporting homes; minimum 9' in text
    assert '0.5356; minimum 0.55' in text
    assert exclusion_explanations(rows['28075'], state) == []
    missing = rows['27109'] | dict(hprd_CY2025Q1=None, rn_employment=None,
                                  geography_status='source_geography_unresolved')
    text = '\n'.join(exclusion_explanations(missing, state))
    assert 'CY2025Q1 contract HPRD is unavailable' in text
    assert 'RN employment' in text and 'county code is unresolved' in text


def test_shortlist_reason_visible_without_table_truncation():
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'), default_timeout=20).run()
    state = app.session_state['business']
    app.session_state['business'] = state.model_copy(update={'shortlist': frozenset({'27109', '28075'})})
    app.number_input[0].set_value(.55).run()
    assert not app.exception
    assert app.session_state['business'].shortlist == {'27109', '28075'}
    assert any('0.5356; minimum 0.55' in item.value for item in app.markdown)
    assert any('Olmsted' in item.value and 'outside current filters' in item.value for item in app.markdown)
    assert not any('Lauderdale' in item.value and 'outside current filters' in item.value for item in app.markdown)
