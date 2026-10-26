# Piece 4 — labor and geography

Completed on full real sources; 26 targeted checks passed (Piece 4 + Piece 2).
Produced 1,575 labor rows, 3,223 county/mapping rows, 3,222 simplified polygons.
All original in-scope FIPS, components and holes retained; EPSG:4326, 0.01-degree
preserve-topology simplification. Nine CT regions, 30 AK identities including
02063/02066, 78 PR municipios and 43 cross-state areas checked against actual inputs.
Eight employment/density `**` values and nine wage `*` values remain null with
field-specific source markers. Missing SOC rows stay absent/unavailable.
Unresolved 15010 is retained without geometry or area allocation: 90 days/provider
per quarter. No PBJ rows are dropped or multiplied by the unique mapping lookup.
No source file changed. No new source or period substitution.

Source/config/dependency/code-keyed normalized sets publish atomically. Each set's
quality.json records field statuses, missing SOCs, geographic exceptions and losses.
Existing PBJ artifacts were verified/reused; no expensive PBJ rebuild was needed.
Original documents and Piece 3 processing code remain unchanged. No blocker.

Reproduce (one command per line, PowerShell 5.1 or bash/zsh):

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m src.prepare --config config.yaml --through 4
uv run python -m pytest tests/test_piece4.py tests/test_piece2.py -q
```

Diff reviewed for Piece 4 scope: artifacts.py, normalize.py, prepare.py, Piece 4
tests/docs and BUILD-STATUS.md only. Measures, ranking and UI are later work.
