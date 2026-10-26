# Piece 6 — fixed screening scores

Full suite through Piece 6: 97 passed. Actual screening has 3,223 counties;
reference_n=2,792, scored=2,792; score range 0.8946607659751897–97.4323953698396.
Reference requires both quarterly rates, all six employment/density estimates,
and mapped geography/area, before state/demand/home filters. Wages do not exclude.
Persistent demand is the lesser quarterly rate. Supply/area employment are sums
across three occupations within the same area, never sums across counties.
Average ties, singleton=50, 25/100 -> 50, null missing inputs and empty reference
status all pass. Shared-area estimates are asserted identical across counties.

A complete self-contained screening publication includes typed screening/evidence,
local geometry, frozen source/quality JSON, RunMetadata and artifact checksums.
Earlier artifacts reused. Diff reviewed against the existing schema, precise score
formula and missing-data rules. No UI or filter-dependent reranking. No blocker.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m src.prepare --config config.yaml --through 6
uv run python -m pytest -q
```
