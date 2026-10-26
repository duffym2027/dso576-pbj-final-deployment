# Nurse Market Explorer — through Piece 3

For a staffing-agency account manager screening counties for further research.
`00-vision.md` is the authoritative business vision. Source inventory and bounded
PBJ normalization now work on the actual CY2025Q1/CY2026Q1 inputs. BLS/geography
normalization, facility/county measures, scores and the app remain future pieces.

Run each command separately in PowerShell 5.1 or bash/zsh:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.prepare --config config.yaml
uv run python -m src.check_pbj --config config.yaml
uv run python -m pytest -q
```

The existing complete `data/source_manifest.json` supplies immutable local paths,
including user-supplied BLS files. Preparation verifies their checksums and does not
redownload or normalize BLS. See [PIECE2.md](PIECE2.md) for acquisition/overrides and
[PIECE3.md](PIECE3.md) for actual counts, rules, acceptance results and output layout.
Use `--inventory-only` when explicitly refreshing Piece 2 inventory; pass the local
BLS overrides then. Changed input/config or missing sources require an explicit
inventory refresh; no period or encoding fallback is allowed.

Python 3.12 is selected in `.python-version`. The project owns its `.venv`, lockfile
and workspace boundary. Dependencies are pinned; `requirements.txt` is the generated
runtime export. `config.yaml` paths resolve against the config file. Full files are
cp1252; samples use UTF-8 and require explicit sample mode plus a matching inventory.
Raw files are never modified; generated data, spill, caches and secrets are ignored.

Published PBJ artifacts live below `data/processed/<mode>/pbj/`. Resolve `current.json`
to its complete run directory; do not glob all historical runs. The run manifest
contains source/config/code/schema hashes and output checksums. Failed preparation
cannot replace a complete publication. Ordinary repeats verify and reuse the same
artifacts. The run's quality report is authoritative; `data/quality_report.json` is
a convenience copy. Independent reconciliation writes `acceptance.json` beside the
pointer. These are preparation outputs, not application startup artifacts yet.

`src/contracts.py` defines the existing canonical schemas and module interfaces.
PBJ daily IDs remain text. Coverage evidence retains U before measurement exclusions
and V afterward, including wholly excluded homes; it does not measure calendar or
population completeness. Provider county changes preserve recorded-day allocation.
No metrics, eligibility or ranking is calculated in Piece 3.

The selected future map component is Pydeck GeoJsonLayer in Streamlit, with local
GeoJSON and no basemap. Browser selection and rendering remain later acceptance
checks. See `build-prompts.md` and `prebuild-review.md` for the remaining build order.
