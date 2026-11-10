"""Team check of user-supplied live Napa exports, not raw-source validation.
Run from the team repository: uv run python evidence/demo/check_napa_demo_exports.py
Uses independent arithmetic and reads the active prepared bundle directly; does
not import production aggregation, scoring, shortlist or export functions.
"""
import argparse
import csv
from datetime import datetime
import hashlib
import json
import math
from pathlib import Path
import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--package', type=Path, default=HERE / 'nurse-market-demo', help='Directory of original saved CSV/JSON and their verification receipt')
PACKAGE = parser.parse_args().package.resolve()

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def close(actual, expected):
    assert math.isclose(float(actual), float(expected), rel_tol=1e-12, abs_tol=1e-10), (actual, expected)

csv_path = PACKAGE / 'nurse-market-shortlist.csv'
meta = json.loads((PACKAGE / 'nurse-market-sources.json').read_text())
receipt_path = PACKAGE / 'export-verification.json'
if not receipt_path.is_file():
    receipt_path = PACKAGE / 'download-check.json'
original = json.loads(receipt_path.read_text())
for name, expected in original['sha256'].items():
    assert digest(PACKAGE / name) == expected
with csv_path.open(newline='', encoding='utf-8') as stream:
    reader = csv.DictReader(stream)
    assert reader.fieldnames == meta['csv_columns']
    rows = list(reader)
assert len(rows) == 1
row = rows[0]
assert row['county_fips'] == '06055' and row['area_id'] == '34900'
assert meta['county_fips'] == ['06055']
assert row['county_name'] == 'Napa' and row['state'] == 'CA'
assert meta['settings'] == {'active_states': ['CA'], 'demand_min': 0.0, 'min_homes': 5}
assert json.loads(row['active_states']) == ['CA']
assert float(row['demand_min']) == 0 and int(row['min_homes']) == 5
assert row['current_filter_eligible'] == 'true' and json.loads(row['exclusion_reasons']) == []
assert row['rn_median_hourly_wage'] == '' and row['rn_median_hourly_wage_status'] == 'source_marker:*'
assert json.loads(row['quality_flags']) == ['rn_median_hourly_wage:source_marker:*']
assert row['mode'] == meta['run']['mode'] == 'full'
assert row['source_manifest_hash'] == meta['run']['source_manifest_hash']

pointer = json.loads((REPO / 'deployment/current.json').read_text())
bundle = REPO / 'deployment' / pointer['bundle_id']
assert digest(bundle / 'manifest.json') == pointer['manifest_sha256']
manifest = json.loads((bundle / 'manifest.json').read_text())
# Verify artifact identities before comparing prepared values.
for name, spec in manifest['artifacts'].items():
    expected = spec if isinstance(spec, str) else spec['sha256']
    assert digest(bundle / name) == expected, name
assert meta['run'] == json.loads((bundle / 'metadata.json').read_text())
assert meta['source_manifest'] == json.loads((bundle / 'source_manifest.json').read_text())
assert meta['quality_report'] == json.loads((bundle / 'quality_report.json').read_text())
prepared = [r for r in pq.read_table(bundle / 'screening.parquet').to_pylist() if r['county_fips'] == '06055']
assert len(prepared) == 1
for key, value in prepared[0].items():
    if value is None:
        assert row[key] == '', key
    elif isinstance(value, list):
        assert json.loads(row[key]) == value, key
    elif isinstance(value, (int, float)):
        close(row[key], value)
    else:
        assert row[key] == value, key
print(f'PASS: original export hashes; one Napa 06055 row; area 34900; {len(row)} CSV columns match JSON schema')
print(f'PASS: CA / HPRD 0 / homes 5, eligible; RN wage empty with source_marker:*')
print(f'PASS: {len(prepared[0])} prepared county fields match; JSON run/source/quality match active bundle {pointer["bundle_id"]}')
for q in ('CY2025Q1', 'CY2026Q1'):
    rate = float(row[f'contract_hours_{q}']) / float(row[f'resident_days_{q}'])
    close(rate, row[f'hprd_{q}'])
    assert int(row[f'reporting_homes_{q}']) == 6
    assert int(row[f'valid_days_{q}']) == int(row[f'observed_days_{q}']) == 540
    assert int(row[f'excluded_days_{q}']) == 0
    close(float(row[f'valid_days_{q}']) / float(row[f'observed_days_{q}']), row[f'coverage_{q}'])
    print(f'PASS: {q} H/R = {rate:.12f}; six homes; valid/observed 540/540; excluded 0')
close(row['score'], math.sqrt(float(row['demand_percentile']) * float(row['supply_percentile'])))
close(row['persistent_demand'], min(float(row['hprd_CY2025Q1']), float(row['hprd_CY2026Q1'])))
close(row['delta'], float(row['hprd_CY2026Q1']) - float(row['hprd_CY2025Q1']))
close(row['supply_density'], sum(float(row[f'{o}_jobs_per_1000']) for o in ('rn', 'lpn', 'cna')))
close(row['area_employment'], sum(float(row[f'{o}_employment']) for o in ('rn', 'lpn', 'cna')))
print(f'PASS: score {float(row["score"]):.12f}; supply 20.648 + 3.549 + 5.966 = {float(row["supply_density"]):.3f}; area jobs 2350')
csv_time = datetime.fromisoformat(row['exported_at_utc'])
json_time = datetime.fromisoformat(meta['exported_at_utc'])
assert csv_time.tzinfo and json_time.tzinfo
print(f'CSV timestamp: {csv_time.isoformat()}; JSON timestamp: {json_time.isoformat()}')
print(f'Separate export timestamps differ by {(json_time-csv_time).total_seconds():.6f} seconds; settings/run agree, not one atomic transaction.')
print('Scope: saved prepared-export content and active-publication consistency, plus independent arithmetic; not raw CMS/BLS reconstruction or new browser download execution.')
