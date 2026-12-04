"""Read prepared, hash-compatible artifacts only; never inspect raw sources at launch."""
from dataclasses import dataclass
import json
from pathlib import Path

import pyarrow.parquet as pq

from src.artifacts import current,verify,digest
from src.config import load_config
from src.contracts import RunMetadata,validate_table
from src.sources import SourceError,sha256

PROCESSING_CODE=('data.py','config.py','contracts.py','sources.py','artifacts.py','normalize.py','metrics.py','scoring.py','runtime.py','county_corrections.py','facility_identity.py')


@dataclass(frozen=True)
class Bundle:
    screening: object
    counties: object
    facilities: object
    metadata: RunMetadata
    source: dict
    quality: dict


def code_fingerprint():
    return digest({f:sha256(Path(__file__).with_name(f)) for f in PROCESSING_CODE})


def cache_key(config_path):
    from src.deployment import pointer, cache_key as deployment_key
    if pointer(config_path).exists():
        return deployment_key(config_path)
    config=load_config(config_path)
    run=current(config,config_path,'screening')
    source=config_path.resolve().parent/'data/source_manifest.json'
    return str(run),sha256(run/'run_manifest.json'),code_fingerprint(),sha256(source),sha256(config_path)


def load_bundle(config_path):
    from src.deployment import pointer, load_deployment
    if pointer(config_path).exists():
        return load_deployment(config_path)
    return load_prepared_bundle(config_path)


def load_prepared_bundle(config_path):
    config=load_config(config_path)
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
    manifests={stage:json.loads((run/'run_manifest.json').read_text()) for stage,run in runs.items()}
    verify(runs['screening'])
    for stage,m in manifests.items():
        detail=m.get('inputs',m.get('details'))
        for name,expected in detail['code'].items():
            if sha256(Path(__file__).with_name(name))!=expected:
                raise SourceError(f'Stale {stage} processing code ({name}); rerun preparation.')
    for stage,deps in [('normalized',('pbj',)),('measures',('pbj','normalized')),('screening',('pbj','normalized','measures'))]:
        for dep in deps:
            if manifests[stage]['details']['inputs'][dep]!=sha256(runs[dep]/'run_manifest.json'):
                raise SourceError('Prepared stages disagree; rerun preparation through Piece 6.')
    run=runs['screening']
    metadata=RunMetadata.model_validate_json((run/'metadata.json').read_text())
    source_hash=sha256(config_path.resolve().parent/'data/source_manifest.json')
    if metadata.config_hash!=sha256(config_path) or metadata.mode!=config.mode or metadata.source_manifest_hash!=source_hash:
        raise SourceError('Stale config/mode/source manifest; rerun source inventory if needed, then preparation.')
    if metadata.artifact_hash!=sha256(run/'screening.parquet') or metadata.geometry_hash!=sha256(run/'counties.parquet'):
        raise SourceError('Screening/geometry metadata hash mismatch; rerun preparation.')
    tables={name:pq.read_table(run/f'{name}.parquet') for name in ('screening','counties','facility_quarter')}
    for name,t in tables.items(): validate_table(name,t)
    if set(tables['screening']['county_fips'].to_pylist())!=set(tables['counties']['county_fips'].to_pylist()):
        raise SourceError('Screening and county universes disagree')
    return Bundle(tables['screening'],tables['counties'],tables['facility_quarter'],metadata,
        json.loads((run/'source_manifest.json').read_text()),json.loads((run/'quality_report.json').read_text()))
