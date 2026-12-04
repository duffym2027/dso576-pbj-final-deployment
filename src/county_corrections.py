"""Deven's R3 reviewed street-address county corrections, before aggregation."""
import csv
from pathlib import Path
import re
from src.sources import sha256, SourceError

PATH=Path(__file__).resolve().parents[1]/'data/address_county_corrections.csv'
COLUMNS=('provider_id','county_fips','provider_address','city','state','zip_code','county_name','verified_date')


def corrections(path=PATH):
    with Path(path).open(encoding='utf-8',newline='') as handle:
        reader=csv.DictReader(handle)
        if tuple(reader.fieldnames or ())!=COLUMNS:
            raise SourceError('Unexpected address-county correction schema')
        rows=list(reader)
    seen=set()
    for row in rows:
        if (not all(row.values()) or not re.fullmatch('[0-9A-Z]{6}',row['provider_id'])
                or not re.fullmatch('[0-9]{5}',row['county_fips']) or row['provider_id'] in seen):
            raise SourceError('Missing, invalid or duplicate address-county correction')
        seen.add(row['provider_id'])
    return rows


def metadata():
    rows=corrections()
    return dict(file='data/address_county_corrections.csv',sha256=sha256(PATH),providers=len(rows),
        verified_dates=sorted({r['verified_date'] for r in rows}),
        method='Teammate-reviewed CMS Provider Information street addresses geocoded with Census Public_AR_Current / Current_Current',
        corrections=rows)
