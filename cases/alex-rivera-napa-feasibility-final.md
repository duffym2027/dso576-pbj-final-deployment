# Alex Rivera: advance Napa to a bounded research step

**Bottom line:** Advance Napa to the constructed two-hour research step. The live evidence passes the stated gate despite missing RN median wage; this decision does not approve a recruiting campaign.

## 1. The person and the decision


Alex Rivera is a **constructed persona**, a California recruiting manager at a healthcare staffing agency serving skilled nursing facilities. At a territory review, Alex must decide whether to advance Napa County to recruiter feasibility research when RN median hourly wage is unavailable. A mistaken advance wastes research effort; a mistaken rejection could overlook a viable lead. The decision rule and two-hour budget in part 2 are **scenario assumptions, not validated industry standards**.

**Scope:** this case ends with Alex’s advance/defer decision. Compensation research and facility calls are proposed next actions; neither has occurred. The live app was inspected on November 9, 2026. Alex’s decision is to advance to the bounded research step.

## 2. Their real situation and alternatives


Alex needs enough evidence to justify investigating recruitment, rather than proof that a campaign will succeed. BLS identifies competitive pay and recruiting packages as uses of OEWS [1]. CMS staffing hours describe paid services [2]; OEWS describes jobs and wages in covered occupations [3–4]. Neither source establishes current Napa vacancies, recruitable applicants or commercial feasibility.

**Alternatives:** source CMS files and BLS tables allow direct inspection of definitions and missing values, but require aggregation and geographic joins. Current job postings can provide position-specific advertised pay and requirements: California’s guidance requires pay scales in covered postings, while benefits need not be included [6]. Postings do not establish accepted offers, total costs or a complete vacancy count. Direct facility contact could clarify present staffing interest and commercial terms. Those are proposed inquiries, with no findings claimed here. Part 5 assesses the app’s place among these alternatives.

**Advance rule:** all four conditions in part 4 must pass. Missing RN median wage alone does not exclude Napa from this initial stage. If all pass, Alex will advance Napa to one research step of **up to two hours**, checking current RN compensation evidence and contacting facilities about present agency-staffing interest. If a condition fails or remains unresolved, Alex will defer and identify the evidence needed to reconsider. These are the scenario assumptions introduced in part 1. A recruiting campaign would additionally require current compensation, facility demand and commercial feasibility evidence.

**Implementation check:** the app’s home minimum matches Alex’s rule. [`defaults`](../src/controls.py), lines 10–11, sets `min_homes=5`; [`reasons`](../src/controls.py), lines 18–22, checks `reporting_homes` separately for every quarter in [`QUARTERS`](../src/config.py), line 8: CY2025Q1 and CY2026Q1. [`app.py`](../app.py), lines 60–62, exposes the demand and home controls. The app defaults to `demand_min=0.0`, checks that minimum only for the current quarter, and allows zero HPRD; Alex independently requires **HPRD > 0 in both quarters**. App eligibility alone therefore does not establish that Alex’s rule passes.

**Sources:** all six retained URLs and the quoted excerpts below were opened and checked on November 9, 2026. Excerpts identify the specific support; conclusions about Alex are inferences rather than source findings.

1. **BLS**, [What is the Occupational Employment and Wage Statistics (OEWS) program?](https://www.bls.gov/oes/handout.htm), “Who uses OEWS data?” Supporting excerpt: “to determine equitable and competitive pay, to develop recruiting packages, and to make site selection decisions.” Supports the role’s information needs, without validating this persona’s rule.
2. **CMS**, [Payroll-Based Journal Long-Term Care Facility Policy Manual, version 2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), section 2.2(c). Supporting excerpt: “is paid to deliver services for each day worked.” The sentence expressly includes agency and contract staff; the following text excludes meal breaks, leave and unpaid work. Thus reported hours concern paid services, not unfilled orders or billing revenue. This current manual verifies the definition, not the accuracy of the app’s earlier-period records.
3. **BLS**, [OEWS Handbook of Methods: Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), “Key concepts and definitions” and “Scope and exclusions.” Supporting sentence: “Wages for the OEWS survey are straight-time, gross pay, excluding premium pay, such as overtime.” Employment estimates count full- and part-time occupational jobs in covered nonfarm establishments; self-employed workers are excluded. Wages also exclude shift differentials and employer benefit costs. Cross-industry estimates extend beyond nursing homes. **Inference:** these jobs are not a pool of available recruits, and wages are not agency bill rates or full placement costs.
4. **BLS**, [OEWS Frequently Asked Questions](https://www.bls.gov/oes/oes_ques.htm), “What are mean wages? What are median wages?” Supporting excerpt: “an occupational median wage (50th percentile) estimate is the boundary between the highest paid 50 percent and the lowest paid 50 percent”. The median is a wage-distribution midpoint, not a promised recruiting offer. Unavailability provides no estimate of that midpoint.
5. **BLS**, [May 2025 Metropolitan and Nonmetropolitan Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), California. The “Napa, CA” entry lists “Napa County” alone. Supports the boundary match in part 4, without defining a commuting or recruiting catchment.
6. **California Department of Industrial Relations**, [California Equal Pay Act and Pay Transparency Law: Frequently Asked Questions](https://dir.ca.gov/dlse/california_equal_pay_act.htm), questions 26, 28–29. Supporting sentence: “An employer with 15 or more employees must include the pay scale for a position in any job posting.” The guidance defines the scale as expected salary/hourly pay on hire and says benefits need not be posted. Supports advertised pay as evidence to investigate, without treating it as total compensation.

## 3. The app in use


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

![California filters and Napa quarterly totals](screenshots/alex-napa-filters-totals.png)

*Figure 1. California selected; current-quarter HPRD minimum 0.00; reporting-home minimum 5. The adjacent Napa evidence shows positive HPRD, six homes and 540/540 valid/observed days in each quarter. Two regions of the same screenshot are arranged side by side.*

![Napa labor area and occupational wage evidence](screenshots/alex-napa-labor.png)

*Figure 2. Napa labor area 34900 and all three occupational inputs. RN employment and density are available while median hourly wage is unavailable. The quality flag records that missing wage. Selections are documented in Figure 1.*

![Napa facility-quarter hours and resident-days](screenshots/alex-napa-facilities-values.png)

*Figure 3a. All 12 facility-quarter rows: six providers in each quarter, with county 06055, resident-days and contract hours. Provider 555095 dominates the reported hours.*

![Facility evidence coverage columns](screenshots/alex-napa-facilities-coverage.png)

*Figure 3b. Coverage columns from the same table, in exactly the row order of Figure 3a: each row has 90 observed and valid days, zero excluded days and coverage 1.*

All 12 facility-quarter rows show no recorded moves and no facility-level quality flags. The unavailable RN wage is flagged separately in the workforce evidence.

## 4. Reading the result for their decision


**Does the number measure what this person cares about?** It supports the initial gate, with limits. [`aggregate`](../src/metrics.py) sums RN, LPN and CNA contract hours over accepted facility-days, then divides county hours by county resident-days. HPRD is paid contract nursing intensity, not RN-only demand or unfilled orders [2]. [`screening_rows`](../src/scoring.py) scores the lower quarterly HPRD against summed occupational jobs-per-thousand; wages are not an input. A score with missing RN wage can support the limited decision in part 2, but cannot establish recruiting economics.

**Who is in the rows, and who is not?** Raw PBJ rows represent facility-days. [`src/data.py`](../src/data.py), lines 88–135, rejects invalid identities/dates/geography and excludes days with nonpositive/invalid census or missing, negative or nonfinite contract hours. [`src/metrics.py`](../src/metrics.py) counts reporting homes with accepted days. Valid/observed-day coverage describes retained observations; it does not establish coverage of every operating facility or calendar day.

The county screen joins PBJ totals to cross-industry OEWS area estimates [3]. [`src/normalize.py`](../src/normalize.py) preserves source-marker wages as unavailable; [`src/scoring.py`](../src/scoring.py) attaches complete area estimates without allocating them to counties. The live page maps Napa (`06055`) to Napa, CA (`34900`). The original May 2025 BLS workbook also reports RN `H_MEDIAN=*`; its Field Descriptions sheet defines this as a wage estimate not being available, without identifying the reason. BLS lists Napa County as that area’s sole county [5]. Although the boundaries coincide here, estimated jobs do not measure resident nurses or available applicants. Elsewhere, shared estimates must not be summed across counties.

**What outside the data matters to this decision?** Current RN pay, shift and credential requirements, commute willingness, agency costs, facility interest, bill rates and vendor access remain unknown. OEWS excludes relevant pay components [3]; postings can omit benefits [6]. These gaps motivate the proposed next step; this case makes no claim that they have been resolved.

**What could they wrongly conclude from it?** A high score does not establish economical RN recruitment, unavailable wage does not mean zero pay or no RNs, and combined contract hours do not represent RN vacancies. These are kind 3, **the real thing or a stand-in**. Kind 6, **share of whom**, concerns occupational concentration among jobs rather than people available to recruit; kind 5, **which dates belong**, concerns historical observations used for a current decision. Facility reconciliation can check arithmetic, but cannot prove that absent facilities or days are representative.

**Concentration and precision checks:** provider `555095` contributes 12,211.13 / 17,175.46 = **71.1%** of earlier-quarter contract hours and 17,725.64 / 22,744.63 = **77.9%** of later-quarter hours. Six reporting homes therefore do not establish broad-based demand across six equally active buyers. This concentration is interpretable and does not block the constructed research gate, but Alex should investigate that provider’s current interest before generalizing the county pattern.

The original BLS workbook’s `JOBS_1000` values are RN 20.648, LPN 3.549 and CNA 5.966. Their sum is **30.163**, displayed as **30.16**. The separately rounded components sum to 20.65 + 3.55 + 5.97 = **30.17**. [`src/scoring.py`](../src/scoring.py) sums the stored inputs with `math.fsum`; [`src/views.py`](../src/views.py) formats the total and components to two decimals. The difference comes from rounding after summation versus before summation; it is not a missing occupation or a discrepancy to “correct” by editing the data.

**Advance-rule evidence table:**

| Condition | Live evidence | Pass/fail/unresolved |
|---|---|---|
| At least five reporting homes in each quarter | 6 and 6; CSV contains six distinct valid providers per quarter | Pass |
| Contract HPRD > 0 in each quarter | Live 0.394 and 0.513; recomputed 0.394439187948 and 0.512705243226 | Pass |
| Facility evidence reconciles; no unresolved coverage/quality barrier to interpreting these measures | CSV sums match both live hours/resident-day totals and home counts; 540/540 valid/observed days and zero excluded each quarter; facility flags empty and moves false. RN-wage flag and concentration are understood limitations | Pass for this limited gate |
| Required occupational supply inputs available | RN/LPN/CNA employment and jobs-per-thousand all marked available; missing wage is not a score input | Pass |

**Calculation code and output:** [`check_alex_napa.py`](check_alex_napa.py) preserves identifiers as text, checks duplicate provider-quarter rows and recalculates totals. Its core CSV calculation is:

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

## 5. The verdict: prove or break


**Verdict — advance Napa to the bounded research step.** Every condition in the constructed rule passes on the inspected evidence. The unavailable RN wage is an explicit question for the proposed two-hour step, along with provider `555095`’s current staffing interest and the concentration of historical contract hours. This case ends at the advance decision; no compensation research or calls are represented as completed.

**Prove for this limited decision:** the app brings the two quarters, reporting-home counts, source geography, occupational inputs and missing-wage status into one inspectable screen. The facility export agrees with the displayed totals, and original BLS precision explains the apparent supply-density discrepancy. Missing wage remains visible rather than being silently filled, and the score does not claim to price recruitment. For Alex’s stated gate, the available historical evidence supplies each required input; the unresolved current compensation and commercial questions require new evidence rather than another historical score. These checks support the limited use; they do not prove that Napa is commercially feasible or that the app is optimal for every staffing decision.

Compared with examining CMS and BLS separately, the combined screen makes the gate directly reviewable; no time saving has been measured. Postings and direct facility contact would supply the current compensation, buyer interest and commercial terms this screen lacks, so they are complementary next actions. With these explicit limits, Alex is better off using the app for this initial decision. Do not use it to approve a campaign, set pay/bill rates, promise placements or open a branch. No app change request is supported by an observed misleading behavior in this case; the two identified concerns are disclosed or resolved, while current feasibility evidence cannot be recovered from these historical measures alone.
