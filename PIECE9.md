# Piece 9 — county detail and evidence

2 targeted checks passed (Pieces 9 + 8). Real detail for 01001, 01003, 01005
reconciles both quarters' H/R/N to saved facility evidence within 1e-9. Both fixed
periods and all three SOCs/field statuses are present. Missing values display
unavailable; add/remove actions preserve selected FIPS.

Detail presents H/R/D/N, U/V/exclusions, observed/zero-valid homes, absolute change,
fixed reference/score components, full labor area ID/name, employment/density/wage
and source statuses, shared-area warning, quality flags and expandable facility
rows by quarter. Persistent limitations text is provided for the app adapter.
No alternate measures, thresholds or data substitutions. Diff reviewed for scope
and compatibility. Final rendered-panel check belongs to Piece 11. No blocker.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m pytest tests/test_piece9.py tests/test_piece8.py -q
```
