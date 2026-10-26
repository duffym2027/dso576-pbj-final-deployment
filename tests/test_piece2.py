import csv
import io
import json
from pathlib import Path
from zipfile import ZipFile

from openpyxl import Workbook
import pytest

from src.config import load_config
from src.prepare import main
from src.sources import (LABOR_COLUMNS, PBJ_COLUMNS, SOCS, SourceError, URLS,
                         acquire, inspect_bls, inspect_pbj, inspect_tiger,
                         inventory_sources, sha256)

ROOT = Path(__file__).resolve().parents[1]


def pbj(path, quarter='2025Q1', encoding='utf-8'):
    row = dict.fromkeys(PBJ_COLUMNS.values(), '0')
    row.update(PROVNUM='015009', STATE='AL', COUNTY_FIPS='001',
               CY_Qtr=quarter, WorkDate='20250101', MDScensus='10')
    with path.open('w', encoding=encoding, newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(row))
        writer.writeheader()
        writer.writerow(row)
    return path


def test_pbj_inventory_preserves_text_and_original(tmp_path):
    path = pbj(tmp_path/'nurse.csv')
    before = path.read_bytes()
    result = inspect_pbj(path, 'CY2025Q1', 'utf-8')
    assert result['rows'] == 1
    assert result['first_provider'] == '015009'
    assert result['county_components'] == [['AL', '001']]
    assert result['column_mapping']['rn_ctr'] == 'Hrs_RN_ctr'
    assert path.read_bytes() == before


def test_wrong_pbj_period_actionable(tmp_path):
    with pytest.raises(SourceError, match='wrong period.*CY2025Q1'):
        inspect_pbj(pbj(tmp_path/'wrong.csv', '2024Q1'), 'CY2025Q1', 'utf-8')


def test_missing_file_actionable(tmp_path):
    with pytest.raises(SourceError, match='Missing input.*exact-period local path'):
        inspect_pbj(tmp_path/'absent.csv', 'CY2025Q1', 'utf-8')


def test_strict_decoding_never_drops_bad_bytes(tmp_path):
    path = pbj(tmp_path/'bad.csv')
    path.write_bytes(path.read_bytes() + b'\x81\n')
    with pytest.raises(SourceError, match='decoding/CSV error using utf-8'):
        inspect_pbj(path, 'CY2025Q1', 'utf-8')


def test_wrong_schema_and_malformed_csv(tmp_path):
    path = tmp_path/'bad.csv'
    path.write_text('PROVNUM,STATE\n015009,AL\n')
    with pytest.raises(SourceError, match='PBJ columns'):
        inspect_pbj(path, 'CY2025Q1', 'utf-8')
    pbj(path)
    path.write_text(path.read_text().replace('20250101', '20250101,extra'))
    with pytest.raises(SourceError, match='malformed CSV'):
        inspect_pbj(path, 'CY2025Q1', 'utf-8')


def test_acquisition_never_overwrites_and_failure_leaves_no_raw(tmp_path, monkeypatch):
    path = tmp_path/'raw.zip'
    path.write_bytes(b'original')
    def fail(*args, **kwargs):
        raise OSError('HTTP 403 fixture')
    monkeypatch.setattr('src.sources.urlopen', fail)
    assert acquire(path, URLS['labor']) is None
    assert path.read_bytes() == b'original'
    missing = tmp_path/'missing.zip'
    with pytest.raises(SourceError, match='exact vintage.*--local'):
        acquire(missing, URLS['labor'])
    assert not missing.exists()


def test_interrupted_download_and_success_atomic(tmp_path, monkeypatch):
    class Response(io.BytesIO):
        def geturl(self):
            return URLS['labor']
    monkeypatch.setattr('src.sources.urlopen', lambda *a, **k: Response(b'zip fixture'))
    path = tmp_path/'raw.zip'
    assert acquire(path, URLS['labor'])
    assert path.read_bytes() == b'zip fixture'
    assert len(list(tmp_path.iterdir())) == 1
    class Broken(Response):
        def read(self, *args):
            raise OSError('connection lost fixture')
    monkeypatch.setattr('src.sources.urlopen', lambda *a, **k: Broken())
    with pytest.raises(SourceError, match='connection lost'):
        acquire(tmp_path/'broken.zip', URLS['labor'])
    assert not (tmp_path/'broken.zip').exists()
    assert len(list(tmp_path.iterdir())) == 1


def test_wrong_bls_vintage_and_tiger_rejected(tmp_path):
    path = tmp_path/'wrong.zip'
    with ZipFile(path, 'w') as archive:
        archive.writestr('MSA_M2024_dl.xlsx', 'not data')
    with pytest.raises(SourceError, match='May 2025'):
        inspect_bls(path, 'labor')
    with pytest.raises(SourceError, match='2025 TIGER'):
        inspect_tiger(path, 'counties')
    book = tmp_path/'wrong.xlsx'
    wb = Workbook()
    wb.active.append(['May 2024 Metropolitan area definitions'])
    wb.save(book)
    with pytest.raises(SourceError, match='cannot verify May 2025'):
        inspect_bls(book, 'county_area')


def definition_book(path, rows=None):
    wb = Workbook()
    ws = wb.active
    ws.title = 'area_definitions_m2025'
    ws.append(['FIPS Code', 'State', 'State Abbreviation', 'May 2025 Area Code',
               'May 2025 Area Title', 'County Code', 'County Name'])
    for row in rows or [['01', 'Alabama', 'AL', '12345', 'Synthetic area', '001', 'Synthetic county']]:
        ws.append(row)
    wb.save(path)
    return path


def test_definitions_discovered_mapping_and_unknown_schema_gate(tmp_path):
    path = definition_book(tmp_path/'definition.xlsx')
    before = path.read_bytes()
    details = inspect_bls(path, 'county_area')
    assert details['column_mapping']['county_component'] == 'County Code'
    assert details['column_mapping']['state_fips'] == 'FIPS Code'
    assert details['header_row'] == 1
    assert details['county_mappings']['01001']['area_id'] == '12345'
    assert path.read_bytes() == before
    wb = Workbook()
    wb.active.append(['May 2025 wrong headers'])
    wb.save(path)
    with pytest.raises(SourceError, match='unrecognized.*headers'):
        inspect_bls(path, 'county_area')


def labor_archive(path, *, vintage='2025', duplicate=False, omit_soc=None, omit_bos=False):
    # Synthetic fixtures mirror the actual MSA + BOS + bundled documentation shape.
    fields = {v.lower() for v in LABOR_COLUMNS.values()} | {'area_type', 'own_code', 'i_group', 'o_group'}
    headers = list(LABOR_COLUMNS.values()) + ['NAICS', 'I_GROUP', 'OWN_CODE', 'AREA_TYPE', 'PRIM_STATE', 'O_GROUP', 'OCC_TITLE']
    with ZipFile(path, 'w') as archive:
        for kind, code, area_type in [('MSA', '12345', '4'), ('BOS', '0100001', '6')]:
            if kind == 'BOS' and omit_bos:
                continue
            wb = Workbook()
            wb.active.title = f'{kind}_M2025_dl'
            ws = wb.active
            ws.append(headers)
            for soc in sorted(SOCS):
                if soc == omit_soc:
                    continue
                values = dict(AREA=code, AREA_TITLE='Synthetic area', OCC_CODE=soc,
                              TOT_EMP='**', JOBS_1000='*', H_MEDIAN='#',
                              NAICS='000000', I_GROUP='cross-industry', OWN_CODE='1235',
                              AREA_TYPE=area_type, PRIM_STATE='AL', O_GROUP='detailed', OCC_TITLE='Synthetic occupation')
                ws.append([values[h] for h in headers])
                if duplicate:
                    ws.append([values[h] for h in headers])
            doc = wb.create_sheet('Field Descriptions')
            doc.append([f'May {vintage} OEWS Estimates'])
            for field in sorted(fields):
                doc.append([field, 'Synthetic documentation'])
            doc.append(['** = employment unavailable'])
            data = io.BytesIO()
            wb.save(data)
            archive.writestr(f'oesm25ma/{kind}_M2025_dl.xlsx', data.getvalue())
        wb = Workbook()
        ws = wb.active
        ws.title = 'File descriptions'
        ws.append([f'May {vintage} OEWS Estimates'])
        ws.append(['MSA_M2025_dl.xlsx', 'Metropolitan Statistical Area, cross-industry, cross-ownership estimates'])
        ws.append(['BOS_M2025_dl.xlsx', 'Nonmetropolitan area, cross-industry, cross-ownership estimates'])
        data = io.BytesIO()
        wb.save(data)
        archive.writestr('oesm25ma/file_descriptions.xlsx', data.getvalue())
    return path


def test_labor_schema_selectors_and_required_socs(tmp_path):
    archive = labor_archive(tmp_path/'oesm25ma.zip')
    before = archive.read_bytes()
    details = inspect_bls(archive, 'labor')
    assert details['target_rows'] == 6
    assert details['socs'] == sorted(SOCS)
    assert details['column_mapping'] == LABOR_COLUMNS
    assert details['areas'] == ['0100001', '12345']
    assert details['members'][0]['estimate_markers']['TOT_EMP'] == {'**': 3}
    assert archive.read_bytes() == before
    labor_archive(archive, omit_soc='31-1131')
    with pytest.raises(SourceError, match='missing SOCs'):
        inspect_bls(archive, 'labor')


@pytest.mark.parametrize('options, message', [
    ({'vintage': '2024'}, 'do not declare May 2025'),
    ({'duplicate': True}, 'duplicate labor source key'),
    ({'omit_bos': True}, 'require exact May 2025 member BOS'),
])
def test_labor_real_archive_structure_failures(tmp_path, options, message):
    path = labor_archive(tmp_path/'oesm25ma.zip', **options)
    with pytest.raises(SourceError, match=message):
        inspect_bls(path, 'labor')


def test_definition_conflicts_duplicates_and_leading_zeros(tmp_path):
    row = ['01', 'Alabama', 'AL', '12345', 'Synthetic area', '001', 'Synthetic county']
    path = definition_book(tmp_path/'definitions.xlsx', [row, row])
    assert inspect_bls(path, 'county_area')['exact_duplicate_mappings'] == 1
    other = row.copy()
    other[3] = '54321'
    definition_book(path, [row, other])
    with pytest.raises(SourceError, match='ambiguous county-to-area mapping for 01001'):
        inspect_bls(path, 'county_area')
    other[0] = 1
    definition_book(path, [other])
    with pytest.raises(SourceError, match='malformed text geographic code'):
        inspect_bls(path, 'county_area')


def test_geographic_inventory_keeps_cross_state_area_and_unmatched_code():
    from src.sources import compatibility
    records = [
        dict(source_id='states', status='available', inventory={'identities': {'AL':'01', 'GA':'13'}}),
        dict(source_id='counties', status='available', inventory={'identities': {'01001':'01', '13001':'13'}}),
        dict(source_id='county_area', status='available', inventory={
            'county_mappings': {'01001':{'area_id':'12345'}, '13001':{'area_id':'12345'}},
            'area_states': {'12345':['AL','GA']}, 'state_postal': {'AL':'01','GA':'13'}}),
        dict(source_id='labor', status='available', inventory={'areas':['12345'], 'area_socs':{'12345':sorted(SOCS)}}),
        dict(source_id='pbj_CY2025Q1', version='CY2025Q1', status='available', inventory={
            'county_components': [['AL','001'], ['AL','999']],
            'county_inventory': [{'state':'AL', 'county_component':'999', 'rows':90,'providers':1}]})]
    # Provide the remaining scope identities without inventing additional county rows.
    from src.config import STATES
    for state in STATES - {'AL','GA'}:
        records[0]['inventory']['identities'][state] = '99'
    result = compatibility(records)
    assert result['cross_state_areas'] == {'12345':['AL','GA']}
    assert result['quarters']['CY2025Q1']['unmatched_definitions'] == ['01999']
    assert result['quarters']['CY2025Q1']['affected_county_inventory'][0]['rows'] == 90
    assert result['status'] == 'checked_with_unavailable_codes'


def test_manifest_covers_all_sources_on_partial_failure(tmp_path):
    config_path = tmp_path/'config.yaml'
    config_path.write_bytes((ROOT/'config.yaml').read_bytes())
    cfg = load_config(config_path)
    overrides = {key: tmp_path/f'{key}.absent' for key in URLS}
    overrides['pbj_CY2025Q1'] = pbj(tmp_path/'nurse.csv', encoding='cp1252')
    target, manifest = inventory_sources(cfg, config_path, overrides)
    assert not manifest['complete']
    assert set(r['source_id'] for r in manifest['sources']) == set(URLS)
    assert manifest['sources'][0]['status'] == 'available'
    assert all(r['status'] == 'blocked' for r in manifest['sources'][1:])
    assert manifest['sources'][0]['retrieved_at_utc'] is None
    assert manifest['sources'][0]['sha256'] == sha256(overrides['pbj_CY2025Q1'])
    assert json.loads(target.read_text()) == manifest
    assert not (tmp_path/'data/processed').exists()
    assert main(['--config', str(config_path), *sum((['--local', f'{k}={v}'] for k,v in overrides.items()), [])]) == 2


def test_bad_override_and_period_config_rejected(tmp_path):
    assert main(['--config', str(ROOT/'config.yaml'), '--local', 'labor']) == 2
    assert main(['--config', str(ROOT/'config.yaml'), '--local', 'typo=missing']) == 2
    path = tmp_path/'config.yaml'
    path.write_text((ROOT/'config.yaml').read_text().replace('labor_year: 2025', 'labor_year: 2024'))
    assert main(['--config', str(path)]) == 2
