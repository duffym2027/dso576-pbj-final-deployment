"""Readable shortlist exclusions; machine codes remain stable in CSV exports."""
from decimal import Decimal, ROUND_FLOOR

from src.controls import reasons


def exclusion_explanations(row, state):
    messages = []
    for code in reasons(row, state):
        if code == 'state_not_selected':
            messages.append(f"State {row['state']} is outside the selected states ({', '.join(sorted(state.states)) or 'none'}).")
        elif code.startswith('missing_rate_'):
            period = code.removeprefix('missing_rate_')
            messages.append(f'{period} contract HPRD is unavailable; both quarters are required.')
        elif code.startswith('too_few_homes_'):
            period = code.removeprefix('too_few_homes_')
            messages.append(f"{period}: {row['reporting_homes_'+period]} reporting homes; minimum {state.min_homes} required.")
        elif code == 'below_demand_minimum':
            messages.append(f"Current-quarter contract HPRD (CY2026Q1) is {row['hprd_CY2026Q1']:.4f}; minimum {state.demand_min:g} required.")
        elif code in ('incomplete_labor_supply', 'labor_unavailable'):
            missing = [f'{occupation.upper()} {label}' for occupation in ('rn', 'lpn', 'cna')
                       for field, label in (('employment', 'employment'), ('jobs_per_1000', 'jobs per 1,000'))
                       if row[occupation+'_'+field] is None]
            message = 'Workforce evidence is incomplete: '+', '.join(missing)+'. Employment and density for all three occupations are required.'
            if message not in messages:
                messages.append(message)
        else:
            messages.append({
                'source_geography_unresolved': 'The source county code is unresolved; no geography or labor-area substitute is assigned.',
                'geometry_unmatched': 'County map geometry is unavailable; mapped geography is required.',
                'area_unmatched': 'No matching labor area is available; a mapped labor area is required.',
            }.get(code, 'Geographic evidence is unavailable; mapped geography and labor area are required.'))
    return messages


def empty_result_guidance(screening, state):
    """Verify hypothetical single-filter changes without applying them to UI state."""
    from src.config import QUARTERS
    from src.contracts import Action
    from src.controls import records, resolve

    rows = records(screening)
    if resolve(rows, state).eligible_ids:
        return ''
    scope = ', '.join(sorted(state.states)) or 'none selected'
    messages = [f'No eligible counties. States: {scope}.']
    suggestions = []
    tested = []

    def eligible(**patch):
        return resolve(rows, state, Action(kind='set_filters', **patch)).eligible_ids

    def county_count(ids):
        count = len(ids)
        return f'{count} county' if count == 1 else f'{count} counties'

    if state.min_homes > 1:
        tested.append('Minimum reporting homes = 1')
        possible = eligible(min_homes=1)
        if possible:
            # The largest supported threshold gives the smallest useful decrease.
            homes = max(min(r['reporting_homes_'+q] for q in QUARTERS)
                        for r in rows if r['county_fips'] in possible)
            count = county_count(eligible(min_homes=homes))
            suggestions.append(f'Lowering Minimum reporting homes from {state.min_homes} to {homes} '
                               f'would return {count} with the other filters held fixed. '
                               'The home minimum applies to both quarters.')
            if homes < 5:
                suggestions.append('Below five homes, a county rate may reflect very few facilities; investigate the evidence.')

    if state.demand_min > 0:
        tested.append('Minimum current-quarter contract HPRD (CY2026Q1) = 0')
        possible = eligible(demand_min=0.)
        if possible:
            highest = max(r['hprd_CY2026Q1'] for r in rows if r['county_fips'] in possible)
            # Match the input's two decimal places without rounding above eligibility.
            demand = Decimal(str(highest)).quantize(Decimal('0.01'), rounding=ROUND_FLOOR)
            count = county_count(eligible(demand_min=float(demand)))
            suggestions.append(f'Lowering Minimum current-quarter contract HPRD (CY2026Q1) '
                               f'from {state.demand_min:g} to {demand:.2f} would return {count} '
                               'with the other filters held fixed.')

    all_states = frozenset(r['state'] for r in rows)
    if state.states != all_states:
        tested.append('States = all loaded states')
        matches = eligible(states=all_states)
        if matches:
            count = county_count(matches)
            suggestions.append(f'Changing States to all loaded states would return {count} '
                               'with the other filters held fixed.')

    if suggestions:
        messages.extend(suggestions)
    else:
        messages.append('None of the tested single-filter changes returns results'
                        + (': '+ '; '.join(tested) if tested else ' (no broader filter settings to test)') + '.')
        messages.append(f'Review States ({scope}), Minimum reporting homes ({state.min_homes}), and '
                        f'Minimum current-quarter contract HPRD (CY2026Q1) ({state.demand_min:g}); '
                        'more than one change may be needed. Missing quarterly rates, workforce evidence, '
                        'or mapped geography can also prevent eligibility; changing filters cannot supply missing evidence.')
    messages.append('Filters are unchanged; thresholds are not relaxed automatically.')
    return '\n\n'.join(messages)
