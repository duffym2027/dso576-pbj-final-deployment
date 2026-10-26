# Piece 7 — pure controls

8 targeted checks passed. Default real-data eligibility: 716 counties.
All loaded states, demand .00 and minimum homes 5; no initial selection/shortlist.
Both-quarter home/rate boundaries inclusive; complete six supply fields and mapped
geography required; wages do not exclude. Invalid/nonfinite demand and noninteger/
below-one homes fail validation. All applicable exclusion reasons are retained.
Empty state selection excludes all; reset restores defaults and preserves shortlist.
Excluded selection clears, stale selection is ignored, and scores stay unchanged.
Pure immutable state arguments/results; no Streamlit session access. Diff reviewed
for eligibility/missing-data compatibility. No blocker.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m pytest tests/test_piece7.py -q
```
