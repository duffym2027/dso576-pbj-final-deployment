"""Piece 2 only: immutable acquisition and source inventory, never normalization."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
from urllib.request import Request, urlopen
from zipfile import ZipFile

from openpyxl import load_workbook
import pyogrio

from src.config import STATES

URLS = {
    'labor': 'https://www.bls.gov/oes/special-requests/oesm25ma.zip',
    'county_area': 'https://www.bls.gov/oes/area_definitions_m2025.xlsx',
    'counties': 'https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/tl_2025_us_county.zip',
    'states': 'https://www2.census.gov/geo/tiger/TIGER2025/STATE/tl_2025_us_state.zip',
    'pbj_CY2025Q1': 'https://data.cms.gov/sites/default/files/2025-07/e8e9efa9-9498-4286-a31c-ed4e5548a30c/PBJ_dailynursestaffing_CY2025Q1.csv',
    'pbj_CY2026Q1': 'https://data.cms.gov/sites/default/files/2026-06/5c2f045b-7246-457a-9fac-c7fb92f7c352/PBJ_dailynursestaffing_CY2026Q1.csv',
}
DOCS = {
    'labor': 'https://www.bls.gov/oes/tables.htm',
    'county_area': 'https://www.bls.gov/oes/2025/may/oessrcma.htm',
    'counties': 'https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/',
    'states': 'https://www2.census.gov/geo/tiger/TIGER2025/STATE/',
    'pbj': 'https://data.cms.gov/sites/default/files/2023-06/Payroll%20Based%20Journal%20Daily%20Nursing%20Staffing%20Data%20Dictionary.pdf',
}
PBJ_COLUMNS = dict(provider_id='PROVNUM', state='STATE', county_component='COUNTY_FIPS',
                   quarter='CY_Qtr', work_date='WorkDate', census='MDScensus',
                   rn_ctr='Hrs_RN_ctr', lpn_ctr='Hrs_LPN_ctr', cna_ctr='Hrs_CNA_ctr')
LABOR_COLUMNS = dict(area_id='AREA', area_name='AREA_TITLE', soc='OCC_CODE',
                     employment='TOT_EMP', jobs_per_1000='JOBS_1000',
                     median_hourly_wage='H_MEDIAN')
SOCS = {'29-1141', '29-2061', '31-1131'}


class SourceError(ValueError):
    """An input gate failed; no replacement source is selected."""


def now():
    return datetime.now(timezone.utc).isoformat()


def sha256(path: Path):
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def require_file(path):
    if not path.is_file():
        raise SourceError(f'Missing input {path}. Supply its exact-period local path or rerun with --download.')


def atomic_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        json.dump(payload, f, indent=2, sort_keys=True)
        f.write('\n')
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def acquire(path, url):
    """Create once, stream to a temporary sibling, never overwrite existing raw bytes."""
    if path.exists():
        return None
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        request = Request(url, headers={'User-Agent': 'NurseMarketExplorer-DSO576/1.0 (academic data verification; contact michael.duffy.2027@marshall.usc.edu)', 'Accept': '*/*'})
        with urlopen(request, timeout=45) as response:
            if response.geturl() != url:
                raise SourceError(f'Unexpected redirect to {response.geturl()}; verify the exact source manually.')
            with tempfile.NamedTemporaryFile('wb', dir=path.parent, delete=False) as f:
                temp = Path(f.name)
                shutil.copyfileobj(response, f, length=1024 * 1024)
        # Atomic exclusive publication: interrupted downloads never become raw inputs.
        os.link(temp, path)
        return now()
    except Exception as exc:
        raise SourceError(f'Download failed for {url}: {exc}. Download this exact vintage in a browser and supply --local SOURCE=PATH; no other period is accepted.') from exc
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def inspect_pbj(path, quarter, encoding):
    require_file(path)
    rows, providers, states, counties, periods, dates = 0, set(), set(), set(), set(), set()
    county_rows, county_providers = {}, {}
    try:
        with path.open(encoding=encoding, errors='strict', newline='') as f:
            reader = csv.DictReader(f, strict=True)
            columns = reader.fieldnames or []
            missing = set(PBJ_COLUMNS.values()) - set(columns)
            if missing or len(columns) != len(set(columns)):
                raise SourceError(f'{path}: missing/duplicate PBJ columns: {sorted(missing)}; require nurse CSV, not nonnurse.')
            for row in reader:
                rows += 1
                if None in row or any(v is None for v in row.values()):
                    raise SourceError(f'{path}: malformed CSV row {rows + 1}.')
                periods.add(row['CY_Qtr'])
                # Inventory dates/IDs as text; measure cleaning belongs to Piece 3.
                dates.add(row['WorkDate'])
                providers.add(row['PROVNUM'])
                states.add(row['STATE'])
                pair = (row['STATE'], row['COUNTY_FIPS'])
                counties.add(pair)
                county_rows[pair] = county_rows.get(pair, 0) + 1
                county_providers.setdefault(pair, set()).add(row['PROVNUM'])
    except (UnicodeError, csv.Error) as exc:
        raise SourceError(f'{path}: decoding/CSV error using {encoding}: {exc}. Set explicit correct encoding; no guessing/replacement decoding.') from exc
    if not rows or periods != {quarter.removeprefix('CY')}:
        raise SourceError(f'{path}: wrong period {sorted(periods)}; required {quarter}, no substitution.')
    return dict(rows=rows, providers=len(providers), states=sorted(states),
                county_components=[list(x) for x in sorted(counties)],
                quarter_values=sorted(periods), min_work_date=min(dates), max_work_date=max(dates),
                columns=columns, first_provider=min(providers), column_mapping=PBJ_COLUMNS,
                county_inventory=[dict(state=a, county_component=b, rows=county_rows[(a,b)], providers=len(county_providers[(a,b)])) for a,b in sorted(counties)])


def inspect_tiger(path, source):
    require_file(path)
    stem = f'tl_2025_us_{"county" if source == "counties" else "state"}'
    with ZipFile(path) as archive:
        if archive.testzip():
            raise SourceError(f'{path}: corrupt ZIP.')
        names = archive.namelist()
        for suffix in ('.shp', '.shx', '.dbf', '.prj', '.cpg'):
            if stem + suffix not in names:
                raise SourceError(f'{path}: wrong-period/schema; require 2025 TIGER member {stem + suffix}.')
        encoding = archive.read(stem + '.cpg').decode('ascii').strip()
        member_hashes = {n: hashlib.sha256(archive.read(n)).hexdigest() for n in names if n.endswith(('.dbf', '.prj', '.cpg'))}
    # Attribute-only read: no geometry normalization or simplification in Piece 2.
    frame = pyogrio.read_dataframe(f'/vsizip/{path}/{stem}.shp', read_geometry=False)
    required = {'STATEFP', 'GEOID', 'NAME'} | ({'COUNTYFP'} if source == 'counties' else {'STUSPS'})
    if not required <= set(frame.columns):
        raise SourceError(f'{path}: missing TIGER columns {required - set(frame.columns)}.')
    width = 5 if source == 'counties' else 2
    ids = frame['GEOID'].tolist()
    if len(ids) != len(set(ids)) or any(not isinstance(x, str) or not re.fullmatch(rf'\d{{{width}}}', x) for x in ids):
        raise SourceError(f'{path}: malformed/duplicate geographic IDs.')
    if source == 'counties':
        if any(r.GEOID != r.STATEFP + r.COUNTYFP for r in frame.itertuples()):
            raise SourceError(f'{path}: GEOID differs from STATEFP + COUNTYFP.')
        mapping = dict(county_fips='GEOID', county_component='COUNTYFP', state_fips='STATEFP', county_name='NAME')
        identities = {r.GEOID: r.STATEFP for r in frame.itertuples()}
    else:
        if any(r.GEOID != r.STATEFP for r in frame.itertuples()):
            raise SourceError(f'{path}: state GEOID differs from STATEFP.')
        if not STATES <= set(frame.STUSPS) or frame.STUSPS.duplicated().any():
            raise SourceError(f'{path}: missing scope state or ambiguous postal crosswalk.')
        mapping = dict(state='STUSPS', state_fips='STATEFP', state_name='NAME')
        identities = dict(zip(frame.STUSPS, frame.STATEFP))
    return dict(rows=len(frame), columns=list(frame.columns), encoding=encoding,
                column_mapping=mapping, identities=identities, member_hashes=member_hashes)


def workbook_inventory(path):
    """Inspect bounded header rows in every sheet, preserving discovered spelling."""
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        return {sheet.title: [[v if v is None or isinstance(v, (str, int, float, bool)) else str(v) for v in row] for row in sheet.iter_rows(max_row=30, values_only=True)] for sheet in wb}
    finally:
        wb.close()


def inspect_bls(path, source):
    require_file(path)
    if source == 'county_area':
        return inspect_definitions(path)
    with ZipFile(path) as archive:
        if archive.testzip():
            raise SourceError(f'{path}: corrupt BLS ZIP.')
        members = archive.namelist()
        # BLS bundled File descriptions identifies MSA and BOS as complementary
        # cross-industry/cross-ownership workbooks, not interchangeable sources.
        expected = ('MSA_M2025_dl.xlsx', 'BOS_M2025_dl.xlsx', 'file_descriptions.xlsx')
        found = {}
        for base in expected:
            matches = [n for n in members if Path(n).name == base and not n.startswith('__MACOSX/')]
            if len(matches) != 1:
                raise SourceError(f'{path}: require exact May 2025 member {base} once; found {matches}.')
            found[base] = matches[0]
        inventories = []
        with tempfile.TemporaryDirectory() as tmp:
            for base, member in found.items():
                book = Path(tmp) / base
                with archive.open(member) as src, book.open('wb') as dest:
                    shutil.copyfileobj(src, dest)
            descriptions = workbook_inventory(Path(tmp) / 'file_descriptions.xlsx')
            if not any('May 2025 OEWS Estimates' in str(v) for rows in descriptions.values() for row in rows for v in row):
                raise SourceError('BLS bundled file descriptions do not declare May 2025 OEWS Estimates.')
            description_rows = {str(row[0]): str(row[1]) for rows in descriptions.values() for row in rows if len(row) > 1 and row[0] is not None}
            for base, area_type in (('MSA_M2025_dl.xlsx', '4'), ('BOS_M2025_dl.xlsx', '6')):
                description = description_rows.get(base, '')
                if 'cross-industry, cross-ownership' not in description:
                    raise SourceError(f'BLS file descriptions do not confirm all-industry/all-ownership scope for {base}.')
                detail = inspect_labor_book(Path(tmp) / base, found[base], area_type)
                detail['file_description'] = description
                detail['member_sha256'] = sha256(Path(tmp) / base)
                inventories.append(detail)
        area_sets = [set(x['areas']) for x in inventories]
        if area_sets[0] & area_sets[1]:
            raise SourceError('BLS MSA/BOS area codes overlap; cannot combine these source inventories.')
        return dict(members=inventories, column_mapping=LABOR_COLUMNS, encoding='OOXML Unicode',
                    vintage_evidence='May 2025 OEWS Estimates in bundled file/field descriptions; exact M2025 MSA and BOS members',
                    documentation_member=found['file_descriptions.xlsx'],
                    areas=sorted(set.union(*area_sets)),
                    area_socs={k:v for item in inventories for k,v in item['area_socs'].items()},
                    target_rows=sum(x['target_rows'] for x in inventories),
                    socs=sorted(set().union(*(set(x['socs']) for x in inventories))))


def inspect_definitions(path):
    with ZipFile(path) as archive:
        if archive.testzip():
            raise SourceError(f'{path}: corrupt BLS definitions XLSX ZIP.')
    # Exact discovered May 2025 header spelling and text types are source contracts.
    required = ['FIPS Code', 'State', 'State Abbreviation', 'May 2025 Area Code',
                'May 2025 Area Title', 'County Code', 'County Name']
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        if len(wb.worksheets) != 1:
            raise SourceError('BLS May 2025 definitions require one unambiguous worksheet.')
        sheet = wb.active
        iterator = sheet.iter_rows(values_only=True)
        headers = list(next(iterator, ()))
        if headers != required:
            if not any('May 2025' in str(x) for x in headers):
                raise SourceError(f'{path}: cannot verify May 2025 definition headers; found {headers}.')
            raise SourceError(f'{path}: unrecognized May 2025 definitions headers; required {required}, found {headers}.')
        mappings, state_postal, areas, duplicates, rows = {}, {}, {}, 0, 0
        source_rows = {}
        for row in iterator:
            if all(x is None for x in row):
                continue
            rows += 1
            item = dict(zip(headers, row))
            sf, cc, area, postal = (item[k] for k in ('FIPS Code', 'County Code', 'May 2025 Area Code', 'State Abbreviation'))
            if not (isinstance(sf, str) and re.fullmatch(r'\d{2}', sf)
                    and isinstance(cc, str) and re.fullmatch(r'\d{3}', cc)
                    and isinstance(area, str) and re.fullmatch(r'(?:\d{5}|\d{7})', area)
                    and postal in STATES):
                raise SourceError(f'{path}: malformed text geographic code at worksheet row {rows + 1}.')
            county = sf + cc
            value = dict(area_id=area, state=postal, state_fips=sf)
            if county in mappings:
                if source_rows[county] != tuple(row):
                    raise SourceError(f'{path}: ambiguous county-to-area mapping for {county}.')
                duplicates += 1
            mappings[county] = value
            source_rows[county] = tuple(row)
            if postal in state_postal and state_postal[postal] != sf:
                raise SourceError(f'{path}: ambiguous state postal/FIPS crosswalk for {postal}.')
            state_postal[postal] = sf
            areas.setdefault(area, set()).add(postal)
        if not rows:
            raise SourceError(f'{path}: empty May 2025 definitions.')
        return dict(sheet=sheet.title, header_row=1, columns=headers, rows=rows,
                    county_count=len(mappings), exact_duplicate_mappings=duplicates,
                    column_mapping=dict(state_fips='FIPS Code', state='State Abbreviation',
                                        county_component='County Code', area_id='May 2025 Area Code',
                                        area_name='May 2025 Area Title', county_name='County Name'),
                    encoding='OOXML Unicode', county_mappings=mappings,
                    state_postal=state_postal, area_states={k:sorted(v) for k,v in sorted(areas.items())},
                    vintage_evidence='May 2025 Area Code / May 2025 Area Title headers')
    finally:
        wb.close()


def inspect_labor_book(path, member, expected_area_type):
    wb = load_workbook(path, read_only=True, data_only=True)
    iterator = None
    try:
        if 'Field Descriptions' not in wb.sheetnames:
            raise SourceError(f'{member}: missing bundled BLS field documentation.')
        doc_rows = [list(row) for row in wb['Field Descriptions'].iter_rows(values_only=True)]
        if not any('May 2025 OEWS Estimates' in str(v) for row in doc_rows for v in row):
            raise SourceError(f'{member}: bundled documentation does not verify May 2025.')
        descriptions = {str(row[0]).strip().lower(): str(row[1]) for row in doc_rows if len(row) > 1 and row[0] is not None and row[1] is not None}
        if not {v.lower() for v in LABOR_COLUMNS.values()} <= set(descriptions):
            raise SourceError(f'{member}: required fields absent from BLS field documentation.')
        sheet_name = Path(member).stem
        if sheet_name not in wb.sheetnames:
            raise SourceError(f'{member}: missing estimate sheet {sheet_name}.')
        sheet = wb[sheet_name]
        iterator = sheet.iter_rows(values_only=True)
        headers = list(next(iterator, ()))
        needed = set(LABOR_COLUMNS.values()) | {'AREA_TYPE', 'PRIM_STATE', 'NAICS', 'I_GROUP', 'OWN_CODE', 'O_GROUP', 'OCC_TITLE'}
        if not needed <= set(headers) or len(headers) != len(set(headers)):
            raise SourceError(f'{member}: required BLS occupation/area/estimate columns missing or duplicate: {needed - set(headers)}.')
        socs, areas, industry, keys, count, rows = set(), set(), set(), set(), 0, 0
        area_socs, markers, occupation_titles = {}, {f:{} for f in ('TOT_EMP', 'JOBS_1000', 'H_MEDIAN')}, {}
        for values in iterator:
            if all(x is None for x in values):
                continue
            rows += 1
            item = dict(zip(headers, values))
            area = item['AREA']
            if not isinstance(area, str) or not re.fullmatch(r'\d{5}' if expected_area_type == '4' else r'\d{7}', area):
                raise SourceError(f'{member}: malformed text AREA at row {rows + 1}.')
            if str(item['AREA_TYPE']) != expected_area_type:
                raise SourceError(f'{member}: unexpected AREA_TYPE {item["AREA_TYPE"]}.')
            areas.add(area)
            if item['OCC_CODE'] in SOCS:
                selector = (str(item['NAICS']), str(item['I_GROUP']), str(item['OWN_CODE']))
                industry.add(selector)
                if selector != ('000000', 'cross-industry', '1235') or item['O_GROUP'] != 'detailed':
                    raise SourceError(f'{member}: required SOC row is not detailed all-industry/all-ownership: {selector}.')
                key = (area, item['OCC_CODE'])
                if key in keys:
                    raise SourceError(f'{member}: duplicate labor source key {key}.')
                keys.add(key)
                socs.add(item['OCC_CODE'])
                area_socs.setdefault(area, set()).add(item['OCC_CODE'])
                occupation_titles.setdefault(item['OCC_CODE'], set()).add(item['OCC_TITLE'])
                count += 1
                for field in markers:
                    value = item[field]
                    if value is None or isinstance(value, str):
                        marker = '<blank>' if value is None else value
                        markers[field][marker] = markers[field].get(marker, 0) + 1
        if socs != SOCS:
            raise SourceError(f'{member}: all-industry totals missing SOCs {SOCS - socs}; selectors observed {sorted(industry)}.')
        return dict(member=member, sheet=sheet_name, header_row=1, columns=headers, rows=rows,
                    column_mapping=LABOR_COLUMNS, socs=sorted(socs), areas=sorted(areas),
                    area_socs={k: sorted(v) for k,v in sorted(area_socs.items())},
                    target_rows=count, encoding='OOXML Unicode', estimate_markers=markers,
                    occupation_titles={k: sorted(v) for k,v in sorted(occupation_titles.items())},
                    documented_fields={k: descriptions[k] for k in sorted({v.lower() for v in LABOR_COLUMNS.values()} | {'area_type', 'own_code', 'i_group', 'o_group'})},
                    documented_markers=[str(row[0]) for row in doc_rows if isinstance(row[0], str) and row[0].startswith(('*', '#', '~'))],
                    selectors={'NAICS': '000000', 'I_GROUP': 'cross-industry', 'OWN_CODE': '1235', 'O_GROUP': 'detailed'},
                    area_type=expected_area_type)
    finally:
        if iterator is not None:
            iterator.close()
        wb.close()


def compatibility(records):
    """Code-set and source-key checks only; do not build canonical/joined tables."""
    by_id = {r['source_id']: r for r in records}
    if not all(by_id.get(x, {}).get('status') == 'available' for x in ('states', 'counties')):
        return {'status': 'blocked', 'reason': 'Census county/state identities unavailable'}
    states = by_id['states']['inventory']['identities']
    counties = set(by_id['counties']['inventory']['identities'])
    scope_fips = {states[s] for s in STATES}
    in_scope = {c for c in counties if c[:2] in scope_fips}
    result = dict(status='partial', bls_join='blocked_missing_definitions_or_estimates', quarters={},
                  ct_geometry_ids=sorted(c for c in counties if c.startswith('09')),
                  ak_geometry_ids=sorted(c for c in counties if c.startswith('02')),
                  pr_geometry_count=sum(c.startswith('72') for c in counties))
    definitions = by_id.get('county_area', {})
    labor = by_id.get('labor', {})
    mapping = {}
    if definitions.get('status') == labor.get('status') == 'available':
        details = definitions['inventory']
        mapping = details['county_mappings']
        defined_areas, labor_areas = set(details['area_states']), set(labor['inventory']['areas'])
        result.update(bls_join='code_inventory_checked',
                      definition_counties=len(mapping), in_scope_geometry_counties=len(in_scope),
                      geometry_without_definition=sorted(in_scope - mapping.keys()),
                      definitions_without_geometry=sorted(mapping.keys() - in_scope),
                      definition_areas_without_estimates=sorted(defined_areas - labor_areas),
                      estimate_areas_without_definitions=sorted(labor_areas - defined_areas),
                      state_fips_mismatches={s:sf for s,sf in details['state_postal'].items() if states.get(s) != sf},
                      missing_scope_states=sorted(STATES - details['state_postal'].keys()),
                      cross_state_areas={a:v for a,v in details['area_states'].items() if len(v) > 1},
                      ct_definition_ids=sorted(c for c in mapping if c.startswith('09')),
                      ak_definition_ids=sorted(c for c in mapping if c.startswith('02')),
                      pr_definition_count=sum(c.startswith('72') for c in mapping),
                      area_missing_soc_rows={a:sorted(SOCS - set(labor['inventory']['area_socs'].get(a, []))) for a in sorted(defined_areas) if SOCS - set(labor['inventory']['area_socs'].get(a, []))})
        result['status'] = 'checked_with_unavailable_codes' if any(result[k] for k in ('geometry_without_definition', 'definitions_without_geometry', 'definition_areas_without_estimates', 'state_fips_mismatches', 'missing_scope_states')) else 'checked'
    for record in records:
        if record['source_id'].startswith('pbj_') and record['status'] == 'available':
            unmatched, invalid, ids = [], [], set()
            for state, component in record['inventory']['county_components']:
                if state not in states or not re.fullmatch(r'\d{1,3}', component):
                    invalid.append([state, component])
                else:
                    code = states[state] + component.zfill(3)
                    ids.add(code)
                    if code not in counties:
                        unmatched.append(code)
            missing_map = sorted(ids - mapping.keys()) if mapping else None
            affected = [x for x in record['inventory'].get('county_inventory', []) if x['state'] in states and states[x['state']] + x['county_component'].zfill(3) in set(unmatched) | set(missing_map or [])]
            result['quarters'][record['version']] = dict(counties=len(ids), unmatched_geometry=sorted(unmatched), malformed_components=invalid,
                    unmatched_definitions=missing_map, affected_county_inventory=affected,
                    ct_ids=sorted(c for c in ids if c.startswith('09')), ak_ids=sorted(c for c in ids if c.startswith('02')),
                    pr_count=sum(c.startswith('72') for c in ids))
            if unmatched or invalid or missing_map:
                if result['status'] == 'checked':
                    result['status'] = 'checked_with_unavailable_codes'
    return result


def inventory_sources(config, config_path, overrides=None, download=False):
    overrides = overrides or {}
    allowed = set(URLS)
    if set(overrides) - allowed:
        raise SourceError(f'Unknown local source keys: {sorted(set(overrides) - allowed)}; allowed: {sorted(allowed)}')
    target = config_path.resolve().parent / 'data/source_manifest.json'
    old = {}
    if target.exists():
        old = {r['source_id']: r for r in json.loads(target.read_text())['sources']}
    records = []
    specs = []
    for item in getattr(config.pbj, config.mode):
        specs.append((f'pbj_{item.quarter}', item.path, item.quarter, item.encoding))
    for name in ('labor', 'county_area', 'counties', 'states'):
        item = getattr(config.auxiliary, name)
        if item.url != URLS[name]:
            raise SourceError(f'{name}: source URL must remain {URLS[name]}; use --local for exact-vintage files.')
        specs.append((name, item.path, 'May 2025' if name in {'labor', 'county_area'} else 'TIGER/Line 2025', None))
    for name, configured_path, version, encoding in specs:
        path = config.resolve_path(overrides.get(name, configured_path), config_path)
        record = dict(source_id=name, path=str(path), url=URLS[name], version=version,
                      encoding=encoding, status='blocked', column_mapping={},
                      inspected_at_utc=now(), retrieved_at_utc=None,
                      retrieval_note='Existing local file; original retrieval time unknown.' if path.exists() else 'Not retrieved; input absent.',
                      acquisition_attempts=list(old.get(name, {}).get('acquisition_attempts', [])),
                      documentation_url=DOCS.get(name, DOCS['pbj']))
        if name.startswith('pbj_') and config.mode == 'sample':
            record['derivation_note'] = 'Repository UTF-8 home sample derived from linked full CMS file; not national coverage. See sibling sample/README.md.'
        try:
            if not path.exists() and download and name not in overrides and not (name.startswith('pbj_') and config.mode == 'sample'):
                attempt = {'attempted_at_utc': now(), 'url': URLS[name]}
                record['acquisition_attempts'].append(attempt)
                try:
                    record['retrieved_at_utc'] = acquire(path, URLS[name])
                    attempt['status'] = 'downloaded'
                except SourceError as exc:
                    attempt.update(status='failed', error=str(exc))
                    raise
                record['retrieval_note'] = 'Downloaded from exact official URL by this preparer.'
            require_file(path)
            before = sha256(path)
            record.update(sha256=before, bytes=path.stat().st_size)
            previous = old.get(name, {})
            if previous.get('sha256') == before and previous.get('path') == str(path):
                for key in ('retrieved_at_utc', 'retrieval_note'):
                    record[key] = previous.get(key)
            if name.startswith('pbj_'):
                details = inspect_pbj(path, version, encoding)
            elif name in {'states', 'counties'}:
                details = inspect_tiger(path, name)
            else:
                details = inspect_bls(path, name)
            if sha256(path) != before:
                raise SourceError(f'{path}: raw input changed during inventory; retry from immutable file.')
            record.update(status='available', inventory=details, column_mapping=details['column_mapping'],
                          encoding=details.get('encoding', encoding), unchanged_during_inventory=True)
        except Exception as exc:
            record['error'] = str(exc)
        records.append(record)
    geographic_check = compatibility(records)
    geographic_errors = []
    if geographic_check.get('state_fips_mismatches'):
        geographic_errors.append('BLS/Census state FIPS crosswalks disagree.')
    if geographic_check.get('missing_scope_states'):
        geographic_errors.append('BLS definitions omit required scope states.')
    source_complete = all(r['status'] == 'available' for r in records)
    manifest = dict(manifest_version='2', stage='source_inventory_only', mode=config.mode,
                    complete=source_complete and not geographic_errors, created_at_utc=now(),
                    config_sha256=sha256(config_path), sources=records, compatibility=geographic_check,
                    piece2_acceptance=dict(passed=source_complete and not geographic_errors, errors=geographic_errors,
                                           unmatched_policy='Record unavailable codes without remapping; code validity and canonical availability statuses belong to Pieces 3/4.'),
                    pending=['Piece 3 PBJ quality/normalization', 'Piece 4 canonical labor/geography normalization, availability statuses and geometry preparation; unresolved raw codes remain unallocated'])
    atomic_json(target, manifest)
    return target, manifest
