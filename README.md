# Nurse Market Explorer — Piece 1

For a staffing-agency account manager screening counties for further research.
`00-vision.md` is the authoritative business vision. Only contracts, configuration
and the isolated Python project exist; no data preparation or application exists yet.

Run each command separately in PowerShell 5.1 or bash/zsh:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m pytest
```

Python 3.12 is selected in `.python-version`; uv may download it. The project owns
its `.venv`, lockfile and workspace boundary and never uses the parent environment.
Dependencies are pinned in pyproject/uv.lock; `requirements.txt` is a generated
runtime export (`uv export --no-dev --no-emit-project --format requirements-txt`).

`config.yaml` declares exact periods and full/sample paths. `src.config.load_config`
validates declarations without reading sources or downloading. Paths resolve relative
to the config file; auxiliary inputs may not exist yet. Change mode explicitly to
`sample`; both profiles remain declared. Preparation will keep distinct mode/version
artifacts. No source acquisition has occurred. Raw files remain immutable; data,
spill, caches and secrets are excluded from Git.

`src/contracts.py` defines seven Arrow table schemas, keys, a stable export schema,
configuration/state/action/run metadata types and five callable module protocols.
Geometry is JSON-encoded GeoJSON Geometry text in Parquet, with null for unmatched
geometry. Source-membership validation belongs to source adapters; contract syntax
checks do not prove a FIPS/CCN exists. `validate_table` is for fixtures and small
boundary tables, not materializing national daily data in Python.

Coverage is valid_days/observed_days, with null when no observed days; it does not
measure calendar completeness or all CMS homes. The universe retains valid PBJ and
geometry county IDs by union/left joins. Moves retain recorded-county daily allocation.
Score reference is fixed before user filters, and n=0 means null scores. These are
contracts for later pieces; no metrics or eligibility calculation is implemented.

The map component is Pydeck GeoJsonLayer in Streamlit with local GeoJSON, stable
layer IDs, pickable polygons, single-object selection, and no basemap. Piece 1 checks
installed API availability and polygon serialization only. Browser click/WebGL,
rerun behavior, map/table synchronization and full source joins remain later checks.

See `build-prompts.md` and `prebuild-review.md` for the remaining dependency order.
Do not run a preparation or app entry point until its piece is implemented.
