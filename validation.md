# Nurse Market Explorer — MVP validation

**SUBMISSION CANDIDATE — demo URL supplied; signed-out playback, demo-format compliance, roster completeness and remaining acceptance checks are unresolved.**

Nurse Market Explorer helps a staffing-agency account manager choose counties for recruiting research and client calls. Choosing a market on historical contract use alone can overlook recruiting constraints; occupational employment alone does not establish current facility interest. The app combines county nursing-home staffing evidence with area occupational estimates to make an investigation shortlist reviewable. It does not predict recruits, commercial returns or branch feasibility. Project intent: [vision](00-vision.md) and [one-shot requirements](one-shot-prompt.md).

[Live app](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/) · deployed branch `mvp/integration-20261103` / `app.py`, confirmed through the host management panel. Sources: CMS PBJ CY2025Q1/CY2026Q1, BLS OEWS May 2025 and county geography; full prepared national release, not a sample. The active bundle and saved-check linkage are recorded in [publication-match.json](evidence/mvp/publication-match.json). Observations are dated November 9, 2026; deployment identity beyond the branch and locally checked publication is not a claim that a running host commit hash was exposed.

The cases below cover five distinct decisions. The team has completed Sophia’s source correction/PDF and Maya’s analytical interpretation/verdict, and reconstructed the missing Mingo and Los Angeles calculations. Original submissions remain unchanged and substantive additions are labelled. The four supplied Maya live screenshots have now been reviewed and integrated. The supplied WV-only Mingo filter image is now reviewed and included; its selection differs from the original PDF’s all-states description. This pass reviewed supplied images without claiming new browser interactions. See Section 2 and the [evidence log](cases/evidence/team-case-additions.md).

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

### Coverage, provenance and actual remaining evidence

Both advertised remote branches, `main` and `mvp/integration-20261103`, were fetched and searched. The live host is configured for the integration branch / `app.py`; this pass changes documentation and supporting case calculations only. Original Sophia Markdown, Maya working draft and Priya PDF are preserved unchanged. Additions here concern the team MVP, not individual Brightspace submissions.

| Contributor / case | Evidence included | Status and exact remaining issue |
|---|---|---|
| Grant Woolf — Alex Rivera | [Final memo](cases/alex-rivera-napa-feasibility-final.md), [PDF](cases/case-alex-rivera-napa-feasibility.pdf), four actual screenshot crops, facility CSV and check | Complete existing evidence; constructed bounded Napa research gate |
| Yanfei (Helen) Li — Sophia Chen | [Team-corrected final](cases/sophia-chen-county-prioritization-final.md), [new PDF](cases/case-sophia-chen-county-prioritization.pdf), ten existing live images/print crops; original submission preserved | Five sections/PDF complete; geography now cites BLS Source 3. Helen’s decision/verdict retained; source-scope corrections labelled |
| Michael Duffy — Jordan Ellis | [Final memo](cases/jordan-final.md), [PDF](cases/jordan-final.pdf), seven live images, paired live CSV/JSON, script/output | Existing complete case: one coordinated study for two counties sharing a workforce area; no new claims of browser acceptance |
| Lorraine Wangsawidjaja — Maya Patel, team completion | [Team final memo](cases/maya-sales-final.md), [updated team PDF](cases/case-maya-sales-team.pdf), four supplied live screenshots/print crops, reconstructed code, 726-row CSV, source record/output | Five sections and four supplied live captures now included and checked. No personal verdict attributed to Lorraine |
| Deven Iyer — Priya Nair | [Original PDF](cases/priya-mingo-final.pdf), its actual embedded image and [team addendum](cases/priya-mingo-team-addendum.md); reconstructed script/CSV/source record/output | Original numerical provider/day claim supported by prepared data. WV-only filter capture reviewed; [updated team PDF](cases/case-priya-mingo-team.pdf) includes the original and addendum. Priya’s authorship confirmed by the user; repository-roster completeness remains unverified |

**Ownership confirmed:** the user supplied the five case-owner mappings above and explicitly confirmed Deven Iyer as Priya’s case author. The [confirmation record](cases/evidence/case-ownership-confirmation.md) distinguishes original submissions from team-authored completions, addenda and reconstructed checks. No explicit named team-membership roster was found on either remote branch. Contributor history is consistent with these five owners, but does not independently establish that the membership list is exhaustive; roster completeness remains unverified.

Alex covers missing compensation; Sophia compares threshold eligibility with rank; Jordan addresses shared-area double counting; Priya distinguishes a one-home lead from a county market; Maya distinguishes facility volume, intensity and current sales interest. These are separate decisions, including difficult cases. They do not establish interviews, current vacancies or commercial viability.

**Substantive team additions:** Sophia’s geography reference is corrected from Care Compare to BLS area definitions. Unsupported generic actual-hours/publication-exclusion phrasing is replaced with paid-service definitions and retained-day limits. Maya’s scenario rule, interpretation and verdict are explicitly team analysis. Mingo and Los Angeles scripts reconstruct missing checks from the checked prepared publication, not from raw CMS files and not from new live downloads. See [team-case-additions.md](cases/evidence/team-case-additions.md) for source-access results, methods and provenance.

**Case screenshot gaps now closed:** the supplied Mingo image shows WV only, HPRD minimum 0.00, a one-home minimum, the warning and selected county 54059. This verifies a WV-only team walkthrough, not the original PDF’s all-states claim. Maya’s four supplied images remain reviewed and included. The screenshot additions do not establish authorship; the user’s separate confirmation now closes Priya’s authorship gap. Repository-roster completeness and general browser acceptance remain unverified.

The cases below retain existing judgments or identify team changes explicitly. Heading levels, relative links and print presentation are adjusted for embedding. Priya’s original three pages remain reproduced directly; her addendum follows. No missing interview, action, source support or original execution is invented.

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




### Sophia Chen — prioritize Lauderdale under the chosen demand screen

**Team MVP edition.** Helen's original [submission](cases/sophia-chen-county-prioritization.md) is preserved. This edition corrects source labels and unsupported source phrasing, makes links clickable, and uses print crops from the existing live screenshots. Her screening decision and verdict are retained. This team addition does not replace an individual Brightspace submission.

#### 1. The person and the decision

Sophia Chen is a market research analyst at a healthcare staffing agency that supplies nurses to skilled nursing facilities. Each month, she identifies counties where her agency should investigate potential staffing opportunities. In November 2026, she must decide whether to prioritize Olmsted County, Minnesota, or Lauderdale County, Mississippi, for further market research. Choosing poorly could waste her team's limited research time on a market that does not meet the agency's staffing-demand criteria.


#### 2. Their real situation and alternatives

As a market research analyst at a healthcare staffing agency, Sophia needs to identify counties where nursing homes may have unmet staffing needs and where her agency could find potential clients. CMS describes paid nursing hours by facility and day and a daily census in PBJ. Sophia can compare contract hours per resident-day, but these are historical services, not unfilled staffing orders (Source 1). Lower HPRD alone therefore does not establish that a home wants temporary staff. This is a team clarification of the measure, not a CMS finding about Sophia’s prospects.

Without the team's app, Sophia could download and analyze CMS PBJ data herself or use Medicare Care Compare to review individual nursing homes' staffing information (Source 2). These alternatives provide useful information but require additional work to compare counties and identify potential opportunities. Beyond staffing levels, Sophia would also need to consider local nurse availability, labor costs, and whether facilities are actually willing to contract with staffing agencies. These factors are important for deciding which county to pursue but cannot be determined from HPRD alone.

**Sources:**

- **Source 1:** CMS, [Staffing Data Submission Payroll Based Journal](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission). The public-use-file paragraph describes paid nursing hours by day/facility and MDS-derived daily census. [PBJ Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1 and 2.2, supports reporting scope, agency/contract staff and paid-service exclusions. Opened for this team review; these definitions do not validate the observations.

- **Source 2:** Medicare.gov, [Staffing for Nursing Homes](https://www.medicare.gov/care-compare/resources/nursing-home/staffing/). Official comparison alternative. The research tool returned no readable page text, so this edition makes no turnover-specific claim from it.

- **Source 3:** BLS, [May 2025 Metropolitan and Nonmetropolitan Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), Rochester, MN and Lower East Mississippi entries. These list Olmsted and Lauderdale within broader areas. [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm) defines employment as occupational jobs, not available recruits. Both opened for this review.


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

**Who is in the rows, and who is not?** The app uses CMS Payroll-Based Journal (PBJ) data from CY2025Q1 and CY2026Q1. Olmsted has 8 reporting nursing homes and Lauderdale has 9. The app shows 720/720 valid observed facility-days for Olmsted and 810/810 for Lauderdale in each quarter, with no excluded days. These counters describe accepted observed days. The app excludes invalid required daily values before aggregation (`src/data.py`, `src/metrics.py`); they do not show every facility or day absent from the source. CMS defines the PBJ reporting scope (Source 1). The comparison therefore represents the retained reporting observations, rather than every possible staffing customer. This team correction avoids attributing an unverified publication-exclusion claim to CMS.

**What outside the data matters to this decision?** Sophia also needs information about current nursing vacancies, agency contract opportunities, local labor costs, and whether facilities are willing to hire outside staffing agencies. The dashboard includes May 2025 occupational wage and employment estimates, but these are based on broader labor areas rather than individual counties. For example, Olmsted uses the Rochester, MN labor area, while Lauderdale uses the Lower East Mississippi nonmetropolitan area. These estimates cannot establish the exact number of nurses available in either county (Source 3).

**What could they wrongly conclude from it?** Sophia might assume that Olmsted is the better opportunity simply because its overall score is higher. However, it fails her current-quarter HPRD requirement and is marked ineligible in the shortlist. She might also interpret Lauderdale's higher HPRD as proof of greater unmet staffing demand. In reality, the number measures contract staffing already used, not vacancies or future contracts. The dashboard should guide where she investigates first, not determine where the agency should expand without additional research.

**Sources:**
- Measure and reporting scope: Source 1 above.
- Labor geography and occupational jobs: Source 3 above; Care Compare (Source 2) is not the source for area definitions.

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

Source: [Deven Iyer’s original Priya case](cases/priya-mingo-final.pdf), uploaded in `d0954ef`; authorship explicitly confirmed by the project user. The three unaltered pages follow. The original script is absent; the team reconstruction, supplied WV-only capture and remaining roster-verification limits are addressed after the original pages. The [team PDF](cases/case-priya-mingo-team.pdf) preserves these original pages and appends the updated evidence.

![Priya submitted case page 1](cases/screenshots/priya-submitted-page-1.png)

*Priya case, original submitted page 1 of 3. See the linked original PDF for clickable source links.*

![Priya submitted case page 2](cases/screenshots/priya-submitted-page-2.png)

*Priya case, original submitted page 2 of 3. See the linked original PDF for clickable source links.*

![Priya submitted case page 3](cases/screenshots/priya-submitted-page-3.png)

*Priya case, original submitted page 3 of 3. See the linked original PDF for clickable source links.*


### Priya/Mingo — team evidence addendum

**Priya’s original case — Deven Iyer, confirmed by the user.** His [original PDF](cases/priya-mingo-final.pdf) remains unchanged. This addendum, reconstructed checks and derived evidence are team-authored, not Deven’s original work or a revision to his individual Brightspace submission. See [case ownership and roster check](cases/evidence/case-ownership-confirmation.md).

**Exactly what the original check claims:** page 3 says running `uv run python mingo_check.py` confirmed one facility-quarter row for CY2025Q1 and one for CY2026Q1, each with 90 valid days. The paragraph identifies provider 515069 alone. Its surrounding text also reports the two H/R ratios and a shared Southern West Virginia area. No such script is present on either fetched remote branch, in the reachable history matching Mingo filenames, or in the available project files.

**Reconstruction, not recovery:** the team wrote [cases/mingo_check.py](cases/mingo_check.py), using [prepared_case_evidence.py](cases/prepared_case_evidence.py). From the repository root:

```text
uv run python cases/mingo_check.py
```

The script reads the committed active publication, checks manifest/artifact/code/config hashes and unique provider/county/quarter keys, then independently sums prepared rows and compares them with the prepared county row. It imports no production aggregation or scoring functions. Actual result:

| Period | Provider | Rows / homes | Hours / resident-days | Recomputed HPRD | Valid / observed |
|---|---|---:|---|---:|---|
| CY2025Q1 | 515069 | 1 / 1 | 16,265.25 / 6,640 | 2.449585843373 | 90 / 90 |
| CY2026Q1 | 515069 | 1 / 1 | 18,763.73 / 6,959 | 2.696325621497 | 90 / 90 |

The claimed provider/row/day facts and displayed rounding are supported by the prepared release. The five-home count component fails in both quarters; a one-home setting passes that component only. Area `5400001`, year 2025, repeats across 12 county rows. Supporting [CSV](cases/evidence/priya-mingo-team-facilities.csv), [source/hash record](cases/evidence/priya-mingo-team-source-record.json) and [executed output](cases/evidence/priya-mingo-team-check-output.txt) are team-derived files, not live downloads. This check cannot attest that the original claimed script ran, verify raw CMS submissions, prove complete reporting, or establish current facility interest.

**Source checks:** [CMS PBJ Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1 and 2.2, supports payroll/auditable records, agency/contract coverage and paid-service hours. [BLS Technical Notes, May 2025](https://www.bls.gov/oes/2025/may/oes_tec.htm), “Scope of the survey,” supports employer-based employment/wage estimates. [May 2025 BLS area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), Southern West Virginia, lists Mingo within the broader area. The original CMS methodology link returns a JavaScript-only shell in the research tool; the readable CMS manual substantiates the definition instead. None of these sources counts available local recruits.

**Supplied live filter evidence, now reviewed:** the image below shows **WV only**, minimum current-quarter HPRD **0.00**, minimum reporting homes **1**, the below-five-home warning, and **Mingo, WV · 54059**. Both quarters show one reporting home, HPRD **2.450 / 2.696**, and 90/90 valid/observed days with zero excluded days. Visible hours and resident-days also match the reconstructed table above. This is supplied live evidence, not a browser interaction performed by this agent; the capture timestamp is not independently established.

![WV filters, sparse-reporting warning and Mingo quarterly evidence](cases/screenshots/priya-mingo-filters-live-print.png)

*Figure P1. WV only; HPRD minimum 0.00; one-home minimum and sparse-reporting warning. Mingo 54059 shows one reporting home in CY2025Q1 and CY2026Q1, HPRD 2.450 and 2.696, H/R 16,265.25 / 6,640 and 18,763.73 / 6,959, and 90/90 valid/observed days in each quarter. Sidebar and county-panel pixels are arranged from the same [unaltered original](cases/screenshots/priya-mingo-filters-live.png); the blank chart area is omitted. No chart-linking or general acceptance check is inferred.*

**Selection qualification:** the original submitted PDF describes all states. This new capture verifies a **WV-only team walkthrough**, not that earlier all-states observation. It closes the missing visible-filter evidence for this case while retaining that distinction. The original PDF and [its extracted county image](cases/screenshots/priya-mingo-submitted-evidence.png) remain unchanged. That older image uses possible full-quarter coverage labels; this new image shows the current valid/observed-day wording. Both are 90/90 for Mingo, but their definitions should not be conflated. [The capture review](cases/evidence/priya-mingo-live-capture-review.json) records visible values, comparison results, original-image hash and crop coordinates.

**Verdict scope:** retain the five-home county gate; a facility call remains proposed follow-up. Neither present demand nor the original all-states walkthrough/script execution is established. Priya’s authorship is user-confirmed; roster completeness remains unverified.

### Maya Patel — verify Los Angeles facility leads before making sales calls

**Team recommendation:** use current-quarter total contract hours to order identity and account checks, starting with provider 056195, followed by 056188 and 056488. Treat 555839 as a separate high-intensity lead. Do not treat this as a verified list of buyers or call unverified contact details.

**Provenance and status:** this is a team MVP completion of the uploaded [Maya working draft](cases/maya-sales.md), which remains unchanged. Interpretation, the contact-preparation rule, verdict and reconstructed calculations below are team additions, not Lorraine's personal conclusions. The rule is a scenario assumption, not a validated sales standard. The four supplied live screenshots have now been inspected and integrated; their visible county/provider values match the prepared-data checks. This pass inspected supplied images and did not automate the browser. It does not replace any individual Brightspace submission.

#### 1. The person and the decision

Maya Patel is a constructed sales manager at a healthcare staffing agency serving skilled nursing facilities in Los Angeles County. At a November 2026 territory review, she must decide which facility leads to investigate first before possible agency-staffing calls. A poor order wastes prospecting time and can overlook a useful lead. The original draft supplied the role and within-county decision; the persona, territory and timing remain scenario assumptions.

The team completion assumes Maya first wants to investigate homes with the largest observed volume of purchased contract nursing services. She will verify identity, existing account status and the right contact before calling. Present orders and ability to serve a facility can override this historical ordering. No contacts, interviews or sales activity are claimed to have occurred.

#### 2. Their real situation and alternatives

An analogous healthcare recruitment account manager role includes researching accounts, identifying staffing and hiring needs, facility outreach and recording engagements. The posting also names Salesforce and other tracking platforms [1]. This supports combining historical research with current account information; it does not validate this scenario's rule or establish Maya's employer practice.

CMS PBJ describes reported paid staffing services, including agency/contract staff, with daily census [2–3]. It can show that a reporting home used contract labor. It cannot reveal whether the home has an open order, welcomes a new agency, or offers feasible terms. OEWS counts occupational jobs across covered employers and broader labor areas [4]; it supplies no facility sales pipeline.

Maya could aggregate CMS files herself, inspect official facility information, use an authorized CRM to avoid duplicate outreach, and ask facilities about present needs. Direct data inspection offers original fields and footnotes; the app reduces the joining and aggregation work. CRM and facility conversations could change the order by revealing an existing agreement or no present interest. Those alternatives have not been carried out in this case. Names, current contacts, buying authority, approved-vendor access, candidate availability and commercial terms remain unknown.

**Verified sources and specific support:** opened for this team review on November 9, 2026 (local date).

1. **New York City Small Business Services**, [Recruitment Account Manager – Healthcare Workforce1](https://www.nyc.gov/assets/sbs/downloads/pdf/about/careers/Recruitment%20Account%20Manager.pdf), issued October 22, 2020, pp. 1–2. Supporting excerpt: “Conduct outreach to healthcare facilities by utilizing cold calling, blitzing and email”. The surrounding duties cover account research and engagements; page 2 lists tracking platforms. This is an analogous public posting, not a survey of agency sales practice.
2. **CMS**, [Staffing Data Submission Payroll Based Journal](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission), public-use-file paragraph. Supporting excerpt: “the hours nursing staff are paid to work each day, for each facility.” It also describes daily MDS-derived census. This supports the historical paid-service interpretation, not unfilled orders.
3. **CMS**, [PBJ Long-Term Care Facility Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1–1.2 and 2.2(c)–(d). Reporting includes agency/contract staff based on payroll/auditable data; hours concern paid services, with meal-time exclusions. This current definition does not independently validate earlier-period submissions.
4. **BLS**, [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), “Key concepts and definitions.” Supporting excerpt: “Employment represents the estimated number of full- and part-time jobs in an occupation.” These are jobs already held across covered industries, not available candidates or account demand.

Further source-access and correction notes are in [the team evidence log](cases/evidence/team-case-additions.md).

#### 3. The app in use

**Live app:** [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/).

**Supplied live evidence, now reviewed:** the default view shows FULL data, PBJ CY2025Q1/CY2026Q1, OEWS May 2025, a multi-state selection, HPRD minimum 0.00 and five homes. The Los Angeles view shows California only with the same thresholds and selected county `06037`. The provider-table captures show both quarterly rows for 056195 and 555839. The state-chip list in the default image is only partly visible, so the image alone does not enumerate every selected state. The images were supplied by the user in `screenshots/maya-live-screenshots.zip`; originals are retained. No new browser interaction or capture by this agent is claimed.

**County evidence:** the supplied live county screenshot agrees with these prepared totals and counters; HPRD is displayed as 0.099 and 0.071. The higher-precision ratios below are reconstructed from the prepared publication. The facility CSV remains team-derived, not a browser download.

| Measure | CY2025Q1 | CY2026Q1 |
|---|---:|---:|
| Contract hours | 293,278.06 | 208,456.77 |
| Resident-days | 2,957,140 | 2,953,193 |
| Recomputed contract HPRD | 0.099176251378 | 0.070586910507 |
| Reporting homes | 363 | 363 |
| Valid / observed facility-days | 32,565 / 32,670 | 32,670 / 32,670 |
| Excluded days | 105 | 0 |

The county score cannot distinguish homes within that county. The provider-quarter table supplies hours and resident-days; facility HPRD below is derived by the team check, not a displayed facility-table column.

| Provider | CY2026Q1 hours | Resident-days | Derived HPRD | Hours rank | HPRD rank |
|---|---:|---:|---:|---:|---:|
| 056195 | 11,693.00 | 11,989 | 0.975311 | 1 | 2 |
| 056188 | 9,027.64 | 13,397 | 0.673855 | 2 | 8 |
| 056488 | 7,934.56 | 22,233 | 0.356882 | 3 | 32 |
| 555839 | 5,234.50 | 4,897 | 1.068920 | 10 | 1 |

Ranks cover all 363 providers with valid days in the current quarter. These four each have 90 valid / 90 observed days. The two focal providers also have 90/90 in the earlier quarter, no recorded movement and no facility-level quality flags. That is not proof of complete source reporting or present opportunity.

**Reviewed live screenshots.** Print figures crop and arrange actual pixels from the four supplied images; originals and their uploaded ZIP remain unchanged. The provider screenshots corroborate the two named providers, not the complete ranking. Movement/quality-flag claims above remain supported by the prepared check; their column headers are not fully visible in these captures.

![Maya live default controls and source labels](cases/screenshots/maya-live-defaults-print.png)

*Figure M1. Default-state view: HPRD minimum 0.00, five reporting homes, FULL data and both PBJ quarters / OEWS May 2025. No county is selected. The state list is partly visible. Sidebar, source-label and empty-detail regions are arranged from one original screenshot.*

![California filters and Los Angeles county totals](cases/screenshots/maya-la-filters-totals-print.png)

*Figure M2. California only; HPRD minimum 0.00; home minimum five; Los Angeles, CA, 06037. Both quarters show 363 reporting homes. Hours, resident-days, valid/observed days and excluded-day counts match the table above. Sidebar and county-panel regions come from the same original image; the blank chart area is omitted. This is county evidence, not a linked-chart acceptance test.*

![Provider 056195 both live facility-quarter rows](cases/screenshots/maya-provider-056195-detail-print.png)

*Figure M3. Provider 056195, county 06037: CY2025Q1 has 13,631.17 contract hours / 12,027 resident-days; CY2026Q1 has 11,693.00 / 11,989. Each row shows 90 observed days, 90 valid days, zero excluded days and coverage 1. The upper panel shows identity, quarter, resident-days and hours; the lower panel repeats provider IDs beside day/coverage columns. Both panels retain the same CY2025Q1 then CY2026Q1 row order and come from one screenshot; intervening rows are omitted.*

![Provider 555839 both live facility-quarter rows](cases/screenshots/maya-provider-555839-detail-print.png)

*Figure M4. Provider 555839, county 06037: CY2025Q1 has 4,885.75 contract hours / 4,840 resident-days; CY2026Q1 has 5,234.50 / 4,897. Each row shows 90 observed days, 90 valid days, zero excluded days and coverage 1. The upper panel shows identity, quarter, resident-days and hours; the lower panel repeats provider IDs beside day/coverage columns. Both panels retain CY2025Q1 then CY2026Q1 row order from the same screenshot. County/filters are documented in Figure M2.*

The [capture review record](cases/evidence/maya-live-capture-review.json) records original-image hashes, crop coordinates and the manually transcribed visible values checked against the prepared evidence.

#### 4. Reading the result for their decision

**Does the measure fit the decision?** Only as contact preparation. For the constructed goal of investigating larger observed purchases first, total hours distinguish volume: 056195 has more than twice 555839's current-quarter hours. The largest HPRD belongs to 555839 because the same calculation scales hours by its smaller resident-day base. HPRD answers a staffing-intensity question, rather than how much contract service a facility purchased. The ranking switch is a total-versus-rate issue (kind 4). Neither measure counts current orders, an example of a stand-in (kind 3).

**Who is represented?** Each displayed facility-evidence row is provider/county/quarter, assembled from recorded facility-days. `src/data.py` excludes invalid identities, dates or geography and unusable census/required contract-hour values; zero hours remain valid. `src/metrics.py` aggregates RN, LPN/LVN and CNA contract hours and resident census. The retained reporting homes are not every healthcare employer. Coverage describes accepted versus observed days, not every home or calendar day that should have existed. Equal home counts do not establish an unchanged panel or explain the county's decline in hours.

**What outside the data could reverse the order?** A CRM record showing an active exclusive agency arrangement, an incorrect facility/contact identity, no present orders, or a request the agency cannot fill could remove the apparent first lead. Account status and buying authority are immediate blockers to calling. Candidate availability, rates and margin matter before any service commitment. No evidence here resolves those questions.

**What could mislead?** Calling 555839 the largest buyer because it has the highest HPRD confuses rate with volume; calling 056195 the best current prospect confuses historical volume with present willingness to buy. Reusing the county score for every facility offers no within-county ordering. Two historical quarters cannot establish a continuing sales opportunity.

**Reconstructed check:** the original draft's script, source record and CSV were not uploaded. The team wrote [check_maya_sales.py](cases/check_maya_sales.py) and [prepared_case_evidence.py](cases/prepared_case_evidence.py), which import no app aggregation/scoring functions. They verify the active publication's manifest, artifact/code/config hashes, unique keys and sums/ratios against its county table, then rank current provider rows. Run from the repository root:

```text
uv run python cases/check_maya_sales.py
```

The 726-row [derived facility CSV](cases/evidence/maya-los-angeles-team-facilities.csv), [source record](cases/evidence/maya-los-angeles-team-source-record.json) and [actual output](cases/evidence/maya-team-check-output.txt) are explicitly team reconstructions. They establish internal consistency within the prepared evidence; they do not reconstruct raw CMS reports or attest to the draft author's claimed earlier run.

#### 5. The verdict: prove or break

**Team verdict: useful for historical lead preparation, insufficient to establish the final sales-call order.** Begin identity/account verification with 056195, then 056188 and 056488 under the stated volume rule. Investigate 555839 separately if intensity is relevant to the agency's service offering. Contact only after identity, account history and current interest are checked; those actions are proposed, not completed.

Maya is better off with the assembled facility evidence than with the county score alone or manual aggregation for this preliminary task. However, the app currently stops at provider IDs. The prepared facility schema contains no names or cities. That leaves a practical handoff problem: she needs a verified account identity before reaching the right facility. Existing **CR-02, “Identify facilities by name and city for follow-up,”** addresses this gap without changing staffing totals. This team case supports that existing request rather than attributing a new request or judgment to Lorraine.

The prove-or-break result is bounded: arithmetic supports contact preparation and shows why volume and intensity must be separated. The app does not yet prove that Maya can complete a safe, useful call list from its output alone. The supplied screenshots now corroborate the selected controls, county totals and two focal provider rows. They do not verify current contacts, orders, the whole provider ranking or general browser acceptance. No agency contract, campaign or commercial commitment is justified by this case.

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

The two rows share area/year `33460 / 2025`: summing repeated area employment gives 128,980; deduplicating the area gives 64,490. The CSV SHA-256 is `dc433aa0b014d2d2e09ac633ca5b35a3eb75be48d8dbac10b5062abf0204c50d`, matching the metadata. This checks saved prepared exports, arithmetic, metadata parity and shared geography; it is not an independent reconstruction of raw CMS or BLS estimates. The case reports comparing local prepared values; this pass reran only the default saved-export check, not its optional local-data mode. Priya’s original claimed execution cannot be attested; the separately labelled reconstruction below now checks the claimed provider/day facts.

### F. Team reconstructions — Mingo and Los Angeles

Fresh executions of [mingo_check.py](cases/mingo_check.py) and [check_maya_sales.py](cases/check_maya_sales.py), using [a separate helper](cases/prepared_case_evidence.py), pass against the active committed publication. They check pointer/manifest, all artifact/code/config hashes and unique keys; no production aggregation or scoring functions are imported. The inputs are prepared provider-quarter and county-screening tables. These are additional prepared-data consistency checks, not independent raw-source audits. The supplied Maya images separately corroborate selected live county/provider values; the calculations themselves are not live observations.

Mingo has provider 515069 alone in each quarter, with 90/90 valid/observed days. H/R is 16,265.25 / 6,640 = 2.449585843373 and 18,763.73 / 6,959 = 2.696325621497. Both county home counts are one. The shared area repeats across 12 county rows. This supports the PDF’s numerical claims; the new WV-only screenshot separately corroborates the visible filters, count and rates. The original script execution and all-states observation are not attested.

Los Angeles has 363 providers in each quarter, H/R of 293,278.06 / 2,957,140 = 0.099176251378 and 208,456.77 / 2,953,193 = 0.070586910507. Valid/observed days are 32,565/32,670 (105 excluded) and 32,670/32,670 (zero excluded). The current-quarter hours leader is 056195 (11,693.00 hours, rate 0.975311); the rate leader is 555839 (1.068920 HPRD, 5,234.50 hours, tenth by hours). County totals, rates, reporter counts and coverage counters reconcile. The final case explains why neither ranking proves current sales interest.

Actual outputs, derived CSV subsets and hash/source records are under `cases/evidence/`, linked in the two cases and [the provenance log](cases/evidence/team-case-additions.md). The scripts do not recover omitted source rows, validate CMS submissions or verify current contact identities.

### G. Napa demo CSV/JSON — supplied live-download evidence

The [preserved demo package](evidence/demo/review.md) includes original [Napa CSV](evidence/demo/nurse-market-demo/nurse-market-shortlist.csv) and [companion JSON](evidence/demo/nurse-market-demo/nurse-market-sources.json). Its production record reports completed live-button downloads and unchanged copied bytes; local Codex inspected the files, rather than repeating downloads. The separate [team check](evidence/demo/check_napa_demo_exports.py) exits 0; [exact output](evidence/demo/check-output.txt) is saved. Original verification hashes match, CSV/JSON schema and settings agree (66 CSV columns, Napa 06055, area 34900, CA/0/5, eligible), and all 58 prepared county fields plus JSON run/source/quality objects match the active bundle. RN wage stays empty with its source-marker flag.

Recomputed H/R is 17,175.46 / 43,544 = 0.394439187948 and 22,744.63 / 44,362 = 0.512705243226; six homes and 540/540 valid/observed days in both quarters, zero exclusions. Score arithmetic gives 37.769221968606; occupational density sums to 30.163. This independently checks arithmetic and prepared-publication consistency, not raw-source correctness or current recruiting demand. CSV and JSON timestamps differ by 61.339702 seconds, consistent with separate export actions; they share settings/publication but are not one atomic transaction or linked by a CSV checksum embedded in JSON. The original upstream receipt records separate hashes. No raw-data validation is claimed from download completion.

### Remaining numerical limits

The checks above cover the principal definitions through complementary scopes, not a single independent reconstruction of every metric for every county. No published external county total benchmark or independent real-data reconstruction of the national percentile score has been established. CMS reporting omissions, zero-versus-gap ambiguity, the unresolved geographic code 15010, BLS area sharing and unavailable estimates remain source limits. Coverage concentration can be hidden by a high county V/U; see open CR-06. Do not convert these arithmetic checks into a claim of complete reporting or current feasibility.

## 4. Tests

### Current suite — run once

On November 9, 2026, in the team repository on `mvp/integration-20261103`, before documentation-only edits:

```text
uv run --no-sync python -m pytest -q
129 passed in 11.09s
```

Exit code 0. Evidence: [test-run.txt](evidence/mvp/test-run.txt). This was one current full-suite run, not the older 112-test count in historical handoff reports. Case-documentation/helper additions do not modify application code, configuration, runtime dependencies or data publication. The full suite was not repeated in this case-only pass; the two new prepared-data check entry points were executed successfully. No claim is made that real browser download completion is covered by pytest.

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

### Supplied live-browser acceptance — partial results

The [ChatGPT remote-Chrome report](evidence/browser-acceptance/chat-browser/acceptance-report.md) records observations on November 9, 2026 (Los Angeles date) while ChatGPT operated the live app. The user supplied the report and seven screenshots in [the preserved archive](evidence/browser-acceptance-evidence.zip). This documentation pass inspected every image and its agreement with the report; it did not rerun browser actions. The screenshots support visible end states, not the preceding action sequence. The running app commit was not exposed; this is session-specific acceptance evidence, not a guarantee for every browser or deployment.

| Check | Recorded result and supporting frame | Status / limit |
|---|---|---|
| Ordinary access and defaults | [Loaded screen](evidence/browser-acceptance/chat-browser/public-loaded.png): FULL data, reference 2,792, eligible 716, HPRD 0.00, homes 5; report records no sign-in prompt | Supported ordinary load; fresh incognito unresolved |
| Mouse county selection | Report records CA-only eligible 33, ranked-table Shasta 06089 opening score 71.6/current HPRD .354, and scatter Napa 06055 opening .394/.513 with six homes each. [Napa frame](evidence/browser-acceptance/chat-browser/scatter-napa-evidence.png) agrees with its selected county and values | Supported as reported mouse interactions; no dedicated Shasta-selection frame; full same-county linkage unresolved |
| Extreme filter | CA, minimum HPRD 100, homes 5; report records eligible 0. [Frame](evidence/browser-acceptance/chat-browser/extreme-filter-shortlist-retained.png) shows no eligible counties and retained Shasta, with .3536 below required 100 | Supported empty-results and retained-exclusion behavior |
| Reset and empty states | Report records Reset restoring all states/716; [reset frame](evidence/browser-acceptance/chat-browser/reset-defaults.png) shows defaults/716 (only part of state list visible). [Empty-state frame](evidence/browser-acceptance/chat-browser/no-states.png) shows no states, empty table and retained Shasta excluded for state | Supported for recorded actions and visible states |
| Shortlist add/remove | Report records adding Shasta and removing 06089 via County to remove. [Added](evidence/browser-acceptance/chat-browser/shortlist-added.png) shows sole saved Shasta; [removed](evidence/browser-acceptance/chat-browser/shortlist-removed.png) shows Shortlist (0), disabled exports | Supported as reported actions; frames corroborate resulting states |
| Map and keyboard | Report records blank map canvas; keyboard attempts did not establish a county change | Unresolved; map cause/impact undetermined, not a universal failure claim |
| CSV and companion JSON downloads | Report records activating both export controls with Shasta saved; no completed files recovered | Unverified in that Shasta session; supplied Napa package below adds completed-download evidence for its scenario |
| Startup and warm interaction timing | No valid measurements; tool latency is not app latency | Unmeasured; warm full-data target <2 seconds remains untested |

This supplements the preserved blocked local-Codex attempt below. Neither report establishes fresh private access, map selection, keyboard-only selection, completed downloads in this session, or performance. No application fix was attempted. [Review receipt](evidence/browser-acceptance/chat-browser/review-receipt.json) records image/archive hashes and the limits of this integration.

### Earlier local-Codex browser attempt — blocked

The preserved [November 10 UTC report](evidence/browser-acceptance/2026-11-10/acceptance-report.md) and [receipt](evidence/browser-acceptance/2026-11-10/results.json) record six blocked/unmeasured checks: no browser surfaces were available. Its supplementary HTTP request stopped after 50 redirects; that is not evidence of app privacy, browser performance or a broken browser experience. The separately supplied remote-Chrome observations above supplement that historical attempt. No browser action was retried here. The <2-second warm full-data target remains unmeasured; no separate numeric live startup target was found. Cold preparation memory (<4 GB target) also remains unmeasured in this pass. Historical server timings exclude browser/network costs; no new benchmark is claimed.

### Delivered demo and Napa handoff

[Watch the supplied demo](https://youtu.be/TXUTyCJbToo). The local package contains a 300.000-second MP4, narrated live screenshots and labeled analysis, not continuous screen footage. Seven captures and eight cards were visually inspected; original assets are preserved. The [production review](evidence/demo/review.md) separates the supplied browser-completion record from locally verified CSV/JSON contents (Section 3.G). This supports the Napa scenario handoff without changing the earlier Shasta report's limitations. No fresh local browser-download execution is claimed.

A browser inventory attempt returned no available surfaces; signed-out YouTube playback and confirmation of the uploaded content remain pending. The assignment asks for screen recording while talking: the edited screenshot format is a **material mismatch with that instruction**. Its bounded user/decision story and analysis support the video goals, but clicks/loading/transitions are not shown continuously, limiting the operational demonstration under criteria 1–2. No approval of the substitute format is assumed. The video URL gap is closed; full demo compliance is not. See [submission checklist](SUBMISSION.md).

### Remaining browser and delivery checks

- Fresh private/incognito access remains unverified. Ordinary remote-Chrome load is supported by the supplied report; the earlier HTTP redirect diagnostic is inconclusive. Keep access working through December 16.
- Verify map selection and same-county map/scatter/table linkage; investigate the blank map in the recorded remote session. Keyboard-only fallback selection remains inconclusive. Reported table/scatter mouse observations do not close those checks.
- Napa's supplied completed CSV/JSON pair and production record now support its basic export handoff; local arithmetic/publication checks pass. Jordan's saved pair remains separate. The earlier Shasta session did not recover files; no all-browser or all-boundary guarantee follows from these scenario checks.
- Measure startup-to-usable-screen and warm UI interactions against the documented <2-second warm target. Historical server-side timings exclude browser/network costs; cold complete-preparation memory also remains unmeasured.
- Respect the historical browser-security rejection/no-workaround record in `PIECE12.md`; this pass only inspected supplied evidence.
- Explicit user confirmation of roster completeness, signed-out demo playback and compliance with the screen-recording instruction remain unresolved; the supplied video URL is now included. Priya's authorship is confirmed; the original all-states observation is unattested. Missing individual audit/test summaries and the unavailable starting-build comparison remain evidence limitations. See the [MVP review](mvp-review.md). The committed repository is packaged as a submission candidate with these gaps disclosed, not as verified full compliance.
