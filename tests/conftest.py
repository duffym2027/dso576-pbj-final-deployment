"""Restore the committed, checksum-verified test snapshot in a clean ZIP checkout."""
import hashlib
from pathlib import Path
from zipfile import ZipFile

import pytest

ROOT=Path(__file__).resolve().parents[1]


@pytest.fixture(scope='session',autouse=True)
def prepared_test_snapshot():
    pointers=[ROOT/f'data/processed/full/{stage}/current.json' for stage in ('pbj','normalized','measures','screening')]
    if all(p.exists() for p in pointers):
        return
    if any(p.exists() for p in pointers):
        pytest.fail('Partial private preparation exists; complete it before testing. Existing data was preserved.')
    target=ROOT/'tests/fixtures/prepared-release.zip'
    if not target.exists():
        pytest.fail('Missing committed prepared-release.zip test snapshot; rebuild it from a verified preparation.')
    expected=target.with_suffix('.sha256').read_text(encoding='ascii').strip()
    assert hashlib.sha256(target.read_bytes()).hexdigest()==expected,'Test snapshot checksum mismatch'
    with ZipFile(target) as archive:
        for name in archive.namelist():
            dest=(ROOT/name).resolve()
            assert dest.is_relative_to((ROOT/'data').resolve()),'Unsafe test snapshot member'
        archive.extractall(ROOT)
