"""Team reconstruction, November 2026; prepared-publication checks, not raw PBJ validation.

No production aggregation or scoring functions are imported. Run the two case
entry points from the repository root. --save writes labelled derived evidence.
"""
import csv
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
PERIODS = ('CY2025Q1', 'CY2026Q1')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(county):
    pointer = ROOT / 'deployment/current.json'
    release = json.loads(pointer.read_text())
    folder = pointer.parent / release['bundle_id']
    manifest_path = folder / 'manifest.json'
    assert sha(manifest_path) == release['manifest_sha256'], 'manifest byte checksum'
    manifest = json.loads(manifest_path.read_text())
    assert hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest() == release['bundle_id']
    for name, expected in manifest['artifacts'].items():
        assert sha(folder / name) == expected, name
    assert sha(ROOT / 'config.yaml') == manifest['config_sha256']
    for name, expected in manifest['code'].items():
        assert sha(ROOT / name) == expected, name
    facilities = pq.read_table(folder / 'facility_quarter.parquet').to_pylist()
    screening = pq.read_table(folder / 'screening.parquet').to_pylist()
    rows = [r for r in facilities if r['county_fips'] == county]
    county_row, = [r for r in screening if r['county_fips'] == county]
    assert rows
    keys = [(r['provider_id'], r['county_fips'], r['quarter']) for r in rows]
    assert len(keys) == len(set(keys)), 'duplicate provider/county/quarter'
    totals = []
    for q in PERIODS:
        group = [r for r in rows if r['quarter'] == q]
        valid = [r for r in group if r['valid_days'] > 0]
        H = math.fsum(r['contract_hours'] for r in valid)
        R = math.fsum(r['resident_days'] for r in valid)
        V = sum(r['valid_days'] for r in group)
        U = sum(r['observed_days'] for r in group)
        X = sum(r['excluded_days'] for r in group)
        N = len({r['provider_id'] for r in valid})
        D = H / R
        for field, value in [('contract_hours', H), ('resident_days', R), ('hprd', D),
                             ('reporting_homes', N), ('valid_days', V), ('observed_days', U), ('excluded_days', X)]:
            assert math.isclose(value, county_row[f'{field}_{q}'], rel_tol=1e-12, abs_tol=1e-9), (q, field)
        assert V + X == U
        totals.append(dict(quarter=q, facility_quarter_rows=len(group), homes=N,
                           contract_hours=H, resident_days=R, hprd=D, valid_days=V, observed_days=U, excluded_days=X))
    record = dict(evidence_kind='TEAM RECONSTRUCTION from shipped prepared publication; not a live download',
                  generated_at_utc=datetime.now(timezone.utc).isoformat(), county_fips=county,
                  bundle_id=release['bundle_id'], manifest_sha256=release['manifest_sha256'],
                  input_hashes={name:manifest['artifacts'][name] for name in ('facility_quarter.parquet','screening.parquet')},
                  periods=list(PERIODS), totals=totals,
                  scope='Independent sums/ratios over prepared provider-quarter rows versus prepared county screening rows; shared upstream transformations remain untested.',
                  limitations=['No raw CMS reconstruction', 'No new live observation or download', 'No reporting-population completeness, vacancies, current orders or commercial feasibility established'])
    return rows, county_row, screening, record

def save(stem, rows, county_row, record):
    destination = ROOT / 'cases/evidence'
    destination.mkdir(exist_ok=True)
    columns = list(rows[0])
    path = destination / (stem + '-facilities.csv')
    with path.open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, lineterminator=chr(10));writer.writeheader()
        for row in rows:
            writer.writerow({key:json.dumps(value) if isinstance(value, list) else value for key,value in row.items()})
    record['csv_sha256'] = sha(path)
    record['csv_file'] = path.relative_to(ROOT).as_posix()
    record['county_prepared_row'] = county_row
    record['reconstruction_code_sha256'] = sha(Path(__file__))
    (destination / (stem + '-source-record.json')).write_text(json.dumps(record, indent=2) + '\n')

def report(record):
    print('TEAM RECONSTRUCTION; checked prepared publication', record['bundle_id'])
    for row in record['totals']:
        print(f"{row['quarter']}: rows={row['facility_quarter_rows']}; homes={row['homes']}; H={row['contract_hours']:.2f}; R={row['resident_days']:.0f}; HPRD={row['hprd']:.12f}")
        print(f"  valid/observed={row['valid_days']}/{row['observed_days']}; excluded={row['excluded_days']}")
    print('PASS: unique keys; hours, resident-days, HPRD, homes and coverage counters match the prepared county row.')
    print('Scope: prepared-data consistency, not raw-source correctness, live acceptance or current buyer demand.')
