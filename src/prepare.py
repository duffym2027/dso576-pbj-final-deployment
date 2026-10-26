"""Piece 2 entry point: acquire/inventory sources, no normalized artifacts yet."""
import argparse
from pathlib import Path
import sys

from src.config import load_config
from src.sources import SourceError, inventory_sources


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path('config.yaml'))
    parser.add_argument('--download', action='store_true', help='Acquire absent inputs from frozen official URLs; never replace existing files.')
    parser.add_argument('--local', action='append', default=[], metavar='SOURCE=PATH', help='Explicit immutable local input override; relative to config file. Repeat for multiple sources.')
    args = parser.parse_args(argv)
    try:
        overrides = {}
        for item in args.local:
            key, sep, value = item.partition('=')
            if not sep or not value or key in overrides:
                raise SourceError('Use --local SOURCE=PATH once per source key.')
            overrides[key] = Path(value)
        path, manifest = inventory_sources(load_config(args.config), args.config, overrides, args.download)
    except (OSError, ValueError) as exc:
        print(f'Preparation blocked: {exc}', file=sys.stderr)
        return 2
    print(f'Source manifest: {path}')
    for record in manifest['sources']:
        print(f"{record['source_id']}: {record['status']} {record.get('error', record.get('sha256', ''))}")
    for error in manifest['piece2_acceptance']['errors']:
        print(f'Geographic compatibility blocked: {error}', file=sys.stderr)
    print('Piece 2 only; no daily/normalized tables or metrics created.')
    return 0 if manifest['complete'] else 2


if __name__ == '__main__':
    sys.exit(main())
