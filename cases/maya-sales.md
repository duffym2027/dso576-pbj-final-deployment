# Case: Maya Patel — Which Los Angeles facilities should a staffing-agency sales manager contact first?

**Working case for Lorraine.** The user selected the agency-sales-manager / within-county facility-contact decision. Maya and Los Angeles are proposed scenario details. This is a separate decision from Sophia’s county prioritization and Alex’s Napa recruiting feasibility. Their files were inspected on the fetched team branches; team agreement on this claim is still unconfirmed. No case has been pushed.

**Status:** sources, live county/provider evidence and arithmetic check prepared; the author’s interpretation and verdict are pending. Do not submit this working file as a finished case.

## 1. The person and the decision

Maya Patel is a constructed persona: a sales manager at a healthcare staffing agency that serves skilled nursing facilities in Los Angeles County, California. In November 2026 she must choose which facilities to contact first about possible agency staffing. A poor call order consumes prospecting time on homes that may have no current interest, while overlooking others that might. The role and decision were selected by the author; the name, county and timing are scenario assumptions for review.

## 2. Their real situation and alternatives

An analogous healthcare recruitment-account-manager posting published by New York City Small Business Services describes account research, identifying staffing and hiring needs, facility outreach, and recording employer engagements. It also lists CRM platforms such as Salesforce among relevant tools [1]. This supports a workflow combining historical account research with current relationship information; it does not establish Maya’s exact employer practice or a validated call-selection rule.

CMS states that PBJ public-use data contain hours nursing staff are paid to work each day at each facility [2]. Those historical observations can be investigated alongside agency account records and direct conversations about present needs. Alternatives include aggregating the CMS files directly, consulting the agency CRM for existing relationships and prior contacts, and asking facilities about current requirements. Those are proposed sources to consult; no CRM records or actual facility conversations have been obtained for this case. Current orders, procurement arrangements, contact identities, bill rates, margins and the agency’s ability to fill a request are outside the supplied evidence. The author must decide which of those omissions matters most to Maya’s call order.

**Sources opened November 9, 2026:**

1. **New York City Small Business Services**, [Recruitment Account Manager – Healthcare Workforce1](https://www.nyc.gov/assets/sbs/downloads/pdf/about/careers/Recruitment%20Account%20Manager.pdf), issued October 22, 2020, pp. 1–2. Supporting excerpt: “Conduct outreach to healthcare facilities by utilizing cold calling, blitzing and email”. An analogous role, rather than a survey of nursing-home agency sales practice.
2. **CMS**, [Staffing Data Submission Payroll Based Journal (PBJ)](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission). Supporting sentence: “The file includes the hours nursing staff are paid to work each day, for each facility.” This defines what is observed, not available orders.
3. **CMS**, [PBJ Long-Term Care Facility Policy Manual, version 2.8, August 2026](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1–1.2 and 2.2. Supporting excerpt: “including information for agency and contract staff”. Defines reporting scope and employee/contract distinctions; it does not independently validate earlier-period records.
4. **BLS**, [OEWS Handbook of Methods: Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm). Supporting sentence: “Employment represents the estimated number of full- and part-time jobs in an occupation.” These are jobs, with no facility-specific sales pipeline.

More precise source scope and limitations are retained in [source notes](evidence/maya-sources.md).

## 3. The app in use

**Live link:** [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/).

**Walkthrough being captured:** select California; retain minimum current-quarter contract HPRD 0.00 and minimum reporting homes 5; select Los Angeles County (06037); inspect County evidence and expand Facility evidence by quarter. Compare the two PBJ quarters and investigate individual provider IDs.

**Live observation already verified:** the public app opens in Chrome and identifies itself as FULL data, PBJ CY2025Q1/CY2026Q1 and OEWS May 2025. It describes itself as county screening for recruiting research and client calls. The live Los Angeles panel was then selected and verified against the prepared figures below: it displays HPRD rounded to 0.099 and 0.071, the same total hours, resident-days and 363 reporting homes in both quarters. The source code and observed expanded facility table have provider IDs and no facility names or cities.

![Live public app at its default settings, before selecting California or Los Angeles](screenshots/maya-live-defaults.png)

The default screenshot records the live source/period labels and initial controls; it is not evidence of a selected Los Angeles result.

![California filters and live Los Angeles quarterly totals; two crops from one unaltered live screenshot](screenshots/maya-la-filters-totals.png)

The figure arranges the sidebar and selected-county panel from one real screenshot; the original is retained as `maya-la-county.png`.

![Live facility table header and provider 056195 in both quarters](screenshots/maya-provider-056195-detail.png)

The crop preserves the table header and both quarterly rows; the full screenshot is retained.

![Live facility table header and provider 555839 in both quarters](screenshots/maya-provider-555839-detail.png)

The table is shown in its actual fullscreen mode. The figure combines its header and the two relevant rows from the same screenshot; omitted intervening rows are not part of the comparison. `county_fips=06037` identifies Los Angeles. The full screenshot is retained.

**Prepared evidence:** the fetched integration branch’s published county table reports 363 valid reporting homes in each quarter. CY2025Q1 has 293,278.06 contract hours / 2,957,140 resident-days = 0.099176251378 HPRD. CY2026Q1 has 208,456.77 hours / 2,953,193 resident-days = 0.070586910507 HPRD. These values were recalculated in this session from that branch’s facility-quarter artifact, not copied from an earlier audit.

## 4. Reading the result for their decision

**Author’s interpretation pending.** The following is a technical evidence bank and candidates to consider, rather than completed answers or an adopted call order.

**Does the number measure what this person cares about? — evidence to use:**

- The app’s county score is shared by the county, so it cannot distinguish facilities within Los Angeles. The facility table instead supplies provider-level total hours and resident-days.
- Kind 4, total or rate, is a candidate issue. The calculation below shows different facility leaders under those measures. Which measure fits Maya’s goal is the author’s choice.
- Kind 3, the real thing or a stand-in, is another candidate: CMS paid hours are historical staffing activity. Present willingness to buy from Maya’s agency has not been observed.

| CY2026Q1 provider ID | Contract hours | Resident-days | Derived contract HPRD | Rank by hours |
|---|---:|---:|---:|---:|
| 056195 | 11,693.00 | 11,989 | 0.975311 | 1 |
| 056188 | 9,027.64 | 13,397 | 0.673855 | 2 |
| 056488 | 7,934.56 | 22,233 | 0.356882 | 3 |
| 555839 | 5,234.50 | 4,897 | 1.068920 | 10 |

All four listed providers have 90 valid / 90 observed days in CY2026Q1. That counter is not a validation of their reports or proof of complete market coverage. The rates above were derived by the check script; the live facility table does not display a facility HPRD column in the inspected source code.

**Who is in the rows, and who is not? — technical answer:** raw rows are facility-days. The app aggregates RN, LPN and CNA contract hours and census to provider/county/quarter; the facility evidence is one row per provider/county/quarter. It excludes invalid identities/dates/geography and nonpositive or invalid census, plus missing, negative or nonfinite required contract-hour values. Zero contract hours are retained. PBJ here describes reporting nursing facilities, not every healthcare employer. The app’s retained observations do not identify every facility/day absent from the original public data. CY2025Q1 has 32,565 valid / 32,670 observed facility-days; CY2026Q1 has 32,670 / 32,670. These are prepared-data counters, not an independent population-completeness audit.

**What outside the data matters? — candidates to assess:** current staffing orders, current agency contracts and buying authority, account-contact history, an approved-vendor relationship, the agency’s available candidates and commercial terms. None was independently obtained in this case. The author must explain which omission would change this particular decision.

**What could Maya wrongly conclude? — question for the author:** would treating the highest HPRD, the largest total, or the county score as a list of the best current sales prospects lead her to the wrong call order? Use the comparison above and explain why the chosen measure does or does not fit her goal.

**Code behind the numbers:** fetched integration commit `c68d54da1f7bbc446b65359672273e6b6115fe71`. `src/metrics.py`, lines 21–50, sums the three contract-hour fields and census before division; `src/views.py`, lines 129–162, displays county evidence and the provider-quarter table; `src/contracts.py` specifies the table fields. The remote implementation differs from the older untracked local app. No local app was substituted for the live one.

**Executed check:** from the team repo, `uv run python cases/check_maya_sales.py` is the student-facing reproduction command. In this session the repo’s existing interpreter was used: `.venv/bin/python cases/check_maya_sales.py`.

```text
CY2025Q1: homes=363; H=293278.06; R=2957140; HPRD=0.099176251378
valid/observed days=32565/32670
CY2026Q1: homes=363; H=208456.77; R=2953193; HPRD=0.070586910507
valid/observed days=32670/32670
PASS: unique facility-quarter keys; both quarterly totals, rates and reporter counts reconcile to the fetched county evidence.
```

The full runnable [check](check_maya_sales.py), [output](evidence/maya-check-output.txt), [facility evidence](evidence/maya-los-angeles-facilities.csv), and [source-artifact record](evidence/maya-source-record.json) accompany this file. It checks prepared-data consistency, not raw-CMS correctness or present orders. It imports no app calculation modules.

## 5. The verdict: prove or break

**Author’s verdict pending.** Explain whether Maya is better off using this app alongside the alternatives in part 2, what it can justify, and what she must not use it for. Then defend the app for that limited decision or choose a supported change request.

**Candidate improvement already logged by the team:** Grant’s CR-02, “Identify facilities by name and city for follow-up,” is open on the integration branch. It requests verified names, cities and official profile links joined by provider ID without changing staffing totals. The inspected facility-table schema has IDs but no names/cities. If the live walkthrough confirms that this prevents Maya’s follow-up, the author can reference that existing request and explain its relevance rather than create a duplicate. This is a candidate finding, not an adopted verdict.

**Remaining before a final memo/PDF:** author selects and explains the measure, omissions and verdict; polish into a separate final memo; export and inspect the PDF. No request has been appended to the local change log because it conflicts with the newer team log and the author has not selected a finding.

## Preparation notes

The public app was inspected in a temporary headless Chrome session. A live facility-table CSV download was attempted but no download event completed; no downloaded CSV is claimed. Complete facility rankings therefore come from the fetched deployment artifact, while live screenshots corroborate selected displayed figures. The pull fetched newer team branches but could not merge because it would overwrite the local untracked `change-requests.md`; both versions were preserved. No branch switch, commit or push was performed.
