"""Prepare through Piece 3: source inventory and bounded PBJ quality only."""
import argparse
import json
import duckdb
from pathlib import Path
import sys

from src.config import load_config
from src.data import normalize_pbj
from src.normalize import prepare_geography
from src.metrics import prepare_measures
from src.scoring import prepare_scores
from src.sources import SourceError, inventory_sources


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path('config.yaml'))
    parser.add_argument('--download', action='store_true', help='Acquire absent inputs from frozen official URLs; never replace existing files.')
    parser.add_argument('--local', action='append', default=[], metavar='SOURCE=PATH', help='Explicit immutable local input override; relative to config file. Repeat for multiple sources.')
    parser.add_argument('--inventory-only', action='store_true', help='Run Piece 2 inventory only, refreshing the source manifest.')
    parser.add_argument('--through', type=int, choices=[3,4,5,6], default=6)
    args = parser.parse_args(argv)
    try:
        overrides = {}
        for item in args.local:
            key, sep, value = item.partition('=')
            if not sep or not value or key in overrides:
                raise SourceError('Use --local SOURCE=PATH once per source key.')
            overrides[key] = Path(value)
        config = load_config(args.config)
        path = args.config.resolve().parent / 'data/source_manifest.json'
        if args.inventory_only or args.download or overrides or not path.exists():
            path, manifest = inventory_sources(config, args.config, overrides, args.download)
        else:
            manifest = json.loads(path.read_text())
    except (OSError, ValueError) as exc:
        print(f'Preparation blocked: {exc}', file=sys.stderr)
        return 2
    print(f'Source manifest: {path}')
    for record in manifest['sources']:
        print(f"{record['source_id']}: {record['status']} {record.get('error', record.get('sha256', ''))}")
    for error in manifest['piece2_acceptance']['errors']:
        print(f'Geographic compatibility blocked: {error}', file=sys.stderr)
    if not manifest['complete']:
        return 2
    if args.inventory_only:
        print('Piece 2 inventory only.')
        return 0
    try:
        run, reused = normalize_pbj(config, args.config, path)
    except (OSError, ValueError, RuntimeError, duckdb.Error) as exc:
        print(f'PBJ preparation blocked: {exc}', file=sys.stderr)
        return 2
    print(f"Piece 3 PBJ artifacts: {run} ({'verified reuse' if reused else 'built'})")
    if args.through >= 4:
        pbj = run
        run = prepare_geography(config, args.config, pbj, path)
        print(f'Piece 4 artifacts: {run}')
        if args.through >= 5:
            normalized = run
            run = prepare_measures(config, args.config, pbj, normalized)
            print(f'Piece 5 artifacts: {run}')
            if args.through >= 6:
                run = prepare_scores(config, args.config, pbj, normalized, run, path)
                print(f'Piece 6 artifacts: {run}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
