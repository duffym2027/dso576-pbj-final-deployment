# Piece 5 — facility and county measures

Passed 2 targeted tests (fixture boundary cases + real full-data reconciliation).
29,038 facility/county/quarter rows; 6,446 county/quarter rows retain the union
universe. U=2,613,420; V=2,612,447. Missing quarters/no valid days produce null
H/R/D, N=0; U=0 yields null coverage. Wholly excluded providers survive in U.
Sums precede division. The 14/40 fixture yields .35, N=2; prior .25 gives .10
absolute change and .25 persistence (full floating precision retained).
Coverage fixtures 8/10=.8, 0/2=0, 0/0=null pass. Mover day allocation is asserted;
Piece 3 duplicate-collapse tests continue to protect U.

Independent direct SQL totals of each hour column and census over saved daily
records for 01001, 01003, 01005 in both quarters match H/R/D/N within 1e-9.
Actual values/differences are stored in measures/acceptance.json. No raw reparse
or BLS allocation. Existing stages reused; no scores or UI built. No blocker.
Diff reviewed for scope and compatibility with canonical schemas/earlier coverage.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m src.prepare --config config.yaml --through 5
uv run python -m pytest tests/test_piece5.py -q
```
