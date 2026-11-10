# Nurse Market Explorer

Nurse Market Explorer helps staffing-agency account managers decide which counties deserve recruiting research and client calls. Research time is limited: a market with substantial past contract use may still be hard to recruit for, while a large workforce does not establish that facilities want agency staff. The app brings those signals together so a manager can choose what to investigate and explain the choice. It supports a research shortlist; it does not approve a recruiting campaign or branch investment.

- **Live app:** [Open Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/)
- **Demo video:** [Watch the Napa decision walkthrough](https://youtu.be/LdgPhP9mxi8). It shows recorded live-app interactions, edited with cuts and reading pauses. Signed-out playback is **pending verification**. See [replacement demo review and export checks](evidence/demo/replacement-review.md).
- **Validation:** [validation PDF](validation.pdf), with editable [validation.md](validation.md). All five cases and labeled team additions are included. Remaining acceptance and playback gaps make the repository ZIP a **submission candidate**; see [submission checklist](SUBMISSION.md).
- **Deployment branch:** `mvp/integration-20261103`, entry point `app.py`, confirmed in the live host's management panel. Documentation commits do not alter the app code or prepared runtime.

The live release uses full prepared national PBJ data for **CY2025Q1 and CY2026Q1**, joined to **May 2025 BLS OEWS** occupational estimates and compatible county geography. It is not a sample. Preparation retains the selected measures and valid observations rather than shipping raw CSVs; excluded observations, unavailable estimates and coverage limits are described below and in validation. No quarter or labor vintage was substituted.

## Portable deployment (MVP phase 1)

A checked runtime publication lives in `deployment/`; see [DEPLOYMENT.md](DEPLOYMENT.md)
for its exact file inventory, integrity rules and clean-copy verification. It uses
full prepared national data, not a sample. It does not require sibling data repos,
Downloads, raw CSVs or preparation on the host.

For a shipped copy, run each command separately:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked --no-dev
uv run --no-sync python -m src.deployment --config config.yaml --verify
uv run --no-sync streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

The app is deployed at the live link above. Supplied live-browser observations support ordinary access, table/scatter mouse selection, empty/extreme filters, Reset and shortlist add/remove. The supplied Napa demo package includes completed CSV/JSON downloads whose contents and active-publication agreement were checked. Fresh incognito access, map/full linkage, keyboard selection and UI timing remain unresolved. The demo URL is supplied; signed-out playback remains unresolved. The replacement records app interactions; its cuts and reading pauses are disclosed.
The current-quarter contract HPRD filter applies to CY2026Q1. The score instead uses
persistent demand, the lower HPRD of CY2025Q1 and CY2026Q1. Shortlist explanations
show failed thresholds in full beneath the table; CSV reason codes remain stable.

## Private preparation checkout


Run each command separately in PowerShell 5.1 or bash/zsh. Use this team's uv
project, never the parent course environment. Python 3.12 is selected locally.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.prepare --config config.yaml
uv run python -m pytest -q
uv run streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

Open **http://127.0.0.1:8501**. If that port is in use, choose another unused port;
do not stop somebody else's service. Preparation finishes before app startup.
When `deployment/current.json` exists the app verifies and reads that publication.
Otherwise it reads the private prepared artifacts. A broken deployment publication
stops visibly; it never falls back silently. The app reads only checked prepared
tables/geometry/metadata, with no raw ingestion
or source downloads during interaction. Only app.py owns per-session state.

## Three workflows

| Workflow | Controls and evidence | Actual acceptance |
|---|---|---|
| Filter / investigate | State multiselect, .01-step demand, integer minimum homes, reset | Boundaries, empty state, both-quarter N, missing supply/wage, fixed scores tested; Chrome empty/reset checked |
| Select / inspect | Pick a map polygon, scatter point or ranked row; compare quarterly H/R/D/N, U/V and labor area evidence | Real event/FIPS checks and county reconciliation passed; assembled-product table/detail checked in Chrome; same-county chart highlight/keyboard checks pending |
| Shortlist / export | Add/remove/clear; retain excluded selections with reasons; CSV and adjacent JSON downloads | All-field typed round-trip/session tests; supplied Napa live-download pair verified for contents/provenance; no new browser execution |

Default filters admit **716 counties** from **3,223** in the union universe. The
fixed reference contains **2,792** counties. Both quarters' rates/home counts and
complete supply/geography determine eligibility; missing wages do not exclude.
Persistent demand is the lesser quarterly HPRD. Supply density combines three
occupations' jobs per 1,000. Score uses the specified percentile/geometric mean,
computed before filters. It is relative screening priority, not predicted ROI.

## Exact sources and paths

`config.yaml` paths resolve relative to that file. Full PBJ inputs are the sibling
`dataset_cms-pbj-staffing/data` nurse CSVs for CY2025Q1/CY2026Q1, explicitly cp1252.
The existing complete `data/source_manifest.json` records validated sources and
checksums, including `~/Downloads/oesm25ma.zip` and
`~/Downloads/area_definitions_m2025.xlsx`. No replacement period is allowed.
See [PIECE2.md](PIECE2.md) for the exact URLs and acquisition history.

To initialize or explicitly refresh inventory on another machine, obtain the
exact local files and run (change paths to your actual downloads):

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m src.prepare --config config.yaml --inventory-only --download --local "labor=$HOME/Downloads/oesm25ma.zip" --local "county_area=$HOME/Downloads/area_definitions_m2025.xlsx"
uv run python -m src.prepare --config config.yaml
```

`--download` acquires absent configured inputs from frozen URLs, without overwriting
raw files. Local overrides are immutable inputs. Other keys: pbj_CY2025Q1,
pbj_CY2026Q1, counties, states. BLS HTTP restrictions may require manual download
and explicit paths; errors are visible, never a vintage fallback.

Full/sample mode is explicit in config.yaml. To use the supplied 280-home UTF-8
sample, explicitly set `mode: sample`, refresh inventory using the same exact
auxiliary overrides, then prepare. The app labels SAMPLE; it is not national
coverage. To return to full, restore full mode and refresh inventory again.
Source manifests are mode/config-specific; sample/full artifact directories remain
separate. Do not silently reuse a full manifest for samples or vice versa.

## Artifacts, checks and rebuilding

`data/processed/<mode>/{pbj,normalized,measures,screening}/current.json` selects an
immutable complete run. Never glob all historical runs. Atomic publication and
source/config/code/schema/metric/geometry keys prevent mixed/stale sets. Ordinary
preparation verifies hashes and reuses valid results. `--through 3`, 4, 5 or 6 stops
at the requested preparation boundary; UI pieces do not add raw processing stages.
The screening publication contains typed tables, facility evidence, local geometry,
source/quality snapshots and versioned run metadata.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m src.check_pbj --config config.yaml
uv run python -m src.benchmark --config config.yaml --runs 10
uv export --locked --no-dev --no-emit-project --format requirements-txt --output-file requirements.txt
```

The independent raw CSV/SQLite audit is relatively expensive; reuse its saved
checksum-matched acceptance report unless PBJ inputs/rules change. Direct SQL
checks for three real counties, fixture boundaries and all exports are in the
suite. Benchmark results are saved under ignored processed data. See
[PIECE12.md](PIECE12.md) for hardware, timings and unperformed resource checks.

Missing/incompatible artifacts: run preparation from this repo. Changed source
bytes or config/mode: refresh inventory with correct explicit local paths first.
Corrupt content-addressed output: preserve it for inspection, move the affected run
aside explicitly, then prepare again. Do not edit generated Parquet in place or
repair unknown county codes by name. Raw files and original project documents are
preserved. Raw datasets, private preparation artifacts, caches, environments and secrets stay
out of Git. The small sanitized runtime publication under `deployment/` is the
explicit deployment exception.

The no-basemap Pydeck adapter is verified against pinned Streamlit 1.66.1 and
Pydeck 0.9.3; it handles that frontend's implicit Carto fallback. Browser-recheck
this adapter when upgrading either dependency. Geometry stays local.

## Interpretation, exports and remaining manual checks

Contract hours are a floor on realized need, not unfilled orders/addressable demand.
PBJ is delayed and OEWS annual. V/U measures surviving observed days, not calendar
or population completeness; absent homes, CMS exclusions and zero/gap ambiguity
remain. Shared labor areas repeat estimates across counties; never sum them into
regional workforce. These sources do not establish available recruits, costs,
commuting catchments or profitability. County 15010 remains unresolved/unallocated;
missing/suppressed labor values stay unavailable.

CSV: import county_fips and area_id as **Text** to preserve zeros. Empty cells mean
unavailable, list fields contain JSON arrays, timestamps are UTC, and period suffixes
identify each quarter. Download adjacent JSON for source/quality/config provenance. Public source records
retain filenames, source IDs, periods, URLs and checksums, while omitting local
paths, detailed inventories and acquisition diagnostics. `source_manifest_hash`
identifies the original private audit manifest; the deployment manifest separately
checksums the sanitized public manifest.
Shortlists belong to the current session; there is no account or shared database.

Pending manual browser checks: fresh incognito app access; same-county map/scatter/table linkage; keyboard-only table selection; and startup/warm UI timings. The supplied Napa CSV/JSON files now substantiate the demo scenario handoff, using the production record plus inspected files, rather than new local browser execution. A resource-level network trace remains unavailable. Rejected browser actions are not retried. Full browser-paint latency and cold end-to-end preparation memory remain unmeasured. Server-side timings are not those measurements. Roster completeness awaits explicit user confirmation.

Future only: scheduled preparation and containerized Streamlit readers. Phase 1
ships a versioned runtime bundle used by the live deployment.
The live app is deployed. Historical build reports retain their original dates and acceptance scope. Keep the public app available through December 16. All five cases and the supplied video URL are included. The committed repository is packaged as a submission candidate with unresolved checks and playback limitations disclosed in [SUBMISSION.md](SUBMISSION.md).
