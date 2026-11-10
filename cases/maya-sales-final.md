# Maya Patel — verify Los Angeles facility leads before making sales calls

**Team recommendation:** use current-quarter total contract hours to order identity and account checks, starting with provider 056195, followed by 056188 and 056488. Treat 555839 as a separate high-intensity lead. Do not treat this as a verified list of buyers or call unverified contact details.

**Provenance and status:** this is a team MVP completion of the uploaded [Maya working draft](maya-sales.md), which remains unchanged. Interpretation, the contact-preparation rule, verdict and reconstructed calculations below are team additions, not Lorraine's personal conclusions. The rule is a scenario assumption, not a validated sales standard. The four supplied live screenshots have now been inspected and integrated; their visible county/provider values match the prepared-data checks. This pass inspected supplied images and did not automate the browser. It does not replace any individual Brightspace submission.

## 1. The person and the decision

Maya Patel is a constructed sales manager at a healthcare staffing agency serving skilled nursing facilities in Los Angeles County. At a November 2026 territory review, she must decide which facility leads to investigate first before possible agency-staffing calls. A poor order wastes prospecting time and can overlook a useful lead. The original draft supplied the role and within-county decision; the persona, territory and timing remain scenario assumptions.

The team completion assumes Maya first wants to investigate homes with the largest observed volume of purchased contract nursing services. She will verify identity, existing account status and the right contact before calling. Present orders and ability to serve a facility can override this historical ordering. No contacts, interviews or sales activity are claimed to have occurred.

## 2. Their real situation and alternatives

An analogous healthcare recruitment account manager role includes researching accounts, identifying staffing and hiring needs, facility outreach and recording engagements. The posting also names Salesforce and other tracking platforms [1]. This supports combining historical research with current account information; it does not validate this scenario's rule or establish Maya's employer practice.

CMS PBJ describes reported paid staffing services, including agency/contract staff, with daily census [2–3]. It can show that a reporting home used contract labor. It cannot reveal whether the home has an open order, welcomes a new agency, or offers feasible terms. OEWS counts occupational jobs across covered employers and broader labor areas [4]; it supplies no facility sales pipeline.

Maya could aggregate CMS files herself, inspect official facility information, use an authorized CRM to avoid duplicate outreach, and ask facilities about present needs. Direct data inspection offers original fields and footnotes; the app reduces the joining and aggregation work. CRM and facility conversations could change the order by revealing an existing agreement or no present interest. Those alternatives have not been carried out in this case. Names, current contacts, buying authority, approved-vendor access, candidate availability and commercial terms remain unknown.

**Verified sources and specific support:** opened for this team review on November 9, 2026 (local date).

1. **New York City Small Business Services**, [Recruitment Account Manager – Healthcare Workforce1](https://www.nyc.gov/assets/sbs/downloads/pdf/about/careers/Recruitment%20Account%20Manager.pdf), issued October 22, 2020, pp. 1–2. Supporting excerpt: “Conduct outreach to healthcare facilities by utilizing cold calling, blitzing and email”. The surrounding duties cover account research and engagements; page 2 lists tracking platforms. This is an analogous public posting, not a survey of agency sales practice.
2. **CMS**, [Staffing Data Submission Payroll Based Journal](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission), public-use-file paragraph. Supporting excerpt: “the hours nursing staff are paid to work each day, for each facility.” It also describes daily MDS-derived census. This supports the historical paid-service interpretation, not unfilled orders.
3. **CMS**, [PBJ Long-Term Care Facility Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1–1.2 and 2.2(c)–(d). Reporting includes agency/contract staff based on payroll/auditable data; hours concern paid services, with meal-time exclusions. This current definition does not independently validate earlier-period submissions.
4. **BLS**, [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), “Key concepts and definitions.” Supporting excerpt: “Employment represents the estimated number of full- and part-time jobs in an occupation.” These are jobs already held across covered industries, not available candidates or account demand.

Further source-access and correction notes are in [the team evidence log](evidence/team-case-additions.md).

## 3. The app in use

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

![Maya live default controls and source labels](screenshots/maya-live-defaults-print.png)

*Figure M1. Default-state view: HPRD minimum 0.00, five reporting homes, FULL data and both PBJ quarters / OEWS May 2025. No county is selected. The state list is partly visible. Sidebar, source-label and empty-detail regions are arranged from one original screenshot.*

![California filters and Los Angeles county totals](screenshots/maya-la-filters-totals-print.png)

*Figure M2. California only; HPRD minimum 0.00; home minimum five; Los Angeles, CA, 06037. Both quarters show 363 reporting homes. Hours, resident-days, valid/observed days and excluded-day counts match the table above. Sidebar and county-panel regions come from the same original image; the blank chart area is omitted. This is county evidence, not a linked-chart acceptance test.*

![Provider 056195 both live facility-quarter rows](screenshots/maya-provider-056195-detail-print.png)

*Figure M3. Provider 056195, county 06037: CY2025Q1 has 13,631.17 contract hours / 12,027 resident-days; CY2026Q1 has 11,693.00 / 11,989. Each row shows 90 observed days, 90 valid days, zero excluded days and coverage 1. The upper panel shows identity, quarter, resident-days and hours; the lower panel repeats provider IDs beside day/coverage columns. Both panels retain the same CY2025Q1 then CY2026Q1 row order and come from one screenshot; intervening rows are omitted.*

![Provider 555839 both live facility-quarter rows](screenshots/maya-provider-555839-detail-print.png)

*Figure M4. Provider 555839, county 06037: CY2025Q1 has 4,885.75 contract hours / 4,840 resident-days; CY2026Q1 has 5,234.50 / 4,897. Each row shows 90 observed days, 90 valid days, zero excluded days and coverage 1. The upper panel shows identity, quarter, resident-days and hours; the lower panel repeats provider IDs beside day/coverage columns. Both panels retain CY2025Q1 then CY2026Q1 row order from the same screenshot. County/filters are documented in Figure M2.*

The [capture review record](evidence/maya-live-capture-review.json) records original-image hashes, crop coordinates and the manually transcribed visible values checked against the prepared evidence.

## 4. Reading the result for their decision

**Does the measure fit the decision?** Only as contact preparation. For the constructed goal of investigating larger observed purchases first, total hours distinguish volume: 056195 has more than twice 555839's current-quarter hours. The largest HPRD belongs to 555839 because the same calculation scales hours by its smaller resident-day base. HPRD answers a staffing-intensity question, rather than how much contract service a facility purchased. The ranking switch is a total-versus-rate issue (kind 4). Neither measure counts current orders, an example of a stand-in (kind 3).

**Who is represented?** Each displayed facility-evidence row is provider/county/quarter, assembled from recorded facility-days. `src/data.py` excludes invalid identities, dates or geography and unusable census/required contract-hour values; zero hours remain valid. `src/metrics.py` aggregates RN, LPN/LVN and CNA contract hours and resident census. The retained reporting homes are not every healthcare employer. Coverage describes accepted versus observed days, not every home or calendar day that should have existed. Equal home counts do not establish an unchanged panel or explain the county's decline in hours.

**What outside the data could reverse the order?** A CRM record showing an active exclusive agency arrangement, an incorrect facility/contact identity, no present orders, or a request the agency cannot fill could remove the apparent first lead. Account status and buying authority are immediate blockers to calling. Candidate availability, rates and margin matter before any service commitment. No evidence here resolves those questions.

**What could mislead?** Calling 555839 the largest buyer because it has the highest HPRD confuses rate with volume; calling 056195 the best current prospect confuses historical volume with present willingness to buy. Reusing the county score for every facility offers no within-county ordering. Two historical quarters cannot establish a continuing sales opportunity.

**Reconstructed check:** the original draft's script, source record and CSV were not uploaded. The team wrote [check_maya_sales.py](check_maya_sales.py) and [prepared_case_evidence.py](prepared_case_evidence.py), which import no app aggregation/scoring functions. They verify the active publication's manifest, artifact/code/config hashes, unique keys and sums/ratios against its county table, then rank current provider rows. Run from the repository root:

```text
uv run python cases/check_maya_sales.py
```

The 726-row [derived facility CSV](evidence/maya-los-angeles-team-facilities.csv), [source record](evidence/maya-los-angeles-team-source-record.json) and [actual output](evidence/maya-team-check-output.txt) are explicitly team reconstructions. They establish internal consistency within the prepared evidence; they do not reconstruct raw CMS reports or attest to the draft author's claimed earlier run.

## 5. The verdict: prove or break

**Team verdict: useful for historical lead preparation, insufficient to establish the final sales-call order.** Begin identity/account verification with 056195, then 056188 and 056488 under the stated volume rule. Investigate 555839 separately if intensity is relevant to the agency's service offering. Contact only after identity, account history and current interest are checked; those actions are proposed, not completed.

Maya is better off with the assembled facility evidence than with the county score alone or manual aggregation for this preliminary task. However, the app currently stops at provider IDs. The prepared facility schema contains no names or cities. That leaves a practical handoff problem: she needs a verified account identity before reaching the right facility. Existing **CR-02, “Identify facilities by name and city for follow-up,”** addresses this gap without changing staffing totals. This team case supports that existing request rather than attributing a new request or judgment to Lorraine.

The prove-or-break result is bounded: arithmetic supports contact preparation and shows why volume and intensity must be separated. The app does not yet prove that Maya can complete a safe, useful call list from its output alone. The supplied screenshots now corroborate the selected controls, county totals and two focal provider rows. They do not verify current contacts, orders, the whole provider ranking or general browser acceptance. No agency contract, campaign or commercial commitment is justified by this case.
