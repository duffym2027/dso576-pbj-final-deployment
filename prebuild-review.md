# Prebuild review — Module 9.1

Fresh-agent dry-run review, 2026-10-26. A separate agent reviewed the documents and sources with no inherited conversation. The primary agent reconciled its findings below. Planning only: no application, environment, preparation pipeline, or UI was built, installed, or run.

## Readiness and authority

**Piece 1 is ready.** The requirements are sufficient to define contracts, configuration and the local project. Exact dependency resolution/import checks belong to Piece 1; downloaded workbook validation belongs to Pieces 2–4. Those are explicit acceptance gates, not checks claimed here.

Read: `one-shot-prompt.md`, `build-prompts.md`, `00-vision.md`, `technical.md`, `auxiliary.md`, the supplied mockup, and the sibling dataset README, sample README and relevant data-overview sections. The agreed vision defines a staffing-agency account manager's screening/research decision, not an automatic branch-opening recommendation. Detailed requirements remain the one-shot. Local DuckDB/Parquet and Streamlit supersede the older PostgreSQL/Supabase proposal by explicit user instruction. The mockup supplies layout, not different axes, defaults, selectable quarters or factual numbers. `00-vision(1).md` in the one-shot means the supplied `00-vision.md`; preserve the original wording.

## 1. Valid-day coverage: resolved contract

Define coverage as **valid observed provider-days / observed provider-days**, separately for each county and quarter. Label it “valid days / observed days” in the UI; do not label it calendar completeness.

- Resolve exact duplicate provider/day rows first; conflicting duplicates stop preparation.
- U (observed_days) counts distinct provider/day records with valid provider identity, an in-quarter date and valid recorded county identity, **before** census/hour exclusions. An invalid census or required hour still contributes to U. Valid geography lacking a map/labor join still contributes to its own county's U.
- V (valid_days) counts the subset with finite positive census and finite nonnegative values in all three required contract-hour fields. All three occupations use this common subset. Zero contract hours remain valid observations.
- coverage = V/U when U > 0, else null. Persist U, V, excluded_days=U−V and coverage in county-quarter and facility/county/quarter evidence. Include observed provider count and zero-valid-provider count; N remains distinct providers with at least one valid day.
- Aggregate the counts before division. A county with raw observations but V=0 remains in the evidence universe with N=0 and null D, not a zero rate. Empty U yields null coverage, not 0% or 100%.
- Rows without a usable provider/date/county cannot be assigned a county denominator; report their rejection counts separately by quarter and reason. Store reason flags plus a mutually exclusive first-rejection stage so reconciliation does not double-count rows with multiple defects.

Reasoning: U can be observed without inventing facility opening/closing dates or county residence on absent days. V/(90×N) would hide wholly excluded providers and incorrectly assume a moving provider spent a whole quarter in every recorded county. Both requested quarters have 90 calendar days, but that is not an evidence-based exposure denominator for movers.

Limitations: V/U says what fraction of recorded days survives cleaning. It does not detect entirely absent days/homes, CMS prepublication exclusions, unreported shifts, or whether observed zeros are reporting gaps. Display periods, U/V, N, observed providers and flags together. It is not national population coverage, completeness of a matched panel, or a statistical guarantee. No new coverage eligibility threshold is introduced.

Future fixture: 10 unique observed days, 8 valid gives 8/10=.8, even if another absent day is known externally; 0/2 gives 0% with null D and N=0; 0/0 gives null. Duplicate raw copies must not inflate U. These fixtures were specified, not run.

## 2. Provider moves: preserve the existing rule

Allocate each valid day to its recorded county, never to a provider's latest county. Detect more than one recorded county for a provider across the two input quarters and within each quarter; retain both flags. Evidence key remains provider/county/quarter. A provider can count in N for more than one county when it has valid days in each; national distinct-provider counts must use a distinct union, not summed county N. Observed invalid-measure days stay in U in their recorded county. Conflicting same-day county records are conflicting duplicates and stop preparation. Do not impute missing-day location or infer a physical move from a source-code change.

Future fixture: a provider has one valid day in A and two in B; county V is 1 and 2, total V=3, and both county rows carry the move flag. No day is reassigned.

## 3. Geographic validity versus join availability

Validate text components and state membership before joining. Unknown state abbreviations, malformed components, or codes confirmed nonexistent for the declared source geography are invalid: reject/quarantine with counts; do not coerce them to a neighboring county or silently repair them. Padding numeric county text to three characters follows the required normalization, not arbitrary truncation.

A valid county can lack geometry, a BLS area mapping, or required labor estimates. Keep that county and PBJ evidence with explicit statuses such as `geometry_unmatched`, `area_unmatched`, or `labor_unavailable`; leave dependent values null and exclude it from eligibility as required. Absence from a geometry join alone does **not** prove an invalid code. Unknown historical validity needs a source-geography review/status, not an invented allocation. Use versioned official code references and change records. Ambiguous one-to-many area mapping stops validation; repeated exact mapping rows may collapse with a logged count, but never silently multiply data.

To avoid dropping counties with missing quarters or no valid days, build the screening/evidence universe from the union of valid recorded PBJ county IDs and in-scope geometry IDs, with left joins. Explicitly distinguish no PBJ observation from observed zero contract use. Map valid counties lacking polygons cannot be drawn; list their counts/reasons and retain them in evidence tables. Map background may show unavailable/filtered polygons while selectable candidates, scatter and ranked table share the identical eligible ID set.

## 4. Score-reference edge cases

When reference n=0, persist reference size 0 and a `no_reference_population` status. Percentiles and score are null for every county; never zero, 50, infinity or a fallback ranking. Show an explanatory empty state and input/quality guidance; disable adding/exporting an empty shortlist. Retained selections, if artifacts change within a session, remain flagged unavailable. When n=1, use both percentiles=50 and score=50 per the one-shot. Ties use average ranks. Filtering never redefines the reference. Reference members require both rates and complete labor supply, before home/demand/state filters; missing geography/mapping cannot manufacture a complete input.

## 5. Geographic scope and exact sources

Use all valid source-covered counties/county equivalents in **50 states + DC + Puerto Rico**, including Alaska/Hawaii; do not silently restrict to the contiguous states. This follows the observed PBJ scope and the all-loaded-states default. Other territories without PBJ input are not fabricated as markets. Shared/cross-state BLS areas retain their complete area estimate even when a user filters to one state; never allocate that estimate to counties.

The fresh reviewer performed a read-only cp1252 scan: CY2025Q1 has 1,309,590 rows; CY2026Q1 has 1,303,830. Both have the eight required columns, the 50 states/DC/PR, and Connecticut county components 110–190 in steps of ten. These are file-inventory checks, not full quality validation. The primary agent independently inspected headers/first rows and confirmed provider `015009` survives as text.

Exact May 2025 estimates are listed on the official [BLS tables page](https://www.bls.gov/oes/tables.htm). Use the metro/nonmetro archive `https://www.bls.gov/oes/special-requests/oesm25ma.zip`, not state/national or industry subrows. The [May 2025 area page](https://www.bls.gov/oes/2025/may/oessrcma.htm) explicitly offers that vintage's definitions; use `https://www.bls.gov/oes/area_definitions_m2025.xlsx`. BLS also names that workbook in its [May 2025 release](https://www.bls.gov/news.release/archives/ocwage_05152026.pdf). Freeze these vintage URLs rather than relying on a mutable `/current/` path. Official publication/listing is verified; binary retrieval, archive integrity, workbook sheets, actual columns, suppression markers and all county mappings remain unverified until acquisition. Web-tool binary parsing failed; that is not evidence that BLS lacks the data. Never substitute May 2024/2026. Missing downloads require explicit local paths or a visible blocked input status.

Select **2025 Census TIGER/Line** county and state inputs. Official [county directory](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/) lists `tl_2025_us_county.zip`; [state directory](https://www2.census.gov/geo/tiger/TIGER2025/STATE/) lists `tl_2025_us_state.zip`. Use county GEOID and state STATEFP/STUSPS fields after validating actual schema. Simplify geometry offline and convert to longitude/latitude GeoJSON; preserve Polygon/MultiPolygon membership, holes and FIPS. Do not pull an old Plotly example county file with historic Connecticut counties.

Compatibility is a **validated join**, not a claim from equal year labels: compare distinct PBJ codes for both quarters against official 2025 county identities and May 2025 definitions (BLS's declared OMB area delineations). Check all nine Connecticut planning regions, PR, Alaska changes and cross-state areas explicitly. Preserve documented unmatched counties and report row/provider/county losses. Any incompatible old-to-new boundary needing a split remains unavailable; no name matching, areal weighting or invented allocation. Exact binary geography/mapping compatibility is a Piece 4 gate, not passed during this review.

## 6. Map component: selected, documentation verified

Use **Pydeck `GeoJsonLayer` inside Streamlit `st.pydeck_chart`**, with stable layer IDs, `pickable=True`, `on_select='rerun'`, and single-object selection. County FIPS is a feature property, not a transient array index. Resolve selected-object properties back to validated eligible FIPS; ignore stale or excluded selections. Business state lives in the app adapter; views return actions. Highlight the business-selected county independently of read-only chart selection so table/scatter selections also work. Preserve the ranked-table fallback.

[Streamlit 1.39 documentation](https://docs.streamlit.io/1.39.0/develop/api-reference/charts/st.pydeck_chart) documents selection support; [current API](https://docs.streamlit.io/develop/api-reference/charts/st.pydeck_chart) documents selected objects by layer and no-basemap support with Pydeck 0.9+. [Pydeck's official layer example](https://deckgl.readthedocs.io/en/latest/layer.html) demonstrates pickable GeoJSON polygons. Use Streamlit >=1.39 and Pydeck >=0.9 as API constraints; resolve and pin an exact compatible pair in Piece 1, not an untested version guess here. Avoid newer-only API arguments unless the chosen pin supports them.

Use locally prepared GeoJSON and no basemap (`map_provider=None`) to avoid tile downloads/API keys during interaction. Add a browser check of polygon clicks, selected feature/FIPS, MultiPolygon counties, filters/reruns and table fallback in Piece 8. API documentation supports this choice; no package installation, WebGL rendering, browser click or compatibility smoke test was run during this planning-only review.

## 7. Requirements added or made explicit in the plan

- Coverage numerator/denominator, raw observation counts, wholly excluded homes and null semantics must survive normalization into metrics, detail and quality metadata.
- Provider move fixtures must assert actual allocation, not merely presence of a flag.
- Geometry/area mismatch statuses must preserve valid county evidence and separate them from invalid-code rejections.
- Empty score reference and all-invalid county fixtures need explicit checks.
- Include the union county universe, fixed full reference, full export schema/stable column order, IDs and metadata hash contracts in Piece 1; test every required export column later, not just row counts.
- Treat `requirements.txt` as a required one-shot deliverable, generated from pinned uv dependencies; the previous plan made it optional.
- Schema-check BLS XLSX inputs and choose an XLSX reader; preparation-only geometry reading/reprojection/simplification also needs declared dependencies. Record those in Piece 1; keep large/raw data outside pandas.
- Cache/artifact keys include source/config hashes, code/schema/metric version, mode and geometry version. A metric rule change must rebuild fixed scores rather than reuse stale artifacts.
- Record outlier flags without unprovided thresholds/trimming: use source-documented bounds where available; flag nonfinite/negative values under explicit rules, and record any still-undefined advisory range rather than inventing “plausible” cutoffs.

## Remaining business decision and limitations

No remaining business decision blocks **Piece 1**. User/state access filters, defaults and score formula are already specified. Actual agency operating territories and organization validation remain a later business input: the v1 default keeps all source states/DC/PR visible and lets the user select where they can staff; it does not assert the agency has permission or capacity everywhere. Changing scoring weights, thresholds, geographic scope or allowing a different source vintage would be a business/requirements change, not a routine implementation choice.

Missing downloaded auxiliary inputs and runtime checks remain explicit build gates. No full quality audit, SQL reconciliation, preparation memory measurement, latency benchmark, or UI acceptance test has been run. Original documents remain unchanged; only this review and the build plan are updated. No commits.

## Additional contract details from the fresh review

Validate provider IDs using actual CMS source documentation, not an invented digits-only CCN pattern. Check `CY_Qtr` as well as `WorkDate` against the declared quarter. Labor employment/jobs-per-thousand inputs must be finite and nonnegative; invalid estimates are unavailable with field-specific flags, not clipped or set to zero. Preserve source status per estimate (employment, density, wage), not one ambiguous row status, and expose those in evidence and export metadata.

Write artifact sets atomically with a complete-run manifest, so failed preparation cannot mix source vintages or stale tables. At launch validate schema/manifest/hash compatibility and show actionable preparation instructions if artifacts are missing or incompatible. Keep sample/full artifacts distinct. Report first-load performance separately from warm interactions and full-data preparation.

These refine technical validation, not the already specified equal-weight score, five-home default or demand threshold. The team may later evaluate their business usefulness; no additional quality threshold or altered ranking is authorized by this review.
