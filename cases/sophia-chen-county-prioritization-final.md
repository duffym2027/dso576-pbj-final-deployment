# Sophia Chen — prioritize Lauderdale under the chosen demand screen

**Team MVP edition.** Helen's original [submission](sophia-chen-county-prioritization.md) is preserved. This edition corrects source labels and unsupported source phrasing, makes links clickable, and uses print crops from the existing live screenshots. Her screening decision and verdict are retained. This team addition does not replace an individual Brightspace submission.

## 1. The person and the decision

Sophia Chen is a market research analyst at a healthcare staffing agency that supplies nurses to skilled nursing facilities. Each month, she identifies counties where her agency should investigate potential staffing opportunities. In November 2026, she must decide whether to prioritize Olmsted County, Minnesota, or Lauderdale County, Mississippi, for further market research. Choosing poorly could waste her team's limited research time on a market that does not meet the agency's staffing-demand criteria.


## 2. Their real situation and alternatives

As a market research analyst at a healthcare staffing agency, Sophia needs to identify counties where nursing homes may have unmet staffing needs and where her agency could find potential clients. CMS describes paid nursing hours by facility and day and a daily census in PBJ. Sophia can compare contract hours per resident-day, but these are historical services, not unfilled staffing orders (Source 1). Lower HPRD alone therefore does not establish that a home wants temporary staff. This is a team clarification of the measure, not a CMS finding about Sophia’s prospects.

Without the team's app, Sophia could download and analyze CMS PBJ data herself or use Medicare Care Compare to review individual nursing homes' staffing information (Source 2). These alternatives provide useful information but require additional work to compare counties and identify potential opportunities. Beyond staffing levels, Sophia would also need to consider local nurse availability, labor costs, and whether facilities are actually willing to contract with staffing agencies. These factors are important for deciding which county to pursue but cannot be determined from HPRD alone.

**Sources:**

- **Source 1:** CMS, [Staffing Data Submission Payroll Based Journal](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission). The public-use-file paragraph describes paid nursing hours by day/facility and MDS-derived daily census. [PBJ Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1 and 2.2, supports reporting scope, agency/contract staff and paid-service exclusions. Opened for this team review; these definitions do not validate the observations.

- **Source 2:** Medicare.gov, [Staffing for Nursing Homes](https://www.medicare.gov/care-compare/resources/nursing-home/staffing/). Official comparison alternative. The research tool returned no readable page text, so this edition makes no turnover-specific claim from it.

- **Source 3:** BLS, [May 2025 Metropolitan and Nonmetropolitan Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), Rochester, MN and Lower East Mississippi entries. These list Olmsted and Lauderdale within broader areas. [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm) defines employment as occupational jobs, not available recruits. Both opened for this review.


## 3. The app in use

**Live link:** <https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/>

> **Step 1: Compare the two counties**

**What they select:** Sophia sets the minimum contract HPRD to 0.00 and minimum reporting homes to 5, then selects Olmsted County.

**Screenshot 1:** Olmsted County evidence
![Sophia case: olmsted evidence](screenshots/sophia-olmsted-evidence-print.png)

![Sophia case: olmsted labor supply](screenshots/sophia-olmsted-labor-supply-print.png)

![Sophia case: olmsted ranking](screenshots/sophia-olmsted-ranking-print.png)

**What they see:** Olmsted has a score of 96.09 and current contract HPRD of 0.5356, based on eight reporting nursing homes.

> **Step 2: Examine Lauderdale County**

**What they select:** Sophia selects Lauderdale County while keeping the same filters.

**Screenshot 2:** Lauderdale County evidence
![Sophia case: lauderdale evidence](screenshots/sophia-lauderdale-evidence-print.png)

![Sophia case: lauderdale labor supply](screenshots/sophia-lauderdale-labor-supply-print.png)

![Sophia case: lauderdale ranking](screenshots/sophia-lauderdale-ranking-print.png)

**What they see:** Lauderdale has a score of 93.50 and current contract HPRD of 0.5850, based on nine reporting nursing homes.

> **Step 3: Apply the screening threshold**

**What they select:** Sophia raises the minimum current-quarter contract HPRD to 0.55.

**Screenshot 3:** Updated ranked counties
![Sophia case: threshold filters](screenshots/sophia-threshold-filters-print.png)

![Sophia case: threshold labor supply](screenshots/sophia-threshold-labor-supply-print.png)

![Sophia case: threshold ranking](screenshots/sophia-threshold-ranking-print.png)

**What they see:** Lauderdale remains in the eligible ranking, while Olmsted no longer appears.

> **Step 4: Review the shortlist**

**What they select:** Sophia scrolls to her shortlist containing both counties.

**Screenshot 4:** Shortlist and eligibility results
![Sophia case: shortlist eligibility](screenshots/sophia-shortlist-eligibility-print.png)

**What they see:** Olmsted is marked ineligible because its HPRD of 0.5356 is below 0.55. Lauderdale remains eligible.

## 4. Reading the result for their decision

**Does the number measure what this person cares about?** Partially. Sophia wants to identify counties with potential demand for contract nursing staff. The app measures existing contract staffing hours per resident day (HPRD), which is a useful indicator of contract staffing use but not a direct measure of unmet demand (Kind 3: a stand-in). Olmsted has a higher opportunity score (96.09) than Lauderdale (93.50), but its current HPRD of 0.5356 falls below Sophia's selected threshold of 0.55. Lauderdale meets the threshold at 0.585. This supports prioritizing Lauderdale under her screening rule, but does not prove it has more unfilled staffing positions.

**Who is in the rows, and who is not?** The app uses CMS Payroll-Based Journal (PBJ) data from CY2025Q1 and CY2026Q1. Olmsted has 8 reporting nursing homes and Lauderdale has 9. The app shows 720/720 valid observed facility-days for Olmsted and 810/810 for Lauderdale in each quarter, with no excluded days. These counters describe accepted observed days. The app excludes invalid required daily values before aggregation (`src/data.py`, `src/metrics.py`); they do not show every facility or day absent from the source. CMS defines the PBJ reporting scope (Source 1). The comparison therefore represents the retained reporting observations, rather than every possible staffing customer. This team correction avoids attributing an unverified publication-exclusion claim to CMS.

**What outside the data matters to this decision?** Sophia also needs information about current nursing vacancies, agency contract opportunities, local labor costs, and whether facilities are willing to hire outside staffing agencies. The dashboard includes May 2025 occupational wage and employment estimates, but these are based on broader labor areas rather than individual counties. For example, Olmsted uses the Rochester, MN labor area, while Lauderdale uses the Lower East Mississippi nonmetropolitan area. These estimates cannot establish the exact number of nurses available in either county (Source 3).

**What could they wrongly conclude from it?** Sophia might assume that Olmsted is the better opportunity simply because its overall score is higher. However, it fails her current-quarter HPRD requirement and is marked ineligible in the shortlist. She might also interpret Lauderdale's higher HPRD as proof of greater unmet staffing demand. In reality, the number measures contract staffing already used, not vacancies or future contracts. The dashboard should guide where she investigates first, not determine where the agency should expand without additional research.

**Sources:**
- Measure and reporting scope: Source 1 above.
- Labor geography and occupational jobs: Source 3 above; Care Compare (Source 2) is not the source for area definitions.

## 5. The verdict: prove or break

**Verdict: Prove — the app is useful for Sophia's initial county screening decision.**

Sophia is better off using the Nurse Market Explorer than manually downloading and comparing CMS PBJ data. The app combines county rankings, contract HPRD, reporting-home counts, and labor market information in one place, allowing her to quickly identify potential opportunities and investigate the supporting evidence.

The comparison demonstrates why this is useful. Olmsted has a higher opportunity score of 96.09 than Lauderdale's 93.50, but it fails Sophia's minimum current-quarter contract HPRD requirement of 0.55. When she applies the filter, the app removes Olmsted from the eligible rankings while retaining it in her shortlist with the specific exclusion reason. Lauderdale remains eligible. This helps Sophia avoid choosing a county based only on its overall score.

The app should only be used to **prioritize counties for further research**, not to make final expansion or hiring decisions. Contract HPRD measures existing staffing use rather than unfilled positions, and the labor supply estimates represent broader geographic areas. Sophia still needs to investigate facility vacancies, contract opportunities, and local labor costs before committing resources.

For this initial screening decision, the app provides the relevant available indicators and makes its limitations visible. I would therefore keep the current approach rather than request a change specifically for this case. It helps Sophia narrow her options while leaving the final business decision to further investigation.
