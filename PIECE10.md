# Piece 10 — shortlist and exports

Real-data acceptance test passed. Repeated add/remove is idempotent; add accepts
only eligible FIPS. Filter changes preserve membership with all current exclusion
reasons. Clear removes all; empty shortlist has no CSV/JSON payload.

Two real eligible leading-zero counties, including Napa 06055 with a missing wage,
round-trip every export field using explicit Arrow CSV types. Stable column order
matches EXPORT_SCHEMA and independently enumerated one-shot evidence/provenance
requirements. Nulls stay empty/null, IDs stay text, list fields use JSON arrays,
periods/settings/eligibility flags/UTC timestamp/manifest hash all reconcile.
CSV rows use the fixed ranking tie-breaks. Adjacent JSON matches the saved full
source/quality metadata and RunMetadata. No data recomputation or session access.
Diff reviewed for scope and compatibility. No blocker.

CSV import: choose Text for county_fips and area_id in Excel/other spreadsheets;
do not rely on double-click type guessing, which strips leading zeros. No
apostrophes or formulas are inserted into the identifier values.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m pytest tests/test_piece10.py -q
```
