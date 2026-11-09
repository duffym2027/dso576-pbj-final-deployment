# Case: Alex Rivera — Napa recruiter feasibility with RN wage unavailable

## 1. The person and the decision

> **Enough:** a specific person and one decision your app is for, so that a reader who has never
> seen your project can picture it.

Alex Rivera is a **constructed persona**, a California recruiting manager at a healthcare staffing agency serving skilled nursing facilities. At a territory review, Alex must decide whether to advance Napa County to recruiter feasibility research when RN median hourly wage is unavailable. A mistaken advance wastes research effort; a mistaken rejection could overlook a viable lead. The decision rule and two-hour budget in part 2 are **scenario assumptions, not validated industry standards**.

**Scope and status:** this case ends with Alex’s advance/defer decision. Compensation research and facility calls are proposed next actions; neither has occurred. Live observations, screenshots and the final verdict await deployment. Earlier local Napa values remain provisional until verified live.

## 2. Their real situation and alternatives

> **Enough:** how this kind of person makes this decision today, what they are trying to
> achieve and what matters to them, and the alternatives they have to your app, from at least
> two sources you read.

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

**Source audit:** removed the verified CMS staffing-submission overview because it duplicated the manual. The previously mentioned CMS methodology page required JavaScript and its exclusion details could not be independently read; no claim about its specific publication exclusions is retained. All retained sources were readable. The reason behind Napa’s local `*` wage marker has not been verified against its source legend; it is described only as unavailable.

## 3. The app in use

> **Enough:** your team's live link, what the person selects, at least one screenshot **of the
> live app** with the selections visible, and what they see, in your own words.

**Live link:** **PENDING deployment; no public URL supplied.**

**What they select — planned walkthrough:**

1. Open the public app without signing in. Record the deployment/data version, periods and default thresholds; select California and Napa. Record any exclusion reason. Diagnostic filter changes must be documented and cannot waive Alex’s rule.
2. Capture both quarters’ county evidence and the facility table. Sum facility contract hours and resident-days, recalculate county HPRD as total hours / total resident-days, and reconcile reporting-home counts. Review observed/valid days and quality flags for unresolved interpretation issues.
3. Inspect the labor area, occupational supply inputs and actual RN wage status. Complete the evidence table in part 4 and record the advance/defer decision. If exporting a shortlist, preserve the unavailable wage and area ID in the CSV and companion provenance JSON. The walkthrough ends at that decision.

Code specifies PBJ CY2025Q1/CY2026Q1 and May 2025 OEWS; confirm these on deployment.

**Screenshots:** **PENDING.** Save real live screenshots with selections visible in `cases/screenshots/`: `alex-napa-screen.png` for filters and Napa selection, and `alex-napa-evidence.png` for county/facility evidence, labor area and wage status. Add another image if needed for readable evidence.

<!-- Enable only after the live files exist:
![California filters and selected Napa](screenshots/alex-napa-screen.png)
![Napa county, facility and labor evidence](screenshots/alex-napa-evidence.png)
-->

**What they see:** **PENDING live observations.** Record actual values and explanations, including whether RN wage remains unavailable. The local check in part 4 is not live evidence.

## 4. Reading the result for their decision

> **Enough:** an answer to each question below, each backed by evidence: a number from the
> data, a rule, a source, or a check you ran.

**Does the number measure what this person cares about?** It supports the initial gate, with limits. [`aggregate`](../src/metrics.py) sums RN, LPN and CNA contract hours over accepted facility-days, then divides county hours by county resident-days. HPRD is paid contract nursing intensity, not RN-only demand or unfilled orders [2]. [`screening_rows`](../src/scoring.py) scores the lower quarterly HPRD against summed occupational jobs-per-thousand; wages are not an input. A score with missing RN wage can support the limited decision in part 2, but cannot establish recruiting economics.

**Who is in the rows, and who is not?** Raw PBJ rows represent facility-days. [`src/data.py`](../src/data.py), lines 88–135, rejects invalid identities/dates/geography and excludes days with nonpositive/invalid census or missing, negative or nonfinite contract hours. [`src/metrics.py`](../src/metrics.py) counts reporting homes with accepted days. Valid/observed-day coverage describes retained observations; it does not establish coverage of every operating facility or calendar day.

The county screen joins PBJ totals to cross-industry OEWS area estimates [3]. [`src/normalize.py`](../src/normalize.py) preserves source-marker wages as unavailable; [`src/scoring.py`](../src/scoring.py) attaches complete area estimates without allocating them to counties. The earlier local bundle check mapped Napa (`06055`) to Napa, CA (`34900`), with only Napa sharing that area, and RN wage `null` with status `source_marker:*`. BLS lists Napa County as that area’s sole county [5]. Although the boundaries coincide here, estimated jobs do not measure resident nurses or available applicants. Elsewhere, shared estimates must not be summed across counties.

**What outside the data matters to this decision?** Current RN pay, shift and credential requirements, commute willingness, agency costs, facility interest, bill rates and vendor access remain unknown. OEWS excludes relevant pay components [3]; postings can omit benefits [6]. These gaps motivate the proposed next step, rather than findings this case must pretend to have obtained.

**What could they wrongly conclude from it?** A high score does not establish economical RN recruitment, unavailable wage does not mean zero pay or no RNs, and combined contract hours do not represent RN vacancies. These are kind 3, **the real thing or a stand-in**. Kind 6, **share of whom**, concerns occupational concentration among jobs rather than people available to recruit; kind 5, **which dates belong**, concerns historical observations used for a current decision. Facility reconciliation can check arithmetic, but cannot prove that absent facilities or days are representative.

**Advance-rule evidence table:** apply the rule in part 2 to live evidence only. Reconciliation includes each quarter’s hours, resident-days, resulting HPRD and reporting-home count. Any unresolved discrepancy or coverage/quality issue that prevents interpretation blocks advancement; a flag alone is not automatically a failure.

| Condition | Live evidence | Pass/fail/unresolved |
|---|---|---|
| At least five reporting homes in each quarter | Pending: counts for CY2025Q1 and CY2026Q1 | Unresolved |
| Contract HPRD > 0 in each quarter | Pending: both quarterly HPRDs | Unresolved |
| Facility evidence reconciles with county totals; coverage and flags reveal no unresolved barrier to interpretation | Pending: reconciliation, observed/valid days, flags and explanation | Unresolved |
| Occupational supply inputs needed for the score are available | Pending: RN/LPN/CNA employment and jobs-per-thousand values/statuses | Unresolved |

**Implementation verification, run before deployment:** a direct call to `defaults` and `reasons` with synthetic rows returned:

```text
Defaults: 5 homes; demand 0.0
Five homes each, zero HPRD: ()
Four prior homes: ('too_few_homes_CY2025Q1',)
Four current homes: ('too_few_homes_CY2026Q1',)
```

This confirms filter behavior, not Napa’s eligibility or live deployment. No new raw-data audit or live reconciliation has been performed.

## 5. The verdict: prove or break

> **Enough:** whether this person is better off with the app than with the alternatives in
> part 2, the app's place among them, and what they must not use it for. Then **either**
> compelling evidence that, for this person, the app is as good as it gets with the data
> available, **or** a change request that makes it better for this case without being made
> only for this case or making other users' answers worse.

**Provisional verdict:** the app may help Alex make a documented advance/defer decision by assembling historical contract use, occupational context and quality evidence. Apply the part 2 rule using the table above: advance only if every condition passes; otherwise defer and name the missing or contradictory evidence. **Final verdict and Napa’s actual advance/defer decision: PENDING deployment.**

Compared with source-data inspection, the app offers an assembled screen and linked evidence; no time saving has been measured. Postings provide more current, position-specific advertised terms, while facility conversations could establish present interest and commercial access. The app helps target those proposed next actions but cannot replace them. Do not use the screen to approve a recruiting campaign, set pay/bill rates, promise placements or open a branch.

**Prove or break — PENDING:** live evidence must establish whether the displayed definitions, missing-wage status and quality information support Alex’s decision without misleading. If they do not, propose a change request for Nurse Market Explorer tied to the observed problem and applicable to other affected counties. No defect or formal change request is asserted before that check.

**Remaining requirements:** public URL and deployment version; live screenshots and observations; completed condition table and reconciliation; Alex’s advance/defer decision and reasons; final comparison with alternatives and prove-or-break conclusion. These supply the missing live-use evidence for MVP criterion 6 and decision-specific interpretation for criterion 7. Proposed compensation research and calls are outside this case’s endpoint. After review, create a separate final memo and export/check its PDF.
