"""Readable shortlist exclusions; machine codes remain stable in CSV exports."""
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
