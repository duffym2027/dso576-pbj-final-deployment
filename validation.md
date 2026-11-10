# Nurse Market Explorer — MVP validation

**DRAFT — Maya case and supporting handoffs, video and acceptance checks remain; not submission-ready.**

Nurse Market Explorer helps a staffing-agency account manager choose counties for recruiting research and client calls. Choosing a market on historical contract use alone can overlook recruiting constraints; occupational employment alone does not establish current facility interest. The app combines county nursing-home staffing evidence with area occupational estimates to make an investigation shortlist reviewable. It does not predict recruits, commercial returns or branch feasibility. Project intent: [vision](00-vision.md) and [one-shot requirements](one-shot-prompt.md).

[Live app](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/) · deployed branch `mvp/integration-20261103` / `app.py`, confirmed through the host management panel. Sources: CMS PBJ CY2025Q1/CY2026Q1, BLS OEWS May 2025 and county geography; full prepared national release, not a sample. The active bundle and saved-check linkage are recorded in [publication-match.json](evidence/mvp/publication-match.json). Observations are dated November 9, 2026; deployment identity beyond the branch and locally checked publication is not a claim that a running host commit hash was exposed.

The cases and calculations below support limited research decisions. Four cases with finished five-part narratives are included: Alex, Sophia, Jordan and Priya. Lorraine's uploaded Maya file remains explicitly unfinished. Missing supporting assets, final delivery checks and attribution limits are listed in Section 2 and [mvp-review.md](mvp-review.md); an upload is not itself evidence of completion.

## 1. Design

### Users, situation and evidence

The primary user is an account manager at a nursing staffing agency, screening counties before investing recruiting effort or making client calls. This is the intended user in the project vision, not a claim that the team interviewed a real account manager. BLS identifies competitive pay, recruiting packages and site selection as employer uses of OEWS: [What is the OEWS program?](https://www.bls.gov/oes/handout.htm), U.S. Bureau of Labor Statistics. This supports the information need; the exact research budget and gate in Alex's case are constructed assumptions.

CMS requires reporting of paid service hours including agency/contract staff; meal breaks, leave and unpaid work are excluded: [PBJ Long-Term Care Facility Policy Manual, version 2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), Centers for Medicare & Medicaid Services, section 2.2(c). Historical contract hours therefore motivate investigation but cannot establish today's unfilled orders or an agency's addressable revenue.

OEWS measures occupational jobs and straight-time gross wages in covered establishments, with exclusions including overtime premiums, shift differentials and employer benefit costs: [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), BLS. This is workforce context, not available recruits or complete recruitment cost. Metro/nonmetro definitions govern the county join: [May 2025 Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), BLS. These sources support the following design reasoning; they do not validate the ranking weights or prove commercial feasibility.

### Features and why they serve the decision

| Feature | Decision purpose and limits | Evidence |
|---|---|---|
| State, current-HPRD and both-quarter home filters | Narrow the territory and avoid treating a very small reporting base as broad market evidence. Five homes is a product default, not a validated reliability cutoff | `src/controls.py`; Alex Figure 1; `tests/test_piece7.py` |
| Fixed score and visible component formula | Combine historical contract intensity and occupational concentration without changing a county's score when filters change. Equal geometric weighting is a transparent design choice, not an estimated success probability | `src/scoring.py`; `app.py`; `tests/test_screening_calculations.py` |
| Map, scatterplot and ranked selection table | Offer geographic and demand/supply comparisons with a table fallback. Counties are screening units, not established commuting catchments | `src/views.py`; `tests/test_piece8.py`; complete live linked-selection/keyboard acceptance pending |
| Side-by-side quarters and facility evidence | Expose H/R/D/N, observed-day coverage and concentration so a manager can challenge the headline. Comparing the same calendar quarter limits seasonal mismatch but does not prove persistence or causation | `src/metrics.py`; Alex Figures 1, 3a–b; `tests/test_piece5.py`, `test_piece9.py` |
| Labor area, occupational status and missing wages | Make geography and missingness explicit; avoid interpreting jobs already held as recruitable applicants or replacing an unavailable wage with zero | BLS sources above; Alex Figure 2; `src/normalize.py`, `src/views.py` |
| Session shortlist, eligibility reasons, CSV and JSON | Preserve a research handoff, including source periods, settings and counties that later fail filters. Export content tests do not establish completed browser downloads | `src/shortlist.py`, `src/explanations.py`; `tests/test_piece10.py`, `test_shortlist_explanations.py` |
| Checked prepared publication | Keep the live app portable and prevent silent mixing of code, configuration, sources or artifacts | `DEPLOYMENT.md`; `tests/test_deployment.py`; publication-match report |

### Alternatives and deliberate limits

Inspecting CMS files and BLS tables directly makes original fields and footnotes available, but requires the county/area join and aggregation the app assembles. Job postings supply current role-specific advertised terms; California's [Pay Transparency FAQ](https://dir.ca.gov/dlse/california_equal_pay_act.htm), Department of Industrial Relations, questions 26 and 28–29, explains required pay ranges in covered postings and that benefits need not be posted. Direct facility conversations could establish current interest, procurement access and commercial terms. Neither alternative was represented as completed research in Alex's case.

The one-shot specifies transparent screening rather than a predictive model. The app deliberately has no live vacancy feed, recruit-availability forecast, cost/ROI model, CRM, automatic branch recommendation or imputation of missing wage estimates. Available data do not supply those answers. Shared area estimates repeat across counties and must not be summed as separate county workforces. Valid/observed-day coverage does not establish complete facility or calendar coverage.

The request log records further needs, rather than completed features: CR-01 worked score explanation; CR-02 verified facility names/cities; CR-04 comparison handoff; CR-05 readable source-quality summary; CR-06 concentration of missing days; CR-09 reasons for every excluded unselected county; CR-11 shared-workforce geography in the shortlist, demonstrated by Jordan’s case. CR-03 and CR-10 have implemented retained-shortlist explanations and automated acceptance but remain open pending browser acceptance. See [change-requests.md](change-requests.md). No request status or teammate judgment has been rewritten here. **Gap:** stronger user research and a separately preserved professor starting-build comparison are not available; the current design defense must not imply either was completed.

## 2. Cases

### Coverage, provenance and outstanding handoffs

Fetched every advertised remote branch on November 9, 2026: `origin/main` at `7b82e7f` and `origin/mvp/integration-20261103` at `22bce77`. The deployed app branch is the integration branch. The main-branch uploads below are integrated with their history and original files preserved; no application code or runtime publication is changed. Grant's uncommitted working draft and unrelated local files are excluded from this integration.

| Contributor / case | Verified files and decision | Completion / specific remaining items |
|---|---|---|
| Grant Woolf — Alex Rivera | [Final memo](cases/alex-rivera-napa-feasibility-final.md), [8-page PDF](cases/case-alex-rivera-napa-feasibility.pdf), four linked live screenshot crops, facility CSV and runnable check. Advance/defer Napa to bounded research despite unavailable RN wage | Five sections complete; included below. Existing integration commit `c68d54d` |
| Yanfei (Helen) Li — Sophia Chen | [Completed case](cases/sophia-chen-county-prioritization.md), ten linked screenshots; prioritize Lauderdale over Olmsted under a 0.55 current-HPRD rule | Five sections complete; included below. Main commits `cfacfb5` / `7b82e7f`. **MISSING:** standalone final PDF. No separate calculation file is cited |
| Michael Duffy — Jordan Ellis | [Final memo](cases/jordan-final.md), [6-page PDF](cases/jordan-final.pdf), seven linked screenshots, [check](cases/check-jordan-live.py), paired live CSV/JSON and verification output. One shared study versus two county studies | Five sections complete; included below. Integration `22bce77` and main `678d191` preserve equivalent uploads. Saved-export check rerun successfully |
| Lorraine Wangsawidjaja — Maya Patel | [Uploaded working file](cases/maya-sales.md), main `e6137c8`. Prioritize individual Los Angeles facilities for sales contact | **MISSING:** author's interpretation and verdict (parts 4–5 explicitly pending), four screenshot files, five cited calculation/source files, final memo/PDF. Not included as a finished case |
| Deven Iyer upload — Priya Nair | [Submitted 3-page PDF](cases/priya-mingo-final.pdf), main `d0954ef` by Deven Iyer. Keep five-home county gate; treat Mingo as a single-facility lead | Five narrative sections complete and one screenshot embedded; original pages included below. **MISSING:** cited `mingo_check.py`, selection-visible capture, editable case and separate screenshot asset. Commit identifies uploader; PDF does not identify author |

The four completed narratives address different decisions: Alex's missing-compensation research gate, Sophia's threshold-based county priority, Jordan's shared-area research organization, and Priya's sparse-reporting county-versus-facility inference. Maya's proposed facility sales priority is also distinct but not finished. These cases cover difficult missingness, threshold, geography and small-base interpretations; they do not establish actual interviews or current commercial demand. Team confirmation of the complete roster and the additional Deven upload's authorship is still needed.

**Exact missing Maya assets:** `cases/screenshots/maya-live-defaults.png`, `maya-la-filters-totals.png`, `maya-provider-056195-detail.png`, `maya-provider-555839-detail.png`; `cases/evidence/maya-sources.md`, `cases/check_maya_sales.py`, `cases/evidence/maya-check-output.txt`, `maya-los-angeles-facilities.csv`, `maya-source-record.json` (the final two under `cases/evidence/`). Her file itself warns not to submit it yet. Its candidate interpretations are not substituted for her judgment.

**Review qualifications:** Sophia's part 4 attributes the labor-area statement to “Source 2,” while her numbered Source 2 is Care Compare; her later BLS Concepts link is relevant. This citation label needs Helen's correction. Priya's screenshot shows the county evidence but not her stated all-state / one-home selections; its older coverage labels differ from the active app's valid/observed-day labels. Treat it as submitted evidence, not a fresh verification of the current host. Missing calculation code prevents reproducing her claimed provider check. These qualifications remain visible even though the narratives have five finished sections.

The following cases preserve their authors' wording and conclusions. Only heading levels, image/link paths and print presentation change. Sophia’s print views crop the real screenshot pixels to enlarge the filters, county evidence and ranking rows; the ten original captures remain alongside them. Jordan’s demand/workforce panels are paired for print. Priya's original PDF pages are reproduced directly, retaining her original line breaks and links in the linked source PDF. No missing case judgment, source claim or check output has been invented.

### Alex case: Alex Rivera: advance Napa to a bounded research step

**Bottom line:** Advance Napa to the constructed two-hour research step. The live evidence passes the stated gate despite missing RN median wage; this decision does not approve a recruiting campaign.

#### 1. The person and the decision


Alex Rivera is a **constructed persona**, a California recruiting manager at a healthcare staffing agency serving skilled nursing facilities. At a territory review, Alex must decide whether to advance Napa County to recruiter feasibility research when RN median hourly wage is unavailable. A mistaken advance wastes research effort; a mistaken rejection could overlook a viable lead. The decision rule and two-hour budget in part 2 are **scenario assumptions, not validated industry standards**.

**Scope:** this case ends with Alex’s advance/defer decision. Compensation research and facility calls are proposed next actions; neither has occurred. The live app was inspected on November 9, 2026. Alex’s decision is to advance to the bounded research step.

#### 2. Their real situation and alternatives


Alex needs enough evidence to justify investigating recruitment, rather than proof that a campaign will succeed. BLS identifies competitive pay and recruiting packages as uses of OEWS [1]. CMS staffing hours describe paid services [2]; OEWS describes jobs and wages in covered occupations [3–4]. Neither source establishes current Napa vacancies, recruitable applicants or commercial feasibility.

**Alternatives:** source CMS files and BLS tables allow direct inspection of definitions and missing values, but require aggregation and geographic joins. Current job postings can provide position-specific advertised pay and requirements: California’s guidance requires pay scales in covered postings, while benefits need not be included [6]. Postings do not establish accepted offers, total costs or a complete vacancy count. Direct facility contact could clarify present staffing interest and commercial terms. Those are proposed inquiries, with no findings claimed here. Part 5 assesses the app’s place among these alternatives.

**Advance rule:** all four conditions in part 4 must pass. Missing RN median wage alone does not exclude Napa from this initial stage. If all pass, Alex will advance Napa to one research step of **up to two hours**, checking current RN compensation evidence and contacting facilities about present agency-staffing interest. If a condition fails or remains unresolved, Alex will defer and identify the evidence needed to reconsider. These are the scenario assumptions introduced in part 1. A recruiting campaign would additionally require current compensation, facility demand and commercial feasibility evidence.

**Implementation check:** the app’s home minimum matches Alex’s rule. [`defaults`](src/controls.py), lines 10–11, sets `min_homes=5`; [`reasons`](src/controls.py), lines 18–22, checks `reporting_homes` separately for every quarter in [`QUARTERS`](src/config.py), line 8: CY2025Q1 and CY2026Q1. [`app.py`](app.py), lines 60–62, exposes the demand and home controls. The app defaults to `demand_min=0.0`, checks that minimum only for the current quarter, and allows zero HPRD; Alex independently requires **HPRD > 0 in both quarters**. App eligibility alone therefore does not establish that Alex’s rule passes.

**Sources:** all six retained URLs and the quoted excerpts below were opened and checked on November 9, 2026. Excerpts identify the specific support; conclusions about Alex are inferences rather than source findings.

1. **BLS**, [What is the Occupational Employment and Wage Statistics (OEWS) program?](https://www.bls.gov/oes/handout.htm), “Who uses OEWS data?” Supporting excerpt: “to determine equitable and competitive pay, to develop recruiting packages, and to make site selection decisions.” Supports the role’s information needs, without validating this persona’s rule.
2. **CMS**, [Payroll-Based Journal Long-Term Care Facility Policy Manual, version 2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), section 2.2(c). Supporting excerpt: “is paid to deliver services for each day worked.” The sentence expressly includes agency and contract staff; the following text excludes meal breaks, leave and unpaid work. Thus reported hours concern paid services, not unfilled orders or billing revenue. This current manual verifies the definition, not the accuracy of the app’s earlier-period records.
3. **BLS**, [OEWS Handbook of Methods: Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), “Key concepts and definitions” and “Scope and exclusions.” Supporting sentence: “Wages for the OEWS survey are straight-time, gross pay, excluding premium pay, such as overtime.” Employment estimates count full- and part-time occupational jobs in covered nonfarm establishments; self-employed workers are excluded. Wages also exclude shift differentials and employer benefit costs. Cross-industry estimates extend beyond nursing homes. **Inference:** these jobs are not a pool of available recruits, and wages are not agency bill rates or full placement costs.
4. **BLS**, [OEWS Frequently Asked Questions](https://www.bls.gov/oes/oes_ques.htm), “What are mean wages? What are median wages?” Supporting excerpt: “an occupational median wage (50th percentile) estimate is the boundary between the highest paid 50 percent and the lowest paid 50 percent”. The median is a wage-distribution midpoint, not a promised recruiting offer. Unavailability provides no estimate of that midpoint.
5. **BLS**, [May 2025 Metropolitan and Nonmetropolitan Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), California. The “Napa, CA” entry lists “Napa County” alone. Supports the boundary match in part 4, without defining a commuting or recruiting catchment.
6. **California Department of Industrial Relations**, [California Equal Pay Act and Pay Transparency Law: Frequently Asked Questions](https://dir.ca.gov/dlse/california_equal_pay_act.htm), questions 26, 28–29. Supporting sentence: “An employer with 15 or more employees must include the pay scale for a position in any job posting.” The guidance defines the scale as expected salary/hourly pay on hire and says benefits need not be posted. Supports advertised pay as evidence to investigate, without treating it as total compensation.

#### 3. The app in use


**Live link:** [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/).

**What they select and see:** on November 9, 2026, the live app showed California selected, current-quarter HPRD minimum 0 and reporting-home minimum 5, with Napa (`06055`) selected. The page labels FULL data, PBJ CY2025Q1/CY2026Q1 and May 2025 OEWS. County evidence shows:

| Measure | CY2025Q1 | CY2026Q1 |
|---|---:|---:|
| Contract hours | 17,175.46 | 22,744.63 |
| Resident-days | 43,544 | 44,362 |
| Displayed contract HPRD | 0.394 | 0.513 |
| Reporting homes | 6 | 6 |
| Valid / observed facility-days | 540 / 540 | 540 / 540 |
| Excluded days | 0 | 0 |

The live score is 37.8/100, persistent demand 0.394 and supply density 30.16 jobs per 1,000. The labor area is `34900`, Napa, CA. RN/LPN/CNA employment is 1,610/280/460, and displayed jobs per 1,000 are 20.65/3.55/5.97. RN median wage is unavailable (`source_marker:*`); LPN and CNA median hourly wages are $40.24 and $24.21. The displayed county flag is `rn_median_hourly_wage:source_marker:*`.

**Live screenshot evidence.** The following crops retain actual pixels from the three supplied live-app screenshots; originals remain in `screenshots/`. Figure 1 records the selections for all views. Cropping and arrangement improve print readability; no values were redrawn.

![California filters and Napa quarterly totals](cases/screenshots/alex-napa-filters-totals.png)

*Figure 1. California selected; current-quarter HPRD minimum 0.00; reporting-home minimum 5. The adjacent Napa evidence shows positive HPRD, six homes and 540/540 valid/observed days in each quarter. Two regions of the same screenshot are arranged side by side.*

![Napa labor area and occupational wage evidence](cases/screenshots/alex-napa-labor.png)

*Figure 2. Napa labor area 34900 and all three occupational inputs. RN employment and density are available while median hourly wage is unavailable. The quality flag records that missing wage. Selections are documented in Figure 1.*

![Napa facility-quarter hours and resident-days](cases/screenshots/alex-napa-facilities-values.png)

*Figure 3a. All 12 facility-quarter rows: six providers in each quarter, with county 06055, resident-days and contract hours. Provider 555095 dominates the reported hours.*

![Facility evidence coverage columns](cases/screenshots/alex-napa-facilities-coverage.png)

*Figure 3b. Coverage columns from the same table, in exactly the row order of Figure 3a: each row has 90 observed and valid days, zero excluded days and coverage 1.*

All 12 facility-quarter rows show no recorded moves and no facility-level quality flags. The unavailable RN wage is flagged separately in the workforce evidence.

#### 4. Reading the result for their decision


**Does the number measure what this person cares about?** It supports the initial gate, with limits. [`aggregate`](src/metrics.py) sums RN, LPN and CNA contract hours over accepted facility-days, then divides county hours by county resident-days. HPRD is paid contract nursing intensity, not RN-only demand or unfilled orders [2]. [`screening_rows`](src/scoring.py) scores the lower quarterly HPRD against summed occupational jobs-per-thousand; wages are not an input. A score with missing RN wage can support the limited decision in part 2, but cannot establish recruiting economics.

**Who is in the rows, and who is not?** Raw PBJ rows represent facility-days. [`src/data.py`](src/data.py), lines 88–135, rejects invalid identities/dates/geography and excludes days with nonpositive/invalid census or missing, negative or nonfinite contract hours. [`src/metrics.py`](src/metrics.py) counts reporting homes with accepted days. Valid/observed-day coverage describes retained observations; it does not establish coverage of every operating facility or calendar day.

The county screen joins PBJ totals to cross-industry OEWS area estimates [3]. [`src/normalize.py`](src/normalize.py) preserves source-marker wages as unavailable; [`src/scoring.py`](src/scoring.py) attaches complete area estimates without allocating them to counties. The live page maps Napa (`06055`) to Napa, CA (`34900`). The original May 2025 BLS workbook also reports RN `H_MEDIAN=*`; its Field Descriptions sheet defines this as a wage estimate not being available, without identifying the reason. BLS lists Napa County as that area’s sole county [5]. Although the boundaries coincide here, estimated jobs do not measure resident nurses or available applicants. Elsewhere, shared estimates must not be summed across counties.

**What outside the data matters to this decision?** Current RN pay, shift and credential requirements, commute willingness, agency costs, facility interest, bill rates and vendor access remain unknown. OEWS excludes relevant pay components [3]; postings can omit benefits [6]. These gaps motivate the proposed next step; this case makes no claim that they have been resolved.

**What could they wrongly conclude from it?** A high score does not establish economical RN recruitment, unavailable wage does not mean zero pay or no RNs, and combined contract hours do not represent RN vacancies. These are kind 3, **the real thing or a stand-in**. Kind 6, **share of whom**, concerns occupational concentration among jobs rather than people available to recruit; kind 5, **which dates belong**, concerns historical observations used for a current decision. Facility reconciliation can check arithmetic, but cannot prove that absent facilities or days are representative.

**Concentration and precision checks:** provider `555095` contributes 12,211.13 / 17,175.46 = **71.1%** of earlier-quarter contract hours and 17,725.64 / 22,744.63 = **77.9%** of later-quarter hours. Six reporting homes therefore do not establish broad-based demand across six equally active buyers. This concentration is interpretable and does not block the constructed research gate, but Alex should investigate that provider’s current interest before generalizing the county pattern.

The original BLS workbook’s `JOBS_1000` values are RN 20.648, LPN 3.549 and CNA 5.966. Their sum is **30.163**, displayed as **30.16**. The separately rounded components sum to 20.65 + 3.55 + 5.97 = **30.17**. [`src/scoring.py`](src/scoring.py) sums the stored inputs with `math.fsum`; [`src/views.py`](src/views.py) formats the total and components to two decimals. The difference comes from rounding after summation versus before summation; it is not a missing occupation or a discrepancy to “correct” by editing the data.

**Advance-rule evidence table:**

| Condition | Live evidence | Pass/fail/unresolved |
|---|---|---|
| At least five reporting homes in each quarter | 6 and 6; CSV contains six distinct valid providers per quarter | Pass |
| Contract HPRD > 0 in each quarter | Live 0.394 and 0.513; recomputed 0.394439187948 and 0.512705243226 | Pass |
| Facility evidence reconciles; no unresolved coverage/quality barrier to interpreting these measures | CSV sums match both live hours/resident-day totals and home counts; 540/540 valid/observed days and zero excluded each quarter; facility flags empty and moves false. RN-wage flag and concentration are understood limitations | Pass for this limited gate |
| Required occupational supply inputs available | RN/LPN/CNA employment and jobs-per-thousand all marked available; missing wage is not a score input | Pass |

**Calculation code and output:** [`check_alex_napa.py`](cases/check_alex_napa.py) preserves identifiers as text, checks duplicate provider-quarter rows and recalculates totals. Its core CSV calculation is:

```python
import csv
import math
from pathlib import Path

rows = list(csv.DictReader(
    Path("cases/evidence/alex-napa-facilities.csv").open(
        encoding="utf-8-sig", newline="")))
for quarter in ("CY2025Q1", "CY2026Q1"):
    group = [r for r in rows if r["quarter"] == quarter]
    hours = math.fsum(float(r["contract_hours"]) for r in group)
    days = math.fsum(float(r["resident_days"]) for r in group)
    homes = len({r["provider_id"] for r in group
                 if int(r["valid_days"]) > 0})
    dominant = next(r for r in group if r["provider_id"] == "555095")
    share = float(dominant["contract_hours"]) / hours * 100
    print(quarter, homes, hours, days, hours / days, share)
```

In the team repository, run:

```text
uv run python cases/check_alex_napa.py cases/evidence/alex-napa-facilities.csv
```

The complete script’s CSV output was:

```text
CY2025Q1
  homes=6; hours=17175.46; resident_days=43544; HPRD=0.394439187948
  valid/observed=540/540; excluded=0
  provider 555095 hours=12211.13; share=71.1%
  facility flags=[]; moved providers=[]
CY2026Q1
  homes=6; hours=22744.63; resident_days=44362; HPRD=0.512705243226
  valid/observed=540/540; excluded=0
  provider 555095 hours=17725.64; share=77.9%
  facility flags=[]; moved providers=[]
```

Original export filename: `2026-11-09T19-14_export.csv`; SHA256 `8f87fc80d1c87432da999bc83dd2a3acc87356de081cf803d3c9ca0470372fb5`. This identifies the inspected file, not authenticated live-download provenance. Adding `--oews-zip` with the path to `oesm25ma.zip` reproduces the original-workbook precision check:

```text
Sum before display rounding=30.163; displayed total=30.16
Sum of individually displayed values=30.17
```

**Scope of validation:** facility CSV arithmetic reconciles with the live county view, establishing consistency within the app’s prepared evidence. It is not an independent reconstruction from raw CMS daily records and does not establish that all facilities/days were reported, staffing orders remain current, or recruits are available. A 540/540 observed-day ratio does not remove those limitations.

#### 5. The verdict: prove or break


**Verdict — advance Napa to the bounded research step.** Every condition in the constructed rule passes on the inspected evidence. The unavailable RN wage is an explicit question for the proposed two-hour step, along with provider `555095`’s current staffing interest and the concentration of historical contract hours. This case ends at the advance decision; no compensation research or calls are represented as completed.

**Prove for this limited decision:** the app brings the two quarters, reporting-home counts, source geography, occupational inputs and missing-wage status into one inspectable screen. The facility export agrees with the displayed totals, and original BLS precision explains the apparent supply-density discrepancy. Missing wage remains visible rather than being silently filled, and the score does not claim to price recruitment. For Alex’s stated gate, the available historical evidence supplies each required input; the unresolved current compensation and commercial questions require new evidence rather than another historical score. These checks support the limited use; they do not prove that Napa is commercially feasible or that the app is optimal for every staffing decision.

Compared with examining CMS and BLS separately, the combined screen makes the gate directly reviewable; no time saving has been measured. Postings and direct facility contact would supply the current compensation, buyer interest and commercial terms this screen lacks, so they are complementary next actions. With these explicit limits, Alex is better off using the app for this initial decision. Do not use it to approve a campaign, set pay/bill rates, promise placements or open a branch. No app change request is supported by an observed misleading behavior in this case; the two identified concerns are disclosed or resolved, while current feasibility evidence cannot be recovered from these historical measures alone.




### Sophia case: Case: Sophia Chen — County prioritization


#### 1. The person and the decision

Sophia Chen is a market research analyst at a healthcare staffing agency that supplies nurses to skilled nursing facilities. Each month, she identifies counties where her agency should investigate potential staffing opportunities. In November 2026, she must decide whether to prioritize Olmsted County, Minnesota, or Lauderdale County, Mississippi, for further market research. Choosing poorly could waste her team's limited research time on a market that does not meet the agency's staffing-demand criteria.


#### 2. Their real situation and alternatives

As a market research analyst at a healthcare staffing agency, Sophia needs to identify counties where nursing homes may have unmet staffing needs and where her agency could find potential clients. According to the Centers for Medicare & Medicaid Services (CMS), nursing homes report daily staffing hours and resident counts through the Payroll-Based Journal (PBJ) system. Sophia can use hours per resident day (HPRD) to compare staffing levels across counties. However, CMS notes that PBJ data may not fully represent actual hours worked, so lower HPRD does not necessarily mean a facility is looking to hire temporary staff (Source 1).

Without the team's app, Sophia could download and analyze CMS PBJ data herself or use Medicare Care Compare to review individual nursing homes' staffing levels and turnover rates (Source 2). These alternatives provide useful information but require additional work to compare counties and identify potential opportunities. Beyond staffing levels, Sophia would also need to consider local nurse availability, labor costs, and whether facilities are actually willing to contract with staffing agencies. These factors are important for deciding which county to pursue but cannot be determined from HPRD alone.

**Sources:**

- **Source 1:** Payroll Based Journal Methodology — Centers for Medicare & Medicaid Services (CMS). <https://data.cms.gov/resources/payroll-based-journal-methodology>

- **Source 2:** Staffing for Nursing Homes — Medicare.gov, Centers for Medicare & Medicaid Services (CMS). <https://www.medicare.gov/care-compare/resources/nursing-home/staffing>


#### 3. The app in use

**Live link:** <https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/>

> **Step 1: Compare the two counties**

**What they select:** Sophia sets the minimum contract HPRD to 0.00 and minimum reporting homes to 5, then selects Olmsted County.

**Screenshot 1:** Olmsted County evidence
![Sophia case: olmsted evidence](cases/screenshots/sophia-olmsted-evidence-print.png)

![Sophia case: olmsted labor supply](cases/screenshots/sophia-olmsted-labor-supply-print.png)

![Sophia case: olmsted ranking](cases/screenshots/sophia-olmsted-ranking-print.png)

**What they see:** Olmsted has a score of 96.09 and current contract HPRD of 0.5356, based on eight reporting nursing homes.

> **Step 2: Examine Lauderdale County**

**What they select:** Sophia selects Lauderdale County while keeping the same filters.

**Screenshot 2:** Lauderdale County evidence
![Sophia case: lauderdale evidence](cases/screenshots/sophia-lauderdale-evidence-print.png)

![Sophia case: lauderdale labor supply](cases/screenshots/sophia-lauderdale-labor-supply-print.png)

![Sophia case: lauderdale ranking](cases/screenshots/sophia-lauderdale-ranking-print.png)

**What they see:** Lauderdale has a score of 93.50 and current contract HPRD of 0.5850, based on nine reporting nursing homes.

> **Step 3: Apply the screening threshold**

**What they select:** Sophia raises the minimum current-quarter contract HPRD to 0.55.

**Screenshot 3:** Updated ranked counties
![Sophia case: threshold filters](cases/screenshots/sophia-threshold-filters-print.png)

![Sophia case: threshold labor supply](cases/screenshots/sophia-threshold-labor-supply-print.png)

![Sophia case: threshold ranking](cases/screenshots/sophia-threshold-ranking-print.png)

**What they see:** Lauderdale remains in the eligible ranking, while Olmsted no longer appears.

> **Step 4: Review the shortlist**

**What they select:** Sophia scrolls to her shortlist containing both counties.

**Screenshot 4:** Shortlist and eligibility results
![Sophia case: shortlist eligibility](cases/screenshots/sophia-shortlist-eligibility-print.png)

**What they see:** Olmsted is marked ineligible because its HPRD of 0.5356 is below 0.55. Lauderdale remains eligible.

#### 4. Reading the result for their decision

**Does the number measure what this person cares about?** Partially. Sophia wants to identify counties with potential demand for contract nursing staff. The app measures existing contract staffing hours per resident day (HPRD), which is a useful indicator of contract staffing use but not a direct measure of unmet demand (Kind 3: a stand-in). Olmsted has a higher opportunity score (96.09) than Lauderdale (93.50), but its current HPRD of 0.5356 falls below Sophia's selected threshold of 0.55. Lauderdale meets the threshold at 0.585. This supports prioritizing Lauderdale under her screening rule, but does not prove it has more unfilled staffing positions.

**Who is in the rows, and who is not?** The app uses CMS Payroll-Based Journal (PBJ) data from CY2025Q1 and CY2026Q1. Olmsted has 8 reporting nursing homes and Lauderdale has 9. The app shows 720/720 valid observed facility-days for Olmsted and 810/810 for Lauderdale in each quarter, with no excluded days. However, the PBJ public-use data exclude certain facilities with incomplete or abnormal staffing reports, and do not cover nursing facilities outside the reporting population (Source 1). Therefore, the comparison represents the reporting facilities in the dataset rather than every possible staffing customer.

**What outside the data matters to this decision?** Sophia also needs information about current nursing vacancies, agency contract opportunities, local labor costs, and whether facilities are willing to hire outside staffing agencies. The dashboard includes May 2025 occupational wage and employment estimates, but these are based on broader labor areas rather than individual counties. For example, Olmsted uses the Rochester, MN labor area, while Lauderdale uses the Lower East Mississippi nonmetropolitan area. These estimates cannot establish the exact number of nurses available in either county (Source 2).

**What could they wrongly conclude from it?** Sophia might assume that Olmsted is the better opportunity simply because its overall score is higher. However, it fails her current-quarter HPRD requirement and is marked ineligible in the shortlist. She might also interpret Lauderdale's higher HPRD as proof of greater unmet staffing demand. In reality, the number measures contract staffing already used, not vacancies or future contracts. The dashboard should guide where she investigates first, not determine where the agency should expand without additional research.

**Sources:**
- CMS — Payroll Based Journal Methodology: <https://data.cms.gov/resources/payroll-based-journal-methodology>
- BLS — Occupational Employment and Wage Statistics Concepts: <https://www.bls.gov/opub/hom/oews/concepts.htm>

#### 5. The verdict: prove or break

**Verdict: Prove — the app is useful for Sophia's initial county screening decision.**

Sophia is better off using the Nurse Market Explorer than manually downloading and comparing CMS PBJ data. The app combines county rankings, contract HPRD, reporting-home counts, and labor market information in one place, allowing her to quickly identify potential opportunities and investigate the supporting evidence.

The comparison demonstrates why this is useful. Olmsted has a higher opportunity score of 96.09 than Lauderdale's 93.50, but it fails Sophia's minimum current-quarter contract HPRD requirement of 0.55. When she applies the filter, the app removes Olmsted from the eligible rankings while retaining it in her shortlist with the specific exclusion reason. Lauderdale remains eligible. This helps Sophia avoid choosing a county based only on its overall score.

The app should only be used to **prioritize counties for further research**, not to make final expansion or hiring decisions. Contract HPRD measures existing staffing use rather than unfilled positions, and the labor supply estimates represent broader geographic areas. Sophia still needs to investigate facility vacancies, contract opportunities, and local labor costs before committing resources.

For this initial screening decision, the app provides the relevant available indicators and makes its limitations visible. I would therefore keep the current approach rather than request a change specifically for this case. It helps Sophia narrow her options while leaving the final business decision to further investigation.

### Jordan case: Memo to Jordan: one workforce study for two counties

Start with one coordinated workforce study for Hennepin and Ramsey counties, while keeping facility follow-up separate. Both counties use the same regional employment estimate, so the shortlist does not establish two independent recruiting pools. Check candidate locations, travel preferences and current facility orders before deciding how recruiting should be organized.

#### 1. The person and the decision

Jordan Ellis is a regional recruiting director at a healthcare staffing agency that serves skilled nursing facilities. In November 2026, Jordan must decide whether to commission one shared workforce study for Hennepin and Ramsey counties in Minnesota or assign a separate study to each. Treating the same regional workforce as two independent pools could duplicate research and overstate the staffing resources available to support both territories.

#### 2. Their real situation and alternatives

Jordan needs evidence about whether the agency could recruit for both territories without competing with itself for the same clinicians. [Aya Healthcare's Advisory Solutions](https://www.ayahealthcare.com/advisory-solutions/) describes workforce analysis and resource-pool assessments across facilities and regions. That supports this kind of planning; Jordan and the assignment are fictional. Jordan's alternatives include the agency's candidate records, recruiter conversations about recent placements and travel preferences, or a commissioned workforce assessment.

Jordan could also download CMS staffing files and BLS workforce tables separately. [CMS's PBJ methodology](https://data.cms.gov/resources/payroll-based-journal-methodology-0) describes daily staffing and resident-census data, including agency and contract staffing. [BLS's OEWS overview](https://www.bls.gov/oes/oes_emp.htm) describes annual employer-survey estimates of occupational employment and wages. The app connects these sources, but neither supplies current applicants or open facility orders. The [May 2025 BLS area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm) place both counties in the Minneapolis-St. Paul-Bloomington, MN-WI area, which spans 15 counties. Its employment estimates describe that entire area.

#### 3. The app in use

**Live app:** [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/), checked November 9, 2026 without signing in.

**Selections:** Minnesota (`MN`), minimum current-quarter contract HPRD `0.00`, and minimum reporting homes `5`. The comparison is fixed at PBJ `CY2025Q1 / CY2026Q1`, with May 2025 OEWS. These settings produce 13 eligible Minnesota counties. Jordan selects Ramsey and Hennepin, inspects each county's evidence, adds both to the shortlist, and exports the CSV and source/quality JSON.



![Live app filters: Minnesota, minimum current contract HPRD 0.00, minimum reporting homes 5.](cases/screenshots/jordan-filters-live.png)



**What Jordan sees:** The live detail panels and downloaded CSV agree on the following values. The table uses CSV precision; the detail panels round HPRD to three decimals and scores to one.

| Measure | Hennepin | Ramsey |
|---|---:|---:|
| Contract HPRD, 2025Q1 | 0.048405 | 0.229537 |
| Contract HPRD, 2026Q1 | 0.022192 | 0.149301 |
| Reporting homes, 2025Q1 / 2026Q1 | 54 / 53 | 28 / 28 |
| Score / 100 | 32.04 | 40.13 |
| OEWS area ID | 33460 | 33460 |
| RN employment | 43,600 | 43,600 |
| LPN/LVN employment | 6,300 | 6,300 |
| Nursing-assistant employment | 14,590 | 14,590 |
| Combined area employment | 64,490 | 64,490 |

The next screenshots are cropped directly from the live county panels for readability. Both use the filters above. Each pair shows the county's demand evidence followed by its workforce evidence.

##### Hennepin County: demand and workforce evidence



![Hennepin County live demand evidence: 54 and 53 reporting homes, contract HPRD 0.048 and 0.022, score 32.0. Hennepin live workforce evidence: area 33460, employment 64,490, with RN, LPN and CNA components and a shared-area warning.](cases/screenshots/jordan-hennepin-paired-print.png)

*Hennepin, FIPS 27053: both quarters and the score. Hennepin: the complete regional employment estimate.*



##### Ramsey County: demand and workforce evidence



![Ramsey County live demand evidence: 28 homes in each quarter, contract HPRD 0.230 and 0.149, score 40.1. Ramsey live workforce evidence: the same area 33460 and the same 64,490 employment estimate.](cases/screenshots/jordan-ramsey-paired-print.png)

*Ramsey, FIPS 27123: different county demand. Ramsey: the same regional workforce evidence.*



##### The two-county shortlist

The live shortlist contains both counties, with both marked eligible. Its six displayed columns are county FIPS, county name, state, score, current-filter eligibility and exclusion reasons. It does not show the labor-area ID or name. The CSV includes both, and each county detail warns that shared-area estimates repeat across counties.

![Live shortlist identity and score columns: Ramsey and Hennepin](cases/screenshots/jordan-shortlist-identity-live.png)

![Remaining live shortlist columns: both counties eligible, with no exclusion reasons](cases/screenshots/jordan-shortlist-eligibility-live.png)

The two images show all six columns, split for readability. Row order is Ramsey, then Hennepin.

#### 4. Reading the result for their decision

**Does the number measure what Jordan cares about?** Partly. The 64,490 is the sum of three occupational employment estimates for the whole labor area. It does not count available applicants or clinicians willing to serve both counties. This is the handout's kind 3 problem: a stand-in for the thing Jordan needs. Treating one county row as one distinct workforce adds a kind 1 problem. Summing the two rows gives 128,980; counting area `33460` once for May 2025 gives 64,490 jobs. The county split and recruitable share remain unknown.

**Who is in the rows, and who is not?** Each screening row is a county. PBJ supplies reporting nursing homes' staffing days; the measure divides combined RN, LPN/LVN and CNA contract hours by resident-days. OEWS supplies regional employment across industries, including jobs outside nursing homes. It contains neither candidate records nor home addresses. The live app reports valid/observed days of 4,860/4,860 and 4,770/4,770 for Hennepin, and 2,520/2,520 in both quarters for Ramsey. These 100% ratios describe accepted observed days, not calendar completeness or coverage of every home.

**What outside the data matters?** Sharing a BLS area does not prove clinicians can reach facilities in both counties. Jordan needs candidate locations, acceptable commute times, shift preferences, credentials, availability and current orders. A coordinated study can investigate those questions once across the region, then split recruiting work if the evidence supports it.

**What could Jordan wrongly conclude?** Two eligible counties do not establish two separate workforces. Ramsey's higher score also does not mean it has a larger workforce estimate: both counties have identical supply inputs. Their county contract use differs and fell between the quarters. Purchased hours do not measure unfilled orders, and different reporting-home counts mean the comparison is not a fixed panel of facilities.

**Check run:** I recalculated both quarterly HPRDs from the live export's hours and resident-days, checked the score formula, and compared the underlying values with the saved local county data. The live source/quality JSON confirms full-data mode, the selected filters and a 2,792-county scoring reference. The saved CSV was exported at 23:39 UTC on November 9, 2026.

```text
Ramsey: both HPRD calculations match; score 40.13; eligible
Hennepin: both HPRD calculations match; score 32.04; eligible
Two county rows; one distinct area/year: 33460 / 2025
County-row employment sum: 128,980; area counted once: 64,490
```

The runnable check, `check-jordan-live.py`, uses the saved live CSV and its metadata. Its central workforce check is reproduced below, so the calculation can be followed without opening another file:

```python
import csv
with open("jordan-live-shortlist.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
areas = {(r["area_id"], r["labor_year"]):
         float(r["area_employment"]) for r in rows}
print(sum(float(r["area_employment"]) for r in rows))
print(sum(areas.values()))
# Output: 128980.0, then 64490.0
```

This verifies the calculations and agreement between the saved versions; it does not independently validate CMS submissions or BLS survey estimates.

#### 5. The verdict: prove or break

Jordan is better off with the app for initial screening than joining the public files manually. It connects county contract use with regional workforce context and makes the shared geography available in the detail panels. Start with one coordinated workforce study, keep facility follow-up separate, and use candidate and travel evidence to decide how recruiting should be organized.

The app must not be used to claim that 64,490 clinicians are available, allocate that estimate between the counties, or justify staffing commitments. Its existing detail warning helps, but the shortlist omits the shared geography at the point where Jordan reviews the two territories together. The following change would help anyone shortlisting multiple counties while preserving each county's demand, score and eligibility.

##### Change request: show shared workforce areas in the shortlist

**CR-11 (open; medium priority):** Add the OEWS area ID and name to the shortlist and flag counties sharing the same area and labor year. For Hennepin and Ramsey, show two counties and one distinct labor area. Keep county demand, scores and eligibility separate. Any area employment summary should count the 64,490 estimate once and explain that it does not count available applicants. Counties in different areas should remain separate. This makes the existing shared-area warning useful when Jordan reviews several territories together.

### Priya case: Mingo county-versus-facility decision

Source: [Priya's submitted PDF](cases/priya-mingo-final.pdf), uploaded by Deven Iyer in `d0954ef`. The three unaltered pages follow. The missing script, selection-visible capture and attribution qualification above remain unresolved; this inclusion does not certify those items.

![Priya submitted case page 1](cases/screenshots/priya-submitted-page-1.png)

*Priya case, original submitted page 1 of 3. See the linked original PDF for clickable source links.*

![Priya submitted case page 2](cases/screenshots/priya-submitted-page-2.png)

*Priya case, original submitted page 2 of 3. See the linked original PDF for clickable source links.*

![Priya submitted case page 3](cases/screenshots/priya-submitted-page-3.png)

*Priya case, original submitted page 3 of 3. See the linked original PDF for clickable source links.*

## 3. Numbers

### Definitions and correctness targets

A raw PBJ row represents one facility on one day; accepted daily measures use positive finite resident census and nonnegative finite contract-hour fields. For each county/quarter, H is summed RN + LPN + CNA contract hours; R is summed resident-days; D = H/R; N counts providers with at least one accepted day. U counts observed facility-days before measure exclusions, V counts accepted days, and V/U is observation retention, not population completeness. Delta is current minus prior D; persistent demand is min(prior D, current D). Definitions and exclusions: `src/data.py`, `src/metrics.py`, the CMS source in Section 1.

OEWS employment and jobs-per-thousand remain complete area estimates for RN/LPN/CNA, not allocated county headcounts. Supply density is the sum of the three jobs-per-thousand values. Fixed-reference percentiles use ascending average ranks, P = 100 × (average rank − 1)/(n − 1), with singleton P = 50. Score = sqrt(P(persistent demand) × P(supply density)); unavailable required inputs produce no score. Reference formation precedes user filters; wages are not score inputs. Correctness means agreement with these definitions and expected fixture or independently computed values, not evidence that score predicts recruitment success. See `src/scoring.py` and `one-shot-prompt.md`.

### Check identity: saved evidence versus active publication

Checked November 9, 2026: the active bundle is `c216bf610f7e60916137db6a0ce49f63a3224bd6480e09e7c93a15fa940a525d`. The pointer's expected manifest digest, runtime code/configuration, artifact hashes, all four upstream current pointers/manifests/artifacts, the source-inventory digest and all six original input file hashes match. The saved independent raw-audit run key matches the PBJ upstream ID. This is fresh identity/integrity verification of saved evidence; the expensive independent raw audit was **not rerun**. Portable copies retain the reports under `evidence/mvp/` so the claims are not left only in ignored local data.

Evidence: [publication-match.json](evidence/mvp/publication-match.json), [raw acceptance](evidence/mvp/raw-pbj-acceptance.json), [county SQL acceptance](evidence/mvp/county-sql-acceptance.json), deployment manifest and `src/check_pbj.py`. Hash linkage protects against stale/mixed artifacts; it is not a guarantee that original reported hours are true, or a signed publisher attestation.

### A. Independent original-CSV ingestion/allocation check — saved, matched

`src/check_pbj.py` uses Python CSV parsing and disk SQLite duplicate tracking rather than reusing the production normalization SQL/helpers. It independently checks dates/IDs/geography, exclusion stages, counts, county allocation, provider-day uniqueness, moves, and schemas against the prepared PBJ output. Saved result:

| Period | Raw rows | Accepted days | Census exclusions | Exact duplicates | Result |
|---|---:|---:|---:|---:|---|
| CY2025Q1 | 1,309,590 | 1,308,808 | 782 | 0 | Passed |
| CY2026Q1 | 1,303,830 | 1,303,639 | 191 | 0 | Passed |

The report checks 29,038 provider/county/quarter allocations across all observed counties (2,837 county allocations in CY2025Q1; 2,832 in CY2026Q1). It checks ingestion, retention and allocation; it does **not** independently reconstruct every county's total hours, resident-days or score from original CSVs. Source reporting omissions, missingness meanings, BLS estimation uncertainty and current market conditions are outside this check. Re-run explicitly with `uv run python -m src.check_pbj --config config.yaml` in the full private preparation checkout when sources/rules change, not as a new claim that it ran during this documentation task.

### B. Independent direct SQL aggregation — prepared inputs

`src/metrics.py` saves direct SQL sums from accepted daily Parquet rows for three actual counties, separately from its facility-to-county aggregation. Both periods are covered; all saved H/R/D/N comparisons have maximum absolute difference 0.0. These are independent aggregation routes using **prepared daily input**, not original-source independence.

| County / FIPS | Period | H contract hours | R resident-days | D HPRD | N homes |
|---|---|---:|---:|---:|---:|
| Autauga, AL / 01001 | CY2025Q1 | 0 | 13,906 | 0 | 1 |
| Autauga, AL / 01001 | CY2026Q1 | 0 | 13,812 | 0 | 1 |
| Baldwin, AL / 01003 | CY2025Q1 | 0 | 50,861 | 0 | 7 |
| Baldwin, AL / 01003 | CY2026Q1 | 0 | 49,404 | 0 | 7 |
| Barbour, AL / 01005 | CY2025Q1 | 0 | 14,660 | 0 | 1 |
| Barbour, AL / 01005 | CY2026Q1 | 308 | 14,493 | 0.0212516387221 | 1 |

Displayed D above is shortened; the saved report retains precision. Limitation: these counties contain mostly zero contract hours, with only one positive county-quarter, so the check is not broad evidence for all positive markets. The hand fixture in `tests/test_piece5.py` adds a ratio-of-sums example: H=14, R=40, D=.35, N=2; it rejects an incorrect unweighted mean of .30. It also covers exclusions, entirely excluded providers and absent quarters.

### C. Hand-calculated scoring expectations — synthetic cases

The team added `tests/test_screening_calculations.py` in commit `f32c10c`. One test checks unequal quarterly rates in both directions: (.25, .75) and (.75, .25) must both yield persistent demand .25. Another checks four synthetic counties, each with an area and three available occupational inputs:

| Fixture FIPS | Supply sum | Demand percentile | Supply percentile | Expected score |
|---|---:|---:|---:|---|
| 01001 | 3 | 0 | 0 | 0 |
| 01003 | 12 | 100/3 | 100 | 100/sqrt(3) |
| 01005 | 6 | 200/3 | 100/3 | 100*sqrt(2)/3 |
| 01007 | 9 | 100 | 200/3 | 100*sqrt(2/3) |

These FIPS identify fixtures here, not observed county estimates. Expected values come from a hand calculation; the test compares production results to those values within stated tolerances. Synthetic fixtures isolate arithmetic and wiring errors; they do not independently validate every national score or the desirability of the chosen weights. Both tests are included in the current full-suite result in Section 4.

### D. Prepared-export consistency and original-workbook precision — Napa

Section 2 includes the full Napa calculation code/output. The facility export sums to 17,175.46 hours / 43,544 resident-days and 22,744.63 / 44,362; the resulting HPRDs agree with live display rounding, with six providers per quarter. Provider 555095 accounts for 71.1% and 77.9% of contract hours. This is an independent recomputation of sums from the app's **prepared export**, establishing internal consistency rather than an independent raw PBJ reconstruction.

Separately, direct inspection of the original May 2025 BLS workbook gives occupational densities 20.648 + 3.549 + 5.966 = 30.163, displayed as 30.16. Adding rounded display components yields 30.17. `*` denotes an unavailable wage estimate, without identifying why. These checks explain display precision and missingness, not recruit availability. The retained source rows, exact script and input CSV are in the completed Alex evidence; original BLS downloads remain excluded from the repository ZIP.

### E. Paired live-export consistency — Hennepin and Ramsey

Michael's [CSV](cases/evidence/jordan-live-shortlist.csv), [companion JSON](cases/evidence/jordan-live-metadata.json) and [check script](cases/check-jordan-live.py) were uploaded together. Rerunning the default script in this integration pass succeeds. Export timestamp: November 9, 2026, 23:39:20 UTC. Both HPRDs recompute from hours/resident-days for CY2025Q1 and CY2026Q1, both counties are eligible, and scores are 32.04 (Hennepin) and 40.13 (Ramsey). Valid/observed days are 4,860/4,860 and 4,770/4,770 for Hennepin, and 2,520/2,520 in both quarters for Ramsey.

The two rows share area/year `33460 / 2025`: summing repeated area employment gives 128,980; deduplicating the area gives 64,490. The CSV SHA-256 is `dc433aa0b014d2d2e09ac633ca5b35a3eb75be48d8dbac10b5062abf0204c50d`, matching the metadata. This checks saved prepared exports, arithmetic, metadata parity and shared geography; it is not an independent reconstruction of raw CMS or BLS estimates. The case reports comparing local prepared values; this pass reran only the default saved-export check, not its optional local-data mode. Priya's claimed `mingo_check.py` run cannot be reproduced because that file was not uploaded.

### Remaining numerical limits

The checks above cover the principal definitions through complementary scopes, not a single independent reconstruction of every metric for every county. No published external county total benchmark or independent real-data reconstruction of the national percentile score has been established. CMS reporting omissions, zero-versus-gap ambiguity, the unresolved geographic code 15010, BLS area sharing and unavailable estimates remain source limits. Coverage concentration can be hidden by a high county V/U; see open CR-06. Do not convert these arithmetic checks into a claim of complete reporting or current feasibility.

## 4. Tests

### Current suite — run once

On November 9, 2026, in the team repository on `mvp/integration-20261103`, before documentation-only edits:

```text
uv run --no-sync python -m pytest -q
129 passed in 11.09s
```

Exit code 0. Evidence: [test-run.txt](evidence/mvp/test-run.txt). This was one current full-suite run, not the older 112-test count in historical handoff reports. Documentation/PDF edits do not modify application code, configuration, dependencies or data. No claim is made that real browser download completion is covered by pytest.

### What the tests protect

| Protection | Concrete evidence | Practical limit |
|---|---|---|
| Source schemas, dates/identities, duplicate and invalid rows; source markers and geography | `tests/test_piece1.py` through `test_piece4.py`; matched raw audit report | Cannot establish truth/completeness of provider reporting |
| Ratio-of-sums, retention coverage, missing/zero cases and period changes | `tests/test_piece5.py`; saved county SQL report | Prepared-input checks share normalization assumptions |
| Percentile ties/singletons, fixed reference, unequal-quarter persistence and connected score calculation | `test_piece6.py`, `test_screening_calculations.py` | Fixture expectations are not evidence of predictive validity |
| Inclusive thresholds, both-quarter home counts, unchanged scores, empty/reset and linked selection identities | `test_piece7.py`, `test_piece8.py` | Browser appearance, keyboard operation and event behavior still need live checks |
| Detail/facility reconciliation, unavailable values, session isolation and shortlist actions | `test_piece9.py`, `test_piece10.py`, `test_piece11.py` | No current client demand or recruit evidence |
| Every typed CSV field, nulls/IDs/lists, metadata parity, eligibility and privacy | `test_piece10.py`; `src/provenance.py` | Successful payload generation/read-back is not a completed browser download |
| Portable runtime, tamper/stale-code/config rejection, clean-copy AppTest and privacy projection | `test_deployment.py` | Local clean-copy acceptance is not anonymous public-host acceptance |
| Full readable failed thresholds for retained shortlisted counties | `test_shortlist_explanations.py` | Previously unselected excluded counties remain CR-09; browser acceptance pending |

### Demonstrated additions and baseline limits

Git history identifies `f32c10c` as the two hand-calculated scoring regression additions and `3cc68db` as portable deployment/integrity and readable-shortlist regression work. These extend the earlier committed team build documented in `PIECE12.md` and address concrete arithmetic, portability and interpretability gaps. The raw checker, real-data reconciliations, fixture boundaries, typed exports and AppTest integration are also present in the team's implemented build. **MISSING:** a separately preserved professor starting-build snapshot or explicit feature/test comparison. We can substantiate these repository additions, but cannot claim a complete measured delta from an unavailable starting build. Historical reports are retained as historical evidence, not silently updated to imply new executions.

### Remaining browser and delivery checks

- **PARTIAL — anonymous public access:** Jordan’s case reports live use without signing in; an explicit saved private-window acceptance record is still needed. Keep access working through December 16.
- **MISSING — integrated selection/keyboard acceptance:** select the same county through map/scatter/table, confirm matching detail/highlight, and exercise keyboard-only table selection.
- **EVIDENCED for Jordan's scenario — paired downloads:** the saved live shortlist CSV and companion JSON are present and the default check passes. This closes the previous blanket “no paired files” gap. It does not establish every browser/export boundary, keyboard path or performance check. The planned Napa demo download remains a separate recording action, not an action performed in this integration pass.
- `PIECE12.md` records an earlier browser-security rejection and no-retry instruction. This pass did not repeat or bypass that action; inspecting teammate-provided files does not retry it.
- Browser network/paint latency and cold complete-preparation memory remain unmeasured. Historical server-side timings in `PIECE12.md` exclude those costs; no new benchmark is claimed.
- **MISSING — finished Maya case and assets, Sophia individual PDF, Priya reproduction/capture assets, roster/attribution confirmation, video recording/upload and actual video URL.** See Section 2 and the criterion-by-criterion [MVP review](mvp-review.md). Do not create the submission ZIP before missing cases and the video link are included and the final PDF is rechecked.
