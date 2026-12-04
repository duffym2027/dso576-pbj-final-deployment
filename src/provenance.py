"""Public provenance omits private preparation paths and acquisition diagnostics."""
from pathlib import PureWindowsPath
import re


def filename(path):
    return PureWindowsPath(str(path)).name


def public_source(manifest):
    # Explicit allowlist: inventories, local paths and acquisition errors stay private.
    fields = ('source_id', 'version', 'url', 'documentation_url', 'sha256', 'bytes',
              'encoding', 'status', 'retrieved_at_utc', 'inspected_at_utc', 'retrieval_note')
    sources = []
    for source in manifest['sources']:
        record = {key: source[key] for key in fields if key in source}
        record['filename'] = source.get('filename') or filename(source.get('path', ''))
        sources.append(record)
    result=dict(provenance_version=1, mode=manifest['mode'],
                created_at_utc=manifest.get('created_at_utc'), sources=sources)
    for key in ('address_county_corrections','facility_identity','integration_reference'):
        if key in manifest:
            result[key]=public_quality(manifest[key])
    return result


def public_quality(value):
    """Retain quality evidence, removing absolute paths even in diagnostic strings."""
    if isinstance(value, dict):
        return {key: public_quality(item) for key, item in value.items()}
    if isinstance(value, list):
        return [public_quality(item) for item in value]
    if isinstance(value, str):
        # A slash in https:// or a ratio such as V/U is not a filesystem path.
        pattern = r'''(?<![\w:/])(?:[A-Za-z]:[\\/]|/(?!/))[^\s"'<>]+'''
        return re.sub(pattern, lambda match: filename(match.group()), value)
    return value
