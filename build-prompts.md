# Build prompts — Nurse Market Explorer

Planning only for handout 9.1. No application built; the checks below are future acceptance checks, not completed results.

## Working rules

Use `00-vision.md` for the intended user and business purpose: a staffing-agency account manager screens counties for recruiting research and client calls, with possible branch investment requiring further investigation. Use `one-shot-prompt.md` for detailed build requirements. Preserve all original documents, especially `one-shot-prompt.md`; ignore obsolete `project-vision.md`.

Build only the requested numbered piece, in this order. Read `prebuild-review.md` and its corresponding one-shot section, implement its requirements fully, run its check, report actual results and remaining gaps, then stop. Use small typed fixtures at module boundaries. Do not commit unless asked. Only `app.py` accesses Streamlit session state; modules take explicit arguments and return results. No fabricated market evidence or silent source-period substitutions.

Use the team repository's own uv project, never the parent course environment. Document commands for PowerShell 5.1 and bash/zsh, one per line, with `cd` before `uv` and no shell activation. Expected commands after setup:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync
uv run python -m src.prepare --config config.yaml
uv run python -m pytest
uv run streamlit run app.py
```

## 1. Contracts and project setup — data owner

**Build prompt:** Set up a Python 3.11+ uv project with pinned compatible dependencies, `src/contracts.py`, `config.yaml`, and test fixtures. Define the one-shot's canonical table schemas/keys and module interfaces. Configure exact PBJ quarters CY2025Q1/CY2026Q1, May 2025 labor vintage, explicit input paths and encodings, sample/full mode, DuckDB 2 GB limit and spill directory. Exclude raw data, caches and secrets from Git. Use the review-selected Pydeck GeoJsonLayer with Streamlit selection (Streamlit >=1.39, Pydeck >=0.9); resolve/pin exact compatible versions. Include a BLS XLSX reader and offline geometry preparation dependencies. Define coverage counters, mismatch statuses, union county universe and full export-schema contracts from prebuild-review.md. Do not ingest data or build UI yet.

**Check:** `uv sync` works in this repo; schema fixtures accept valid IDs/types and reject malformed keys and duplicates. Verify the environment is local to the team repo and raw inputs are excluded. Record map-component compatibility.

## 2. Source inventory and acquisition — data owner

**Build prompt:** Read the sibling dataset documentation and actual nurse CSV headers. Implement source acquisition/local-path overrides and `src.prepare` entry point. Use existing PBJ nurse files when available; acquire exact May 2025 all-industry BLS OEWS estimates, that vintage's county-area definitions, Census county geometry and a state postal/FIPS crosswalk. Use exact May 2025 BLS estimates/definitions and 2025 TIGER county/state inputs listed in prebuild-review.md. Verify compatible codes rather than assuming matching year labels guarantee compatibility. Scope is all 50 states, DC and PR present in PBJ. Record exact URLs, retrieval dates, versions, checksums, encodings and source-column mappings in `data/source_manifest.json`. Keep raw inputs immutable. Fail visibly on missing inputs; never silently replace periods.

**Check:** Inventory and hash both PBJ quarters without changing originals. Manifest covers every required source. Wrong-period, missing-file and decoding fixtures produce actionable errors. Verify BLS occupation/area fields and geographic identifiers against source documentation before proceeding.

## 3. PBJ normalization and quality — data owner

**Build prompt:** Implement bounded-memory ingestion in `src/data.py`, using DuckDB and quarter-partitioned daily Parquet. Read provider and county IDs as text; build five-digit FIPS from state abbreviation and county component. Explicitly decode full cp1252 files with a supported streaming reader/conversion; samples use UTF-8. Apply every one-shot census/hour/date/geography rule, validating CY_Qtr against WorkDate and provider IDs against actual CMS documentation rather than a guessed pattern. Collapse exact duplicates with logged counts, stop on conflicting duplicates, retain valid zero hours, flag outliers without trimming, and allocate every valid day to its recorded county and flag provider county changes across and within quarters; never relocate days. Preserve pre-measure-exclusion observed-day/provider counts for coverage, including wholly excluded providers. Write quality counts and exclusions by quarter; no metrics yet.

**Check:** Fixtures cover AL/001 → 01001, provider leading zeros, exact/conflicting duplicates, invalid dates/codes, missing/nonpositive census, missing/negative/nonfinite required hours, valid zero hours and provider moves with asserted per-county day totals. Distinguish invalid-code rejection from valid unmatched geography; reconcile mutually exclusive rejection stages. Independent raw distinct-provider/exclusion counts reconcile with `quality_report.json`. Repeat preparation to verify checksum/config-based idempotence.

## 4. Labor and geography normalization — data owner

**Build prompt:** Produce canonical `labor`, `county_area` and `counties` tables. Use all-industry area totals for SOCs 29-1141, 29-2061 and 31-1131. Preserve suppression markers/status per field and null estimates; reject nonfinite/negative employment or jobs-per-thousand as unavailable rather than clipping. Validate unique source keys and at most one labor area per county/year; fail ambiguous mappings, retain unmatched counties as unavailable. Reconcile changed county equivalents without name joins or invented allocations. Simplify geometry offline without changing FIPS membership; complete join and coverage-loss reporting. Preserve valid unmatched counties with separate geometry/area/labor statuses; geometry join failure alone does not prove an invalid code. Validate all nine CT planning regions, PR, Alaska changes and cross-state areas. No invented allocation.

**Check:** Suppression stays null, never zero. Duplicate/ambiguous mappings fail; unmatched counties remain visible as unavailable. Shared-area joins do not multiply PBJ records. All canonical schemas/keys validate; simplified geometry retains the original FIPS set.

## 5. Facility and county measures — metrics owner

**Build prompt:** Implement `src/metrics.py` facility-quarter and county-quarter evidence. Over valid facility-days, sum only RN/LPN/CNA contract hours into H and census into resident-days R, calculate D=H/R and distinct valid reporting homes N including zero users. Aggregate sums before division. Compute V/U valid-observed-day coverage exactly as defined in prebuild-review.md, carrying U, V, exclusion and observed/zero-valid-provider counts; display its limitations. Compute absolute quarterly change and persistent demand. Retain counties with no valid days using the union county universe. Use all valid reporters each quarter, not an assumed balanced panel; missing quarters remain null. Keep full precision and facility evidence.

**Check:** Two homes with (census,hours)=(10,2),(30,12) give H=14, R=40, D=.35, N=2. Prior D=.25 gives delta=.10 and persistence=.25. Zero-census rows contribute nothing; missing quarters stay null. Independent direct SQL sums for three real counties agree within 1e-9. Coverage fixtures: 8/10=.8; 0/2=0 with N=0 and null rate; 0/0=null. Duplicates do not inflate U; movers contribute only recorded days to each county.

## 6. Fixed screening score — metrics owner

**Build prompt:** Produce one-row-per-county `screening.parquet` with all required measures, SOC estimates/statuses, area IDs, periods, coverage and flags. Calculate supply density and area employment across the three occupations, then the exact one-shot percentile/geometric-mean score. Reference population is counties with both rates and complete supply before user filters/thresholds. Persist reference size and component values/percentiles. Keep scores fixed under filtering. Rank by score descending, current demand descending, FIPS ascending.

**Check:** Component percentiles 25/100 give score 50; average ties and singleton=50 follow the formula. Scores stay in 0–100; missing inputs yield no score; n=0 persists reference size 0 and no_reference_population status with null percentiles/scores, never a fallback ranking. Shared-area estimates never become summed regional workforce totals. Filters cannot change stored scores.

## 7. State and filtering — controls owner

**Build prompt:** Implement pure `src/controls.py` state/actions, eligible county IDs, all exclusion reasons and selected ID. Defaults: all loaded states, demand .00, minimum homes 5, no selection, empty shortlist. Apply inclusive current-demand and both-quarter home thresholds, complete supply and valid geography. Missing wages do not exclude. Reject negative/nonfinite demand and noninteger/below-one home thresholds. Empty state selection means no counties; filters clear excluded selection but preserve shortlist. Reset restores defaults while preserving shortlist.

**Check:** Counts 5/4 fail threshold 5; exact boundaries pass; missing supply fails but missing wage passes. Invalid inputs fail explicitly. Empty/reset/filter transitions behave as specified; one returned ID set drives all views and never changes scores.

## 8. Linked map, scatterplot and ranked table — views owner

**Build prompt:** Implement `src/views.py` with the mockup's readable layout and the one-shot's chart semantics. County polygons use fixed 0–100 score color with distinct filtered/unavailable styles and required hovers. Scatter x=current HPRD, y=supply density (jobs per 1,000), fixed point size, score color; show area employment/ID in hover and explain shared-area bands. Add an accessible ranked-table selection fallback. Return county-selection actions; no business logic in views. Use labeled fixtures until real artifacts exist.

**Check:** All three views use the same eligible IDs. Clicking the same county resolves to the same FIPS from map/scatter/table; verify review-selected Pydeck polygon selection and MultiPolygon feature FIPS, with no-basemap/local GeoJSON and no interaction downloads. Highlight app-selected FIPS independently of read-only chart event state; ignore stale events. Empty/unavailable states render safely. Axes, units, legends and hovers match contracts; mockup figures never appear as factual data.

## 9. County detail and evidence — views owner

**Build prompt:** Add side-by-side quarterly H/R/D/N and coverage, absolute delta, facility evidence by quarter, score components, periods and quality flags. Show each occupation's employment, jobs per 1,000, median hourly wage/status and the labor area name/ID with shared-area warning. Missing wages show unavailable. Return add/remove shortlist actions. Include the one-shot's persistent limits on realized contract demand, delays, available recruits, profitability and branch catchments.

**Check:** Fixture and real-county detail values reconcile to saved county/facility aggregates. Both periods and all three SOCs appear with correct provenance. Missing values render accurately; actions return the selected FIPS.

## 10. Shortlist and exports — shortlist owner

**Build prompt:** Implement pure `src/shortlist.py`: add only currently eligible counties, idempotent add/remove, clear, and retained selections flagged with current exclusion reasons after filters change. Export selected counties once each in ranking order. Use stable-order UTF-8 CSV with every field specified in one-shot section 5, explicit period suffixes, text IDs, empty nulls, UTC time, manifest hash and active settings. Provide adjacent source/quality JSON. Disable empty export and document spreadsheet text import.

**Check:** Repeated actions preserve distinct membership; filter changes retain selections with flags. Export row count equals selected distinct FIPS. Assert every required export column and stable order against the one-shot, then confirm typed CSV round-trip preserves leading zeros, nulls, periods, eligibility reasons and provenance. JSON agrees with the run; empty selection disables export.

## 11. Streamlit integration — final assembly owner

**Build prompt:** Wire modules in thin `app.py`, keeping session state here only. Add state multiselect, .01-step demand input, integer home threshold with warning below five, reset, linked selection, shortlist and downloads. Banner states sample/full mode, fixed quarters, labor year, valid county coverage and eligible count. Explain score formula/reference size and empty states. Validate schema/run-manifest/hash compatibility at launch and show actionable missing/stale-artifact instructions. Cache aggregates/geometry by artifact hash; no raw parsing or downloads during interaction.

**Check:** Walk all three use cases: filter/investigate; select/inspect; shortlist/export. Views agree, reset works, filters preserve shortlist, and separate sessions do not share selections. Warm reruns read cached artifacts without raw ingestion/network fetches. Run module checks after integration.

## 12. Reproducibility and handoff — final assembly owner

**Build prompt:** Write README with cross-platform uv commands, local-path overrides, source acquisition, sample/full mode, artifact rebuilds, CSV import and troubleshooting. Measure preparation peak memory and warm filter/detail latency; record hardware, dataset size/mode and method, separating first load from warm latency. Investigate misses against <4 GB total preparation and <2 seconds warm interactions on full national data. Map the three user workflows to controls and actual acceptance results. Deliver requirements.txt generated consistently from pinned uv project dependencies, as required by the one-shot. Describe later object-storage/container deployment as future work only.

**Check:** Reproduce preparation, checks and launch from a clean team uv environment. Report measured results and unrun/full-data checks honestly. Verify no raw data/secrets committed and original documents unchanged. The fresh-agent dry-run review is documented in prebuild-review.md; its runtime gates remain future checks, not completed tests.

## Resolved choices and remaining gates

The completed fresh-agent dry-run review is in `prebuild-review.md`; its definitions govern every piece. Local DuckDB/Parquet and Streamlit are confirmed by the user; Supabase is superseded. The original mockup/document differences remain documented in the review.

- Available PBJ nurse files and samples live in the sibling dataset repo; both exact full quarters have been inventoried read-only. Never modify that repo.
- Exact May 2025 BLS estimates/definitions are listed by official BLS pages. Binary retrieval/schema validation and geographic joins remain Piece 2–4 gates. Acquire 2025 TIGER county/state geometry and validate all codes; no period substitutions.
- Coverage is V/U over observed days before measure exclusions, with explicit limitations and zero/null cases; moves use recorded county. Invalid codes are rejected separately from valid unmatched counties.
- Empty reference n=0 means null percentiles/scores and explanatory empty state; n=1 remains 50.
- Map choice is built-in Streamlit/Pydeck pickable GeoJsonLayer with no basemap; documentation verified, runtime/browser checks still pending.
- Scope follows PBJ: 50 states + DC + PR. Actual agency staffing territories and organization validation remain business inputs, with all loaded states selected by default as specified; neither blocks Piece 1.
- Missing `00-vision(1).md` means use `00-vision.md`. Preserve one-shot and all original documents.
- Add source/config/code/schema/metric/mode/geometry versions to artifact invalidation, publish artifact sets atomically, and separate sample/full outputs. Run preparation/memory/latency checks only during implementation and report actual measurements.

**Piece 1 is ready.** No build, installation, metrics computation, UI test or commit has occurred in the review.

## Preservation record

Pre-sync untracked files were backed up and byte-verified in `../dso576-pbj-staffing-project-backup-20261026-124308/`. Old local documents were neither committed nor restored. Obsolete `project-vision.md` remains only in the backup. GitHub main at c2505b2 supplies the working documents and team vision.
