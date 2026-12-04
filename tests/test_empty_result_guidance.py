"""R4.2: verified recovery guidance must not apply its suggested filters."""
import re
from pathlib import Path

from streamlit.testing.v1 import AppTest

from src.contracts import Action
from src.controls import defaults, resolve
from src.runtime import load_bundle


ROOT = Path(__file__).resolve().parents[1]


def empty_message(app):
    return next(item.value for item in app.info if item.value.startswith('No eligible counties.'))


def assert_filters(app, demand, homes):
    assert app.multiselect[0].value == ['VT']
    assert app.number_input[0].value == demand
    assert app.number_input[1].value == homes
    state = app.session_state['business']
    assert (state.states, state.demand_min, state.min_homes) == (frozenset({'VT'}), demand, homes)


def test_vermont_verified_homes_suggestion_does_not_change_filters():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=20).run()
    app.multiselect[0].set_value(['VT']).run()
    assert not app.exception
    assert_filters(app, 0., 5)
    assert not resolve(load_bundle(ROOT/'config.yaml').screening, app.session_state['business']).eligible_ids
    message = empty_message(app)
    assert 'VT' in message
    assert 'Minimum reporting homes from 5 to 4 would return 4 counties' in message
    assert 'other filters held fixed' in message
    assert 'both quarters' in message
    assert 'very few facilities' in message
    bundle = load_bundle(ROOT/'config.yaml')
    changed = resolve(bundle.screening, app.session_state['business'], Action(kind='set_filters', min_homes=4))
    assert len(changed.eligible_ids) == 4
    assert {r['county_name'] for r in bundle.screening.to_pylist() if r['county_fips'] in changed.eligible_ids} == {
        'Bennington', 'Chittenden', 'Washington', 'Orleans'}
    app.run()
    assert_filters(app, 0., 5)
    app.number_input[1].set_value(4).run()
    assert not app.exception
    assert not any(item.value.startswith('No eligible counties.') for item in app.info)


def test_combined_restrictions_do_not_claim_single_change_recovers_counties():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=20).run()
    app.multiselect[0].set_value(['VT']).run()
    app.number_input[0].set_value(100.).run()
    assert not app.exception
    assert_filters(app, 100., 5)
    bundle = load_bundle(ROOT/'config.yaml')
    state = app.session_state['business']
    for patch in ({'min_homes': 1}, {'demand_min': 0.}, {'states': defaults(bundle.screening).states}):
        assert not resolve(bundle.screening, state, Action(kind='set_filters', **patch)).eligible_ids
    message = empty_message(app)
    assert 'None of the tested single-filter changes returns results' in message
    assert 'Minimum reporting homes' in message
    assert 'Minimum current-quarter contract HPRD' in message
    assert 'States' in message
    assert 'more than one change may be needed' in message
    assert 'would return' not in message
    app.run()
    assert_filters(app, 100., 5)


def test_suggestions_follow_changed_data_and_keep_missing_evidence_excluded():
    from src.explanations import empty_result_guidance

    bundle = load_bundle(ROOT/'config.yaml')
    base = next(r for r in bundle.screening.to_pylist() if r['county_name'] == 'Bennington' and r['state'] == 'VT')
    usable = base | dict(reporting_homes_CY2025Q1=3, reporting_homes_CY2026Q1=2)
    missing = usable | dict(county_fips='50099', hprd_CY2025Q1=None,
                            reporting_homes_CY2025Q1=4, reporting_homes_CY2026Q1=4)
    rows = [usable, missing]
    state = defaults(rows)
    before = state.model_dump()
    message = empty_result_guidance(rows, state)
    assert 'Minimum reporting homes from 5 to 2 would return 1 county' in message
    assert len(resolve(rows, state, Action(kind='set_filters', min_homes=2)).eligible_ids) == 1
    assert state.model_dump() == before
    assert empty_result_guidance(rows, resolve(rows, state, Action(kind='set_filters', min_homes=2)).state) == ''


def test_demand_suggestion_round_trips_through_app_input():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=20).run()
    app.multiselect[0].set_value(['VT'])
    app.number_input(key='filter_homes').set_value(4)
    app.number_input(key='filter_demand').set_value(100.).run()
    assert not app.exception
    assert_filters(app, 100., 4)

    message = empty_message(app)
    match = re.search(r'HPRD \(CY2026Q1\) from 100 to (\d+\.\d{2}) would return (\d+) (county|counties) with', message)
    assert match, message
    advertised, count, noun = match[1], int(match[2]), match[3]
    assert (advertised, count, noun) == ('1.64', 1, 'county')

    widget = app.number_input(key='filter_demand')
    value = float(advertised)
    assert float(widget.proto.format % value) == float(advertised)
    widget.set_value(value).run()
    assert not app.exception
    assert_filters(app, value, 4)
    assert not any(item.value.startswith('No eligible counties.') for item in app.info)
    ranked = next(item.value for item in app.dataframe if 'county_fips' in item.value.columns)
    assert len(ranked) == count
    assert ranked['county_name'].tolist() == ['Bennington']

    bundle = load_bundle(ROOT/'config.yaml')
    assert len(resolve(bundle.screening, app.session_state['business']).eligible_ids) == count


def test_empty_state_selection_and_unavailable_data_do_not_promise_recovery():
    from src.explanations import empty_result_guidance

    bundle = load_bundle(ROOT/'config.yaml')
    state = resolve(bundle.screening, defaults(bundle.screening),
                    Action(kind='set_filters', states=frozenset())).state
    message = empty_result_guidance(bundle.screening, state)
    count = len(resolve(bundle.screening, state,
                        Action(kind='set_filters', states=defaults(bundle.screening).states)).eligible_ids)
    assert f'Changing States to all loaded states would return {count} counties' in message
    assert state.states == frozenset()
    missing = next(r for r in bundle.screening.to_pylist() if r['state'] == 'VT') | dict(hprd_CY2025Q1=None)
    message = empty_result_guidance([missing], defaults([missing]))
    assert 'would return' not in message
    assert 'Missing quarterly rates' in message
    assert 'would return' not in empty_result_guidance([], defaults([]))
