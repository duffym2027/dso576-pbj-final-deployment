"""Piece 7: pure validated state transitions and one eligible FIPS set."""
from src.config import QUARTERS
from src.contracts import UIState,Action,ControlResult,SOCs


def records(screening):
    return screening.to_pylist() if hasattr(screening,'to_pylist') else screening


def defaults(screening,shortlist=frozenset()):
    return UIState(states=frozenset(r['state'] for r in records(screening)),demand_min=0.,min_homes=5,shortlist=shortlist)


def reasons(row,state):
    result=[]
    if row['state'] not in state.states:
        result.append('state_not_selected')
    for q in QUARTERS:
        if row['hprd_'+q] is None:
            result.append('missing_rate_'+q)
        if row['reporting_homes_'+q]<state.min_homes:
            result.append('too_few_homes_'+q)
    current=row['hprd_CY2026Q1']
    if current is not None and current<state.demand_min:
        result.append('below_demand_minimum')
    if any(row[o+'_'+f] is None for o in SOCs for f in ('employment','jobs_per_1000')):
        result.append('incomplete_labor_supply')
    if row['geography_status']!='mapped':
        result.append(row['geography_status'])
    return tuple(result)


def resolve(screening,state,action=None):
    rows=records(screening)
    # Revalidate even callers using model_copy; no bypass around the public boundary.
    state=UIState.model_validate(state.model_dump())
    if action is not None:
        action=Action.model_validate(action.model_dump())
        if action.kind=='reset':
            state=defaults(rows,state.shortlist)
        elif action.kind=='set_filters':
            changes={f:getattr(action,f) for f in ('states','demand_min','min_homes') if getattr(action,f) is not None}
            state=UIState.model_validate(state.model_dump()|changes)
    exclusions={r['county_fips']:reasons(r,state) for r in rows}
    eligible=frozenset(c for c,rs in exclusions.items() if not rs)
    selected=state.selected_county if state.selected_county in eligible else None
    if action is not None and action.kind=='select':
        if action.county_fips is None or action.county_fips in eligible:
            selected=action.county_fips
    state=UIState.model_validate(state.model_dump()|dict(selected_county=selected))
    return ControlResult(state,eligible,exclusions)
