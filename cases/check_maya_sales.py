"""Team reconstruction for the uploaded Maya draft; no original checker was uploaded.

Ranks all positive-valid-day Los Angeles providers by current contract hours and
by H/R using the committed prepared release. These are historical screens.
"""
import argparse
import math
from prepared_case_evidence import load, save, report, PERIODS
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--save', action='store_true')
args = parser.parse_args()
rows, county, screening, record = load('06037')
report(record)
current = [r for r in rows if r['quarter'] == PERIODS[-1] and r['valid_days'] > 0]
by_hours = sorted(current, key=lambda r:(-r['contract_hours'],r['provider_id']))
by_rate = sorted(current, key=lambda r:(-r['contract_hours']/r['resident_days'],r['provider_id']))
assert by_hours[0]['provider_id'] == '056195' and by_rate[0]['provider_id'] == '555839'
ranks = {r['provider_id']:i for i,r in enumerate(by_hours,1)}
rate_ranks = {r['provider_id']:i for i,r in enumerate(by_rate,1)}
print('CY2026Q1 provider | hours | resident-days | derived HPRD | hours rank | HPRD rank')
results = []
for provider in ('056195','056188','056488','555839'):
    row, = [r for r in current if r['provider_id'] == provider]
    D = row['contract_hours']/row['resident_days']
    assert row['valid_days'] == row['observed_days'] == 90
    print(f"{provider} | {row['contract_hours']:.2f} | {row['resident_days']:.0f} | {D:.6f} | {ranks[provider]} | {rate_ranks[provider]}")
    results.append(dict(provider_id=provider, contract_hours=row['contract_hours'], resident_days=row['resident_days'],
                        derived_hprd=D, hours_rank=ranks[provider], hprd_rank=rate_ranks[provider]))
for provider in ('056195','555839'):
    for q in PERIODS:
        row, = [r for r in rows if r['provider_id'] == provider and r['quarter'] == q]
        print(f"{provider} {q}: H={row['contract_hours']:.2f}; R={row['resident_days']:.0f}; V/U={row['valid_days']}/{row['observed_days']}; flags={row['quality_flags']}; moved={row['moved_within_quarter'] or row['moved_across_quarters']}")
change = (record['totals'][1]['contract_hours']/record['totals'][0]['contract_hours']-1)*100
print(f'County contract-hour change: {change:.1f}%; not a fixed-facility causal trend.')
assert 'provider_name' not in current[0] and 'city' not in current[0]
print('Facility schema contains provider IDs but no names/cities; current commercial contact details are unverified.')
record['current_comparison'] = results
record['contract_hours_change_percent'] = change
if args.save:save('maya-los-angeles-team', rows, county, record)
