# Memo to Jordan: one workforce study for two counties

Start with one coordinated workforce study for Hennepin and Ramsey counties, while keeping facility follow-up separate. Both counties use the same regional employment estimate, so the shortlist does not establish two independent recruiting pools. Check candidate locations, travel preferences and current facility orders before deciding how recruiting should be organized.

## 1. The person and the decision

Jordan Ellis is a regional recruiting director at a healthcare staffing agency that serves skilled nursing facilities. In November 2026, Jordan must decide whether to commission one shared workforce study for Hennepin and Ramsey counties in Minnesota or assign a separate study to each. Treating the same regional workforce as two independent pools could duplicate research and overstate the staffing resources available to support both territories.

## 2. Their real situation and alternatives

Jordan needs evidence about whether the agency could recruit for both territories without competing with itself for the same clinicians. [Aya Healthcare's Advisory Solutions](https://www.ayahealthcare.com/advisory-solutions/) describes workforce analysis and resource-pool assessments across facilities and regions. That supports this kind of planning; Jordan and the assignment are fictional. Jordan's alternatives include the agency's candidate records, recruiter conversations about recent placements and travel preferences, or a commissioned workforce assessment.

Jordan could also download CMS staffing files and BLS workforce tables separately. [CMS's PBJ methodology](https://data.cms.gov/resources/payroll-based-journal-methodology-0) describes daily staffing and resident-census data, including agency and contract staffing. [BLS's OEWS overview](https://www.bls.gov/oes/oes_emp.htm) describes annual employer-survey estimates of occupational employment and wages. The app connects these sources, but neither supplies current applicants or open facility orders. The [May 2025 BLS area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm) place both counties in the Minneapolis-St. Paul-Bloomington, MN-WI area, which spans 15 counties. Its employment estimates describe that entire area.

## 3. The app in use

**Live app:** [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/), checked November 9, 2026 without signing in.

**Selections:** Minnesota (`MN`), minimum current-quarter contract HPRD `0.00`, and minimum reporting homes `5`. The comparison is fixed at PBJ `CY2025Q1 / CY2026Q1`, with May 2025 OEWS. These settings produce 13 eligible Minnesota counties. Jordan selects Ramsey and Hennepin, inspects each county's evidence, adds both to the shortlist, and exports the CSV and source/quality JSON.

<div class="filter-figure">
<img src="../screenshots/jordan-filters-live.png" alt="Live app filters: Minnesota, minimum current contract HPRD 0.00, minimum reporting homes 5." />
</div>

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

### Hennepin County: demand and workforce evidence

<div class="evidence-grid">
<figure><img src="../screenshots/jordan-hennepin-demand-live.png" alt="Hennepin County live demand evidence: 54 and 53 reporting homes, contract HPRD 0.048 and 0.022, score 32.0." /><figcaption>Hennepin, FIPS 27053: both quarters and the score.</figcaption></figure>
<figure><img src="../screenshots/jordan-hennepin-workforce-live.png" alt="Hennepin live workforce evidence: area 33460, employment 64,490, with RN, LPN and CNA components and a shared-area warning." /><figcaption>Hennepin: the complete regional employment estimate.</figcaption></figure>
</div>

### Ramsey County: demand and workforce evidence

<div class="evidence-grid">
<figure><img src="../screenshots/jordan-ramsey-demand-live.png" alt="Ramsey County live demand evidence: 28 homes in each quarter, contract HPRD 0.230 and 0.149, score 40.1." /><figcaption>Ramsey, FIPS 27123: different county demand.</figcaption></figure>
<figure><img src="../screenshots/jordan-ramsey-workforce-live.png" alt="Ramsey live workforce evidence: the same area 33460 and the same 64,490 employment estimate." /><figcaption>Ramsey: the same regional workforce evidence.</figcaption></figure>
</div>

### The two-county shortlist

The live shortlist contains both counties, with both marked eligible. Its six displayed columns are county FIPS, county name, state, score, current-filter eligibility and exclusion reasons. It does not show the labor-area ID or name. The CSV includes both, and each county detail warns that shared-area estimates repeat across counties.

![Live shortlist identity and score columns: Ramsey and Hennepin](../screenshots/jordan-shortlist-identity-live.png)

![Remaining live shortlist columns: both counties eligible, with no exclusion reasons](../screenshots/jordan-shortlist-eligibility-live.png)

The two images show all six columns, split for readability. Row order is Ramsey, then Hennepin.

## 4. Reading the result for their decision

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

## 5. The verdict: prove or break

Jordan is better off with the app for initial screening than joining the public files manually. It connects county contract use with regional workforce context and makes the shared geography available in the detail panels. Start with one coordinated workforce study, keep facility follow-up separate, and use candidate and travel evidence to decide how recruiting should be organized.

The app must not be used to claim that 64,490 clinicians are available, allocate that estimate between the counties, or justify staffing commitments. Its existing detail warning helps, but the shortlist omits the shared geography at the point where Jordan reviews the two territories together. The following change would help anyone shortlisting multiple counties while preserving each county's demand, score and eligibility.

### CR-11: Show shared workforce areas in the shortlist

- **From:** Michael Duffy, 2026-11-09
- **Part:** Shortlist display and workforce interpretation
- **Evidence:** On the live app with MN selected, minimum current HPRD 0.00 and minimum reporting homes 5, I shortlisted Ramsey (27123) and Hennepin (27053). Both were eligible. Each county's evidence and the live CSV identify May 2025 OEWS area 33460 and repeat employment estimates totaling 64,490. The shortlist's six displayed columns omit the area ID and name. Adding the repeated employment values would give 128,980.
- **Change:** Show the OEWS area ID and name in the shortlist and flag counties sharing the same area and labor year. For this example, show two counties and one distinct labor area. Keep county demand, scores and eligibility separate. Any area employment summary must count the 64,490 estimate once and explain that it does not count available applicants. Counties in different areas remain separate.
- **Priority:** medium
- **Status:** open
