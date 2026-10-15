# One-shot prompt: County screening for a nursing-home staffing branch

Build a local application that helps a staffing-agency account manager decide which counties deserve a closer look. Use this file, the supplied `USC-DSO-576-PS/dataset_<slug>` repository, and public data. Inspect the repository to find its actual name and files; `<slug>` is a placeholder. Deliver the application, reproducible data preparation, checks, and a README.

Our plan follows `00-vision(1).md`. The thresholds and scoring formula below are implementation choices that make the vision buildable; they are not findings from the data. We have divided the work into five teammate contributions. Each section explains its responsibility, what it receives and passes on, and how to check that it works.

- **Screen both sides of the market:** purchased contract hours establish realized demand; occupational employment describes the workforce from which an agency might recruit. Either alone can mislead.
- **Show evidence before confidence:** preserve periods, reporting-home counts, source lineage, and labor-area identifiers so an account manager can defend a shortlist.
- **Compare like seasons:** use CY2025Q1 and CY2026Q1 to distinguish persistent demand from a single winter; do not imply causation or a matched-facility trend.
- **Keep ranking transparent:** use a declared formula with visible components, no predictive model. Screening supports calls and investigation, not a branch-opening recommendation.
- **Separate preparation, metrics, state, display, and export:** each piece has a public contract and can be checked independently. Keep changing source mappings and scoring rules in their owning pieces.

**Who we are building for.** An account manager at a travel nurse staffing agency such as Aya Healthcare chooses counties for recruiting research and possible future branch investment after a weak quarter, client change, or annual territory review. Following existing clients and inbound requests misses unfamiliar markets. This tool exposes counties with both observed contract use and a workforce to investigate; wages provide cost context, not a profitability forecast.

**How the tool will be used.** (A) Select states the agency can staff and a demand minimum; inspect ranked map and demand-versus-supply scatterplot; choose counties worth calling. (B) Click a county; compare both quarters, reporting homes, and RN/LPN/CNA employment and wages; investigate whether demand persists and whether supply is plausible. (C) Add promising counties, compare the shortlist, and export evidence for follow-up. No sales CRM, live vacancies, recruiting forecast, or automatic branch decision.

**How our five contributions fit together**

| Teammate/module | Contribution | Receives → returns |
|---|---|---|
| 1. `src/data.py` | Acquire, validate, normalize sources | source manifest + raw files → typed Parquet tables, geometry, quality report |
| 2. `src/metrics.py` | Produce auditable county measures and scores | normalized tables + metric config → county screening table and facility evidence |
| 3. `src/controls.py` | Resolve UI state and filtering | screening table + user actions → validated state and filtered county IDs |
| 4. `src/views.py` | Render linked evidence | filtered rows + selected ID + facility evidence → map, scatterplot, detail panel and selection actions |
| 5. `src/shortlist.py` | Manage and export investigation selections | add/remove actions + screening rows + run metadata → shortlist table and CSV bytes |

`app.py` only wires these contracts into Streamlit. Use explicit arguments/returns; only the app adapter accesses Streamlit session state. Share schemas in `src/contracts.py`, configuration in `config.yaml`; no module reads another module's private variables. Piece 1 owns source adapters; piece 2 owns definitions; piece 3 owns filter semantics; piece 4 owns presentation; piece 5 owns export schema. Packaging and tests accompany each owner.

## 1. Teammate 1 — Data preparation and source quality

Our first piece gives the rest of the application a reliable foundation. It brings the staffing and labor files together while keeping their different geographic meanings visible.

**Sources.** Inspect repository documentation and sample files first. Use repository data when available; otherwise obtain the two exact quarters from [CMS PBJ Daily Nurse Staffing](https://data.cms.gov/quality-of-care/payroll-based-journal-daily-nurse-staffing). Obtain May 2025 all-industry area estimates and that vintage's county-to-area definitions from [BLS OEWS tables](https://www.bls.gov/oes/tables.htm). Use Census county geometry and state postal/FIPS crosswalk with a declared vintage compatible with source geography. Record exact download URLs, retrieval dates, versions, checksums, and discovered source-to-canonical column mappings in `data/source_manifest.json`. Never silently replace a quarter or labor year. If downloads are unavailable, accept explicit local paths and explain the missing input; demo mode may use repository samples, prominently labeled, without claiming national coverage.

PBJ grain is **one certified home (`PROVNUM`) on one calendar day (`WorkDate`)**. Required fields: `PROVNUM`, `STATE`, `COUNTY_FIPS`, `WorkDate`, `MDScensus`, `Hrs_RN_ctr`, `Hrs_LPN_ctr`, `Hrs_CNA_ctr`. Contract scope is these three direct-care columns; do not add administrative nursing categories or infer headcount. Read identifiers as text before conversion. Build `county_fips = state_fips.zfill(2) + COUNTY_FIPS.zfill(3)` using `STATE` postal abbreviation. Keep provider leading zeros; validate provider IDs against source documentation, never cast to integer.

The vision's preliminary inspection of a 280-home sample found the required fields, 37 homes and 50 county-code values with leading zeros, zero-census days, UTF-8 sample files, and 247 counties with sparse coverage. Treat these as reasons for checks, not assertions about the full files. Read samples as UTF-8 and full CMS files as `cp1252`; make encoding explicit in the manifest. Fail visibly on decoding/schema errors rather than guessing or dropping columns.

**Canonical disk tables** (types: `str`, `date`, `int`, `float`, nullable values retained):

| Table / unique key | Required columns |
|---|---|
| `pbj_daily` / provider_id, work_date | county_fips:str(5), state:str(2), quarter:str, census:float, rn_ctr:float, lpn_ctr:float, cna_ctr:float |
| `facility_quarter` / provider_id, county_fips, quarter | resident_days:float, contract_hours:float, valid_days:int |
| `labor` / area_id, soc, labor_year | area_name:str, employment:float?, jobs_per_1000:float?, median_hourly_wage:float?, status:str |
| `county_area` / county_fips, labor_year | area_id:str, mapping_status:str |
| `counties` / county_fips | county_name:str, state:str, geometry (GeoJSON) |

SOC mappings are RN `29-1141`, LPN/LVN `29-2061`, nursing assistants `31-1131`. Use all-industry totals, not industry subrows. Verify uniqueness before joining. Every county maps to at most one OEWS metropolitan or nonmetropolitan area for the chosen vintage; ambiguous mappings fail validation. Retain unmatched counties as unavailable. Preserve BLS suppression markers in status, convert estimates to null, never zero. Employment is an **area estimate across industries**, not available applicants or county employment. Counties sharing an area repeat the same estimate; never sum these repeated estimates into regional totals.

**Quality rules.** Exact duplicate provider/day records collapse with a logged count; conflicting duplicates stop preparation. Require dates within the declared quarter; exclude and count rows with missing/nonpositive census or missing/negative/nonfinite required contract hours. Valid zero hours remain observed zeros, with reporting ambiguity disclosed. Validate positive census and plausible source ranges, flag outliers without invented trimming. Reject invalid state/county codes; log unmatched geography and coverage losses. If a provider changes county, allocate its valid days to the recorded county and flag it. Check county-equivalent changes, including Connecticut, against the chosen geometry and BLS crosswalk; never join by county name or invent an allocation. Emit row, exclusion, duplicate, provider and county counts by quarter in `data/quality_report.json`.

**Keeping the full dataset manageable.** Use Python 3.11+, DuckDB, PyArrow, pandas, Streamlit, Plotly, and a county-capable map component with selection support; record compatible pinned dependencies. DuckDB performs chunked CSV ingestion, deduplication, joins and grouped sums without loading raw national daily files into pandas. Write partitioned daily Parquet by quarter and small facility/county aggregates to `data/processed/`; raw downloads remain immutable in `data/raw/`. Use a configurable DuckDB memory limit (default 2 GB), on-disk spill directory, and idempotent preparation keyed by source checksums/config hash. Pandas handles only small aggregates, display and CSV serialization. Cache aggregate/geometry loads by artifact hash; never reparse raw data on Streamlit reruns. Simplify geometry offline without changing FIPS membership. Fetch no data during ordinary interaction.

**Done when:** Required schemas/keys validate; `STATE=AL, COUNTY_FIPS=001` yields `01001`; provider leading zeros survive; duplicate/conflicting/suppressed/unmapped/zero-census fixtures follow the stated rules. Independent raw distinct-provider and exclusion counts reconcile to the quality report.

## 2. Teammate 2 — County measures and screening score

This piece turns the prepared data into a comparison the account manager can explain. A county should look promising on both demand and labor supply, and the numbers behind its score should be easy to inspect.

Compute each county/quarter over valid facility-days, with the same denominator for all three occupations:

```text
H = sum(rn_ctr + lpn_ctr + cna_ctr)       # purchased contract hours
R = sum(census)                          # resident-days, not unique residents
D = H / R                               # contract hours per resident-day (HPRD)
N = count(distinct provider_id)          # valid reporting homes, including zero users
delta = D_2026Q1 - D_2025Q1              # absolute HPRD change
```

Aggregate sums before division; never average daily or facility rates. County quarters use all valid reporters in each period, not an assumed balanced panel. Display `H`, `R`, `N`, and valid-day coverage with both rates; retain facility-level sums for inspection. Missing quarters yield null rates and change, never zero or infinity.

**Default eligibility:** both quarterly rates exist, `N >= 5` in each quarter, current `D >= demand_min`, all three area employment and jobs-per-thousand estimates are present, and geography/area mapping is valid. Wages may be missing without excluding a county. Demand minimum defaults to `0.00 HPRD`; reporting-home threshold defaults to 5 and is user-adjustable with a warning below 5. These are screening defaults, not statistical guarantees.

**Transparent score, computed once at preparation:** `persistent_demand = min(D_2025Q1, D_2026Q1)`; `supply_density = sum(jobs_per_1000 for the three SOCs)`; `area_employment = sum(employment for the three SOCs)`. Supply density measures workforce concentration; display employment alongside it to expose small labor markets. Reference population is all counties with both rates and complete supply, before user filters and reporting-home/demand thresholds. Define `P(x) = 100 * (average_rank(x) - 1)/(n - 1)` ascending, tied values get average rank; if `n=1`, use 50. `score = sqrt(P(persistent_demand) * P(supply_density))`, range 0–100; no score when inputs are missing. This equal-weight geometric mean rewards both components and penalizes a weak side. Persist reference-population size and component percentiles. Scores never change when filters change; sort eligible rows by score descending, current demand descending, then FIPS ascending. Explain the formula in the UI; scores express relative screening priority, not validated return on investment.

Return `screening.parquet`, one row per county, with names/IDs, both periods' `H/R/D/N`, valid-day coverage, delta, each SOC's three estimates/status, labor year/area, component values/percentiles, score, and quality flags. Return facility evidence keyed by county and quarter. Keep full precision internally; round only presentation.

**Done when:** Fixture: county A has valid rows `(census=10, contract=2)` and `(30,12)` from two homes; `H=14`, `R=40`, `D=.35`, `N=2` (not .30). Prior-quarter `D=.25` gives delta `.10` and persistent demand `.25`. A zero-census row contributes nothing. For percentile components 25 and 100, score is 50; ties and singleton ranks follow the formula. Independent direct SQL sums for three real counties match saved aggregates within `1e-9`. Shared-area joins neither multiply PBJ rows nor inflate area employment.

## 3. Teammate 3 — Filters and linked selections

This piece lets the account manager narrow the search without changing what the measures mean. It receives the screening table and user actions, and returns validated settings, eligible county IDs, exclusion reasons, and the selected county.

State is `{states:set[str], demand_min:float, min_homes:int, selected_county:str|null, shortlist:set[str]}`. Initial view selects all states present in the loaded data, demand 0.00, minimum homes 5, no selected county, empty shortlist. A visible banner states sample/full mode, both PBJ quarters, OEWS year, valid county coverage, and eligible count. Use identical eligibility and filtered IDs for map, scatterplot, and ranked table. Empty state selection means no counties. Reject negative/nonfinite demand and home thresholds below 1. Changing filters clears a selected county if excluded but preserves shortlist membership. County clicks in either chart or ranked table set the same selected ID; table selection is the accessible fallback. No eligible rows produces an explanatory empty state with filter-reset action. Do not silently relax thresholds.

Use a state multi-select, a demand input with step 0.01, and an integer reporting-home input. Demand and home thresholds are inclusive. Reject noninteger home thresholds as well as invalid ranges. A reset action restores defaults and clears county selection while preserving the shortlist. Keep the two comparison quarters fixed and combine all three occupations; no quarter or occupation selector is needed for this version. Return all applicable exclusion reasons for counties that fail the filters.

**Done when:** Default state and exact threshold boundaries match contract; a county with home counts 5/4 fails threshold 5; missing supply fails eligibility; missing wage does not. State/demand/home changes yield the same IDs for all views and never change stored scores. An empty state selection returns no counties; reset restores defaults without deleting the shortlist.

## 4. Teammate 4 — Map, comparison plot, and county details

This is where the account manager explores the results. It receives the eligible rows, selected county, and facility evidence, and returns linked views and county-selection actions. All views must tell the same story.

- **Map:** county polygons shaded by fixed 0–100 score scale; filtered-out counties muted, unavailable data distinct with a legend. Hover shows county/state, score, current HPRD, both home counts, and labor area. Selecting a county opens detail.
- **Scatterplot:** x = current contract HPRD; y = supply density (jobs per 1,000); point = eligible county; color = score, size fixed. Hover adds area employment and area ID. Label axes/units and explain high-demand/low-supply versus high-demand/high-supply; shared-area estimates can form horizontal bands. Do not label either quadrant profitable.
- **Detail:** side-by-side quarter rates and underlying hours/resident-days/home counts, absolute change, coverage/quality flags, facility evidence table by quarter, and RN/LPN/CNA employment, jobs per 1,000, and median hourly wages. Display area name/ID and shared-area warning beside labor estimates. Show missing wages as unavailable. Include score components, source periods, and an add/remove shortlist action.
- **Ranked table:** eligible counties and the same headline measures; supplies selection when chart interaction is unavailable. Leave styling and incidental wording to the builder; use readable labels, keyboard-accessible controls and no fabricated data.

Persistent caveat: PBJ realized contract hours are a floor on need, not unfilled orders or addressable demand; reporting exclusions and zero-versus-gap ambiguity limit coverage. PBJ is delayed roughly four months and OEWS is annual. Neither source establishes available recruits, agency costs, commute patterns, or profitability. County boundaries are screening units, not proven branch catchments.

**Done when:** A clicked county resolves identically from map/scatter/table; detail agrees with saved aggregates and shows both periods, all three occupations, area provenance and caveats. Empty and unavailable states render without crashing.

## 5. Teammate 5 — Shortlist, export, and final assembly

This piece turns exploration into a useful next step: a shortlist the account manager can take into market research and client calls. It receives shortlist actions, screening rows, filter results, and run metadata, and returns the shortlist table and downloadable files. This teammate also brings the five pieces together and documents how to run them.

Add only currently eligible counties; remove individually or clear. Show retained counties that become ineligible under new filters with a reason. Export all selected counties once each, sorted by the ranking tie-breaks; empty shortlist disables export. Preserve IDs as text in memory and CSV, and document text import for spreadsheet software that strips zeros. Export UTF-8 CSV with a header, no index, and empty cells for nulls.

Columns: county FIPS/name/state; score and component percentiles; both quarters' HPRD, hours, resident-days and reporting-home counts; delta; supply density; area employment; each SOC's employment/jobs-per-1,000/median hourly wage/status; area ID/name and labor year; current-filter eligibility/reason; active states, demand minimum and home threshold; sample/full flag, source-manifest hash, score-reference size, and UTC export time. Use a documented stable column order. Include period suffixes in field names. Download adjacent source/quality metadata as JSON so the CSV can be audited. Shortlist is session-local; no account or database required.

**Run the application.** Provide these commands from the repository root (implement the named preparation entry point):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.prepare --config config.yaml
python -m pytest
streamlit run app.py
```

Document input-path overrides, full/sample mode, source acquisition, artifact rebuilding and troubleshooting. Later cloud deployment uses the same versioned Parquet/geometry in object storage, preparation as a separate scheduled job, and a containerized Streamlit reader with per-session state; no raw-data downloads per visitor or shared mutable shortlist.

**Build order.** Complete pieces **1 → 2 → 3 → 4 → 5**. Use small typed fixtures at module boundaries so each piece can be built and checked on its own, then integrate after its checks pass. Keep the final assembly thin: business rules stay with the teammate who owns them.

**Done when:** Add/remove is idempotent; selections survive filters with flags; exported row count equals selected distinct FIPS; identifiers/nulls/periods/provenance round-trip using declared CSV types; no selection disables export.

**Final checks.** Measure preparation peak memory and warm filter/detail latency on the available laptop and state dataset size. Target <4 GB total preparation memory and <2 seconds for warm interactions on full national data; investigate missed targets and report actual measurements, never claim unrun full-data checks. Finish with a README mapping the three use cases to working controls and these acceptance results. A fresh-agent dry run should review this prompt plus the repository for unanswered choices before implementation; record gaps and resolve them explicitly. Do not present a review or full-data build as completed unless actually performed.
