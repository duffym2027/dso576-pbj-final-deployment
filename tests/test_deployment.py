"""Deployment isolation, corruption/freshness rejection and public provenance."""
import json
from pathlib import Path
import shutil

import pytest
from streamlit.testing.v1 import AppTest

from src.deployment import build, load_deployment, cache_key, FILES
from src.provenance import public_source, public_quality
from src.sources import SourceError

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def shipped(tmp_path):
    for name in ('app.py', 'config.yaml', 'pyproject.toml', 'uv.lock', 'requirements.txt'):
        shutil.copyfile(ROOT/name, tmp_path/name)
    shutil.copytree(ROOT/'src', tmp_path/'src', ignore=shutil.ignore_patterns('__pycache__'))
    build(ROOT/'config.yaml', tmp_path/'deployment')
    return tmp_path


def test_only_public_runtime_files_required(shipped, monkeypatch):
    import src.data
    import src.sources
    def forbidden(*args, **kwargs):
        raise AssertionError('Private data/preparation/network must not be used')
    monkeypatch.setattr(src.data, 'normalize_pbj', forbidden)
    monkeypatch.setattr(src.sources, 'urlopen', forbidden)
    assert not (shipped/'data').exists()
    bundle = load_deployment(shipped/'config.yaml')
    assert len(bundle.screening) == 3223
    assert bundle.metadata.reference_n == 2792
    run = shipped/'deployment'/json.loads((shipped/'deployment/current.json').read_text())['bundle_id']
    assert {file.name for file in run.iterdir()} == FILES | {'manifest.json'}
    manifest = json.loads((run/'manifest.json').read_text())
    assert manifest['upstream']['source_manifest_sha256'] == bundle.metadata.source_manifest_hash
    assert set(manifest['upstream']['stages']) == {'pbj', 'normalized', 'measures', 'screening'}
    for file in run.glob('*.json'):
        assert '/Users/' not in file.read_text() and 'Downloads' not in file.read_text()
    first = (shipped/'deployment/current.json').read_bytes()
    build(ROOT/'config.yaml', shipped/'deployment')
    assert (shipped/'deployment/current.json').read_bytes() == first


@pytest.mark.parametrize('change', ['table', 'geometry', 'quality', 'manifest', 'config', 'code', 'dependencies', 'missing', 'pointer'])
def test_rejects_corrupt_or_stale_publications(shipped, change):
    config = shipped/'config.yaml'
    pointer = shipped/'deployment/current.json'
    run = pointer.parent/json.loads(pointer.read_text())['bundle_id']
    before = cache_key(config)
    if change == 'pointer':
        pointer.write_text(json.dumps(dict(bundle_id='../outside')))
    elif change == 'missing':
        (run/'facility_quarter.parquet').unlink()
    else:
        file = {'table': run/'screening.parquet', 'geometry': run/'counties.parquet',
                'quality': run/'quality_report.json', 'manifest': run/'manifest.json',
                'config': config, 'code': shipped/'src/controls.py',
                'dependencies': shipped/'requirements.txt'}[change]
        file.write_bytes(file.read_bytes()+b' ')
    if change not in ('missing', 'pointer', 'manifest'):
        assert cache_key(config) != before
    with pytest.raises((SourceError, OSError)):
        load_deployment(config)


def test_provenance_omits_private_paths_and_preserves_evidence():
    original = dict(mode='full', sources=[dict(source_id='labor', version='May 2025',
        path=r'C:\Users\private\Downloads\labor.zip', sha256='a'*64, url='https://example.org/labor.zip',
        inventory={'private': '/home/private/file'}, acquisition_attempts=[{'error': '/Users/private/token'}])])
    public = public_source(original)
    assert public['sources'] == [dict(source_id='labor', version='May 2025', sha256='a'*64,
        url='https://example.org/labor.zip', filename='labor.zip')]
    assert public_source(public) == public
    quality = dict(source='/Users/private/Downloads/input.csv',
                   detail=r'Could not read C:\Users\private\input.csv',
                   url='https://example.org/quality', coverage='V/U', excluded=3)
    assert public_quality(quality) == dict(source='input.csv', detail='Could not read input.csv',
        url='https://example.org/quality', coverage='V/U', excluded=3)
    assert original['sources'][0]['path'].startswith('C:')


def test_clean_copy_apptest(shipped, monkeypatch):
    # AppTest executes the clean copy, including its default deployment selection.
    # It is server-side adapter execution, not browser event acceptance.
    import src.runtime
    def forbidden(*args, **kwargs):
        raise AssertionError('Private preparation fallback in deployment')
    monkeypatch.setattr(src.runtime, 'load_prepared_bundle', forbidden)
    app = AppTest.from_file(str(shipped/'app.py'), default_timeout=20).run()
    assert not app.exception and 'eligible 717' in app.info[0].value
    assert app.number_input[0].label == 'Minimum current-quarter contract HPRD (CY2026Q1)'
    assert any('lower contract HPRD' in item.value for item in app.caption)
    app.multiselect[0].set_value([]).run()
    assert not app.exception and 'eligible 0' in app.info[0].value


def test_manifest_checked_before_json_parsing(shipped):
    release = json.loads((shipped/'deployment/current.json').read_text())
    manifest = shipped/'deployment'/release['bundle_id']/'manifest.json'
    manifest.write_bytes(b'not JSON')
    with pytest.raises(SourceError, match='manifest byte checksum mismatch'):
        load_deployment(shipped/'config.yaml')
