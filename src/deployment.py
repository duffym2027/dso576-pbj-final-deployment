"""Build and read a small, public, immutable runtime publication; never prepare raw data."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile

import pyarrow.parquet as pq

from src.artifacts import current, digest, verify
from src.config import load_config
from src.contracts import RunMetadata, validate_table
from src.provenance import public_source, public_quality
from src.sources import SourceError, atomic_json, sha256

FORMAT = 'nurse-market-deployment-v1'
TABLE_FILES = ('screening.parquet', 'counties.parquet', 'facility_quarter.parquet')
FILES = frozenset((*TABLE_FILES, 'metadata.json', 'source_manifest.json', 'quality_report.json'))


def code_hashes(root):
    # Includes UI/export rules and the production dependency declarations as well as
    # every preparation module. A changed build must be explicitly republished.
    paths = [root/'app.py', root/'pyproject.toml', root/'uv.lock', root/'requirements.txt']
    paths.extend(sorted((root/'src').glob('*.py')))
    return {path.relative_to(root).as_posix(): sha256(path) for path in paths}


def pointer(config_path):
    return Path(config_path).resolve().parent/'deployment/current.json'


def publication(config_path):
    p = pointer(config_path)
    release = json.loads(p.read_text())
    identity = release['bundle_id']
    expected = release.get('manifest_sha256', '')
    if not isinstance(expected, str) or not re.fullmatch('[0-9a-f]{64}', expected):
        raise SourceError('Missing/invalid release manifest checksum')
    if not re.fullmatch('[0-9a-f]{64}', identity):
        raise SourceError('Invalid deployment bundle identifier')
    run = p.parent/identity
    raw_manifest = (run/'manifest.json').read_bytes()
    if hashlib.sha256(raw_manifest).hexdigest() != expected:
        raise SourceError('Deployment manifest byte checksum mismatch')
    manifest = json.loads(raw_manifest)
    if manifest.get('format') != FORMAT or digest(manifest) != identity:
        raise SourceError('Deployment manifest checksum/version mismatch')
    if set(manifest['artifacts']) != FILES:
        raise SourceError('Deployment artifact inventory mismatch')
    return run, manifest


def cache_key(config_path):
    run, manifest = publication(config_path)
    root = Path(config_path).resolve().parent
    # Rehash files on rerun so corruption after a warm cache cannot go unnoticed.
    return (run.name, sha256(config_path), code_hashes(root),
            {name: sha256(run/name) for name in manifest['artifacts']})


def load_deployment(config_path):
    from src.runtime import Bundle
    config_path = Path(config_path).resolve()
    config = load_config(config_path)
    run, manifest = publication(config_path)
    if manifest['config_sha256'] != sha256(config_path):
        raise SourceError('Stale deployment configuration; rebuild deployment bundle.')
    if manifest['code'] != code_hashes(config_path.parent):
        raise SourceError('Stale deployment code/dependencies; rebuild deployment bundle.')
    if any(sha256(run/name) != expected for name, expected in manifest['artifacts'].items()):
        raise SourceError('Deployment artifact checksum mismatch; restore the checked bundle.')
    metadata = RunMetadata.model_validate_json((run/'metadata.json').read_text())
    if (metadata.config_hash != manifest['config_sha256'] or metadata.mode != config.mode
            or metadata.source_manifest_hash != manifest['upstream']['source_manifest_sha256']
            or metadata.artifact_hash != manifest['artifacts']['screening.parquet']
            or metadata.geometry_hash != manifest['artifacts']['counties.parquet']):
        raise SourceError('Deployment metadata does not match its checked publication')
    source = json.loads((run/'source_manifest.json').read_text())
    if source['mode'] != metadata.mode:
        raise SourceError('Deployment source mode mismatch')
    tables = {name: pq.read_table(run/f'{name}.parquet')
              for name in ('screening', 'counties', 'facility_quarter')}
    for name, table in tables.items():
        validate_table(name, table)
    if set(tables['screening']['county_fips'].to_pylist()) != set(tables['counties']['county_fips'].to_pylist()):
        raise SourceError('Deployment screening and geometry universes disagree')
    return Bundle(tables['screening'], tables['counties'], tables['facility_quarter'],
                  metadata, source, json.loads((run/'quality_report.json').read_text()))


def build(config_path, output=None):
    """Publish only from a fully verified private preparation; leave it unchanged."""
    from src.runtime import load_prepared_bundle
    config_path = Path(config_path).resolve()
    root = config_path.parent
    config = load_config(config_path)
    bundle = load_prepared_bundle(config_path)
    runs = {stage: current(config, config_path, stage)
            for stage in ('pbj', 'normalized', 'measures', 'screening')}
    for run in runs.values():
        verify(run)
    output = Path(output) if output is not None else root/'deployment'
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.building-', dir=output) as temporary:
        stage = Path(temporary)
        for name in (*TABLE_FILES, 'metadata.json'):
            shutil.copyfile(runs['screening']/name, stage/name)
        atomic_json(stage/'source_manifest.json', public_source(bundle.source))
        atomic_json(stage/'quality_report.json', public_quality(bundle.quality))
        manifest = dict(format=FORMAT, config_sha256=sha256(config_path), code=code_hashes(root),
            upstream=dict(source_manifest_sha256=bundle.metadata.source_manifest_hash,
                stages={name: dict(run_id=run.name, manifest_sha256=sha256(run/'run_manifest.json'))
                        for name, run in runs.items()}),
            artifacts={name: sha256(stage/name) for name in sorted(FILES)})
        identity = digest(manifest)
        atomic_json(stage/'manifest.json', manifest)
        destination = output/identity
        if destination.exists():
            for file in stage.iterdir():
                if (destination/file.name).read_bytes() != file.read_bytes():
                    raise SourceError('Existing deployment publication is corrupt; preserve it before rebuilding.')
        else:
            # Copy out of TemporaryDirectory; cleanup only removes the private stage.
            shutil.copytree(stage, destination)
        atomic_json(output/'current.json', dict(bundle_id=identity, manifest_sha256=sha256(destination/'manifest.json')))
    return destination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path('config.yaml'))
    parser.add_argument('--verify', action='store_true', help='Verify shipped bundle without private preparation files')
    args = parser.parse_args()
    if args.verify:
        bundle = load_deployment(args.config)
        print(f'Verified {len(bundle.screening):,} counties; reference {bundle.metadata.reference_n:,}')
    else:
        run = build(args.config)
        print(f'Published {run.name}: {sum(file.stat().st_size for file in run.iterdir()):,} bytes')


if __name__ == '__main__':
    main()
