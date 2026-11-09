"""Reconcile a Napa facility CSV; optionally check original OEWS precision."""
import argparse
import csv
import hashlib
import io
import math
from pathlib import Path
from zipfile import ZipFile

parser = argparse.ArgumentParser()
parser.add_argument('csv_file', type=Path)
parser.add_argument('--oews-zip', type=Path)
args = parser.parse_args()
rows = list(csv.DictReader(args.csv_file.open(encoding='utf-8-sig', newline='')))
assert rows and all(r['county_fips'] == '06055' for r in rows)
keys = [(r['provider_id'], r['quarter']) for r in rows]
assert len(keys) == len(set(keys)), 'Duplicate provider-quarter'
print('CSV SHA256:', hashlib.sha256(args.csv_file.read_bytes()).hexdigest())
for quarter in ('CY2025Q1', 'CY2026Q1'):
    group = [r for r in rows if r['quarter'] == quarter]
    total = lambda field: math.fsum(float(r[field]) for r in group)
    hours = total('contract_hours')
    days = total('resident_days')
    homes = len({r['provider_id'] for r in group if int(r['valid_days']) > 0})
    dominant = next(r for r in group if r['provider_id'] == '555095')
    share = float(dominant['contract_hours']) / hours * 100
    print(quarter)
    print(f'  homes={homes}; hours={hours:.2f}; resident_days={days:.0f}; HPRD={hours/days:.12f}')
    print(f'  valid/observed={total("valid_days"):.0f}/{total("observed_days"):.0f}; excluded={total("excluded_days"):.0f}')
    print(f'  provider 555095 hours={float(dominant["contract_hours"]):.2f}; share={share:.1f}%')
    flags = sorted({r['quality_flags'] for r in group if r['quality_flags'].strip()})
    moved = [r['provider_id'] for r in group if any(r[f].lower() == 'true' for f in ('moved_within_quarter', 'moved_across_quarters'))]
    print(f'  facility flags={flags}; moved providers={moved}')
if args.oews_zip:
    from openpyxl import load_workbook
    with ZipFile(args.oews_zip) as archive:
        name = next(n for n in archive.namelist() if n.endswith('/MSA_M2025_dl.xlsx'))
        workbook = load_workbook(io.BytesIO(archive.read(name)), read_only=True, data_only=True)
    found = {}
    for sheet in workbook:
        records = sheet.iter_rows(values_only=True)
        headers = next(records)
        if 'AREA' not in headers or 'OCC_CODE' not in headers:
            continue
        for values in records:
            row = dict(zip(headers, values))
            if str(row['AREA']) == '34900' and row['OCC_CODE'] in ('29-1141', '29-2061', '31-1131'):
                found[row['OCC_CODE']] = row
        if len(found) == 3:
            break
    assert len(found) == 3
    densities = [float(found[soc]['JOBS_1000']) for soc in sorted(found)]
    print('Original BLS workbook rows:')
    for soc in sorted(found):
        r = found[soc]
        print(f'  {soc}: jobs/1000={r["JOBS_1000"]}; employment={r["TOT_EMP"]}; RN/other median={r["H_MEDIAN"]}')
    raw = math.fsum(densities)
    rounded = math.fsum(float(f'{x:.2f}') for x in densities)
    print(f'Sum before display rounding={raw:.3f}; displayed total={raw:.2f}')
    print(f'Sum of individually displayed values={rounded:.2f}')
    workbook.close()
print('Scope: prepared-export consistency, not an independent raw PBJ audit or proof of current demand.')
