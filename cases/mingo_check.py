"""Team reconstruction of the absent mingo_check.py cited in Priya's original PDF.

The PDF claims provider 515069 alone, one facility-quarter row in each period,
and 90 valid days per row. This script additionally checks the quoted totals,
county reconciliation, geography sharing and the constructed five-home gate.
It does not recover or attest to the original author's claimed execution.
"""
import argparse
from prepared_case_evidence import load, save, report, PERIODS
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--save', action='store_true')
args = parser.parse_args()
rows, county, screening, record = load('54059')
expected = {'CY2025Q1':(16265.25, 6640), 'CY2026Q1':(18763.73, 6959)}
for q in PERIODS:
    row, = [r for r in rows if r['quarter'] == q]
    assert row['provider_id'] == '515069' and row['valid_days'] == 90 and row['observed_days'] == 90
    assert abs(row['contract_hours'] - expected[q][0]) < 1e-8 and row['resident_days'] == expected[q][1]
report(record)
shared = sorted(r['county_fips'] for r in screening if r['area_id'] == county['area_id'] and r['labor_year'] == county['labor_year'])
assert county['area_id'] == '5400001' and len(shared) == 12
assert all(county[f'reporting_homes_{q}'] < 5 for q in PERIODS)
assert all(county[f'reporting_homes_{q}'] >= 1 for q in PERIODS)
print('Provider 515069 is the only row in each quarter; each has 90 valid / 90 observed days.')
print('Five-home gate: FAIL both quarters; one-home gate: PASS home-count component only.')
print(f"OEWS {county['area_id']} / {county['labor_year']}: {len(shared)} county rows share the area; not separate workforces.")
record['shared_counties'] = shared
record['original_claim_supported'] = 'One provider 515069 per quarter, each with 90 valid days; quoted H/R arithmetic matches prepared release.'
if args.save:save('priya-mingo-team', rows, county, record)
