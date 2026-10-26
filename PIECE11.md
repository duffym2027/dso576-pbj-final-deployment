# Piece 11 — Streamlit integration

Full suite: 111 passed. Three adapter/runtime checks cover real full-data launch,
stale processing-code rejection, actionable missing-artifact instructions,
filter/reset, evidence/add/export, retained shortlist after exclusion, and isolated
sessions. Preparation/network entry points are forbidden during the UI test.
Only app.py accesses session state. Cache keys include artifact/config/source/code
hashes; launch checks dependency manifests, schemas, periods, versions and hashes.
The adapter handles read-only chart events with consumed fingerprints and new widget
generations so stale map/table/scatter events cannot override business selection.

Real Chrome product checks performed: full-data banner (716 eligible, 2,792 fixed
reference); ranked Olmsted selection opens H/R/D/N and labor evidence; add enables
export; clearing states shows zero eligible/empty views, clears selection and
retains a flagged shortlist; reset restores 716 while preserving shortlist and
clearing selection. Fresh browser session starts with shortlist 0 independently.
Piece 8 separately verified real polygon/scatter/table events and no-basemap render.

PENDING MANUAL (not passed): same-county map/scatter/table highlight linkage in the
assembled product; keyboard-only ranked selection; completed CSV and JSON browser
file saves. CSV button was activated but filesystem completion was not verified.
The browser download-event listener timed out; Chrome downloads-page inspection
was rejected by browser security. No workaround/retry of that rejected action.
Browser resource-request tracing was unavailable; no-basemap serialization and
forbidden Python ingestion/network tests passed, not a browser network trace.

Diff reviewed: app/runtime/tests/docs only; no formulas, source periods or data
handling changed. Product runs on localhost, not deployed or exposed publicly.
No execution blocker; pending browser checks are explicitly carried to handoff.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m pytest -q
uv run streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```
