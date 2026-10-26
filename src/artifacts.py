"""Content-addressed, atomic preparation stages and small canonical tables."""
import hashlib
import json
from pathlib import Path
import tempfile

import pyarrow as pa
import pyarrow.parquet as pq

from src.contracts import SCHEMA_VERSION, METRIC_VERSION, TABLES, validate_table
from src.sources import atomic_json, now, sha256, SourceError


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def current(config, config_path, stage):
    root=config.resolve_path(config.storage.processed,config_path)/config.mode/stage
    return root/json.loads((root/'current.json').read_text())['run']


def verify(run):
    m=json.loads((run/'run_manifest.json').read_text())
    if not m.get('complete') or not all((run/f).is_file() and sha256(run/f)==h for f,h in m['artifacts'].items()):
        raise SourceError(f'Incomplete/corrupt artifacts at {run}; rerun preparation after preserving/removing corrupt set.')
    return m


def table(name, rows):
    t=pa.Table.from_pylist(rows,schema=TABLES[name].schema)
    validate_table(name,t)
    return t


def write_table(path, name, rows):
    t=table(name, rows)
    pq.write_table(t,path/f'{name}.parquet',compression='zstd')
    return t


def publish(config, config_path, stage, inputs, code, build):
    details=dict(inputs=inputs, config_sha256=sha256(config_path), mode=config.mode,
                 schema=SCHEMA_VERSION, metric=METRIC_VERSION, geometry_year=config.geometry_year,
                 code={f:sha256(Path(__file__).with_name(f)) for f in ['artifacts.py',*code]})
    key=digest(details)
    root=config.resolve_path(config.storage.processed,config_path)/config.mode/stage
    root.mkdir(parents=True,exist_ok=True)
    run=root/key
    if run.exists():
        verify(run)
    else:
        with tempfile.TemporaryDirectory(prefix='.building-',dir=root) as tmp:
            path=Path(tmp)
            build(path)
            hashes={str(p.relative_to(path)):sha256(p) for p in sorted(path.rglob('*')) if p.is_file()}
            atomic_json(path/'run_manifest.json',dict(complete=True,stage=stage,run_key=key,details=details,
                        artifacts=hashes,completed_at_utc=now()))
            path.rename(run)
    atomic_json(root/'current.json',dict(run=key))
    return run
