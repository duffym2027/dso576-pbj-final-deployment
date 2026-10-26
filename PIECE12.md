# Piece 12 — reproducibility and handoff

Completed permitted checks on 2026-10-26; pending checks below are NOT passed.
Each earlier piece was reviewed/tested/committed before the next. Original vision,
one-shot/build/review/Piece 2 documents, config and pinned uv declarations remain
unchanged from the Piece 2 commit. No unrelated work, raw data, generated output,
cache, secret or environment is included. No push/deployment/email/submission.

## Reproduction and integrated acceptance

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.prepare --config config.yaml
uv run python -m pytest -q
uv run python -m src.benchmark --config config.yaml --runs 10
uv run streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

Fresh isolated uv environment at /tmp/nurse-market-handoff-20261026 was created
from THIS project's uv.lock, offline from the cache (51 packages), without replacing
the existing .venv. All preparation stages verified/reused successfully. Full suite:
**112 passed** there and **112 passed** in the normal team .venv. A Piece 1 assertion
hard-coded .venv and initially rejected the explicit isolated uv environment; it was
fixed to honor UV_PROJECT_ENVIRONMENT while still rejecting the parent course .venv.
This was a test portability defect, not a relaxed data or dependency requirement.
Final review also fixed Piece 5's hard-coded reconciliation county selection:
three actually observed counties are selected, preferring the original full-data
check counties when available, with an explicit insufficient-data status otherwise.
This prevents absent sample counties causing a TypeError. Added boundary regression;
rebuilt only measures/scores and reran affected/full checks in both environments.
The actual full-data checks still use 01001/01003/01005 in both quarters and all six
H/R/D/N comparisons have maximum absolute difference **0.0**. No measure or rule
changed. A complete sample-mode preparation was not run during handoff; UTF-8
and reconciliation-selection fixtures passed, not an end-to-end sample acceptance.

Fresh-environment Streamlit launched on localhost:8504 and health returned `ok`.
The deliverable server remains on **http://127.0.0.1:8501**, health `ok`.
requirements.txt was regenerated with uv export --locked --no-dev --no-emit-project;
only the generation-command header changed; dependency pins/hashes did not drift.

All six original input SHA-256 values match the manifest (602,983,329 bytes total).
All four stage manifests/artifact hashes verify. Existing independent raw acceptance
matches the PBJ run key and 29,038 provider/county/quarter allocations; expensive
raw audit/PBJ normalization was not repeated because PBJ inputs/rules did not change.
Piece 5's six real county-quarter SQL reconciliations and all fixture/export/runtime
checks remain covered by the full suite. No synthetic substitute for real checks.

## Actual measurements

Hardware: Apple M4, arm64, 16 GiB RAM; macOS 26.6.2; Python 3.12.14. Full national
inputs: 2,613,420 raw PBJ rows, 2,612,447 valid days, 3,223 county identities,
2,792 reference counties; exact quarters/May 2025 labor unchanged.

| Measurement | Actual result / method |
|---|---|
| First checked bundle load | 0.189 s, perf_counter in fresh benchmark process |
| First full AppTest render | 0.645 s, includes uncached app load/serialization |
| Warm pure filter + detail, 10 samples | median 0.045 s; max / p95 0.047 s |
| Warm full AppTest filter/detail reruns, 10 samples | median 0.384 s; max / p95 0.406 s |
| Benchmark process peak RSS | 377,798,656 bytes, resource.ru_maxrss |
| Verified-repeat preparation through Piece 6 | 0.70 s; peak RSS 162,578,432 bytes, /usr/bin/time -l |
| Earlier cold Piece 3 PBJ build | 8.57 s; peak RSS 1,174,634,496 bytes, PIECE3.md |

The measured warm server-side path meets <2 s. These timings exclude browser paint,
network transfer and human interaction. First-load includes filesystem caching from
prior work; it is not a cold disk benchmark. Performance JSON is ignored under
processed/full/performance.json. Benchmark command also works on Windows for timings;
Unix resource peak RSS is unavailable there and explicitly null.

**Not measured / not passed:** cold end-to-end Pieces 3–6 peak memory against the
<4 GB goal, and browser end-to-end latency against <2 s. Per the user's instruction,
valid expensive stages were reused rather than rebuilt solely for another benchmark.
Verified-repeat RSS must not be reported as cold national preparation memory.

## Browser acceptance and manual handoff

Permitted Chrome checks completed earlier: actual map/scatter/table FIPS events,
county-only no-basemap rendering; product table->detail, add, empty state/filter,
retained flagged shortlist, reset, and fresh-session isolation. AppTest covers the
three workflows, no preparation/network entry calls, and missing/stale-artifact UX.

PENDING MANUAL, not passed:
1. In the assembled product choose the same county via map/scatter/table, check
   matching detail and orange outline, and try keyboard-only table selection.
2. Save CSV and adjacent JSON; inspect the completed files (IDs as text, row count,
   missing values and current eligibility flags). Content-level typed round-trip
   passed, but browser file-save completion was not verified.
3. Browser resource-request tracing and end-to-end paint latency; a cold complete
   preparation memory benchmark if separately authorized/needed.

Browser download-event waiting timed out; inspection of chrome://downloads was
rejected by browser security. The user directed no retries/workarounds. No further
browser actions were attempted after that direction. Pending checks stay pending.

Known data limits: unresolved 15010 (90 retained days/provider per quarter), absent
SOC rows and suppressed estimates, shared-area supply, observed-day coverage and
realized-demand limitations. No allocation or value is invented to resolve them.
README maps the three workflows and documents acquisition, overrides, modes,
rebuilding, troubleshooting, typed CSV import and future-only hosting architecture.
