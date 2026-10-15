# Auxiliary data additions for PBJ staffing decisions

The CMS Payroll-Based Journal (PBJ) data describes paid staffing hours for one nursing home on one day. It can show historical staffing and contract-hour patterns, but it cannot by itself answer either audience's full decision. This note investigates two additions: one for a Cedars-Sinai discharge planner and one for an Aya Healthcare account manager.

## 1. Cedars-Sinai: patient-matched bed availability

**Decision.** Which three nearby skilled nursing facilities should a discharge planner offer to a patient expected to leave Cedars-Sinai on Friday?

**Missing input.** PBJ does not say whether a facility has a bed available on the planned date or whether that bed can support the patient's needs. This is more decision-important than another historical staffing measure: a facility cannot be a feasible Friday option if it cannot accept the patient. CMS discharge-planning guidance also says hospitals must help patients select post-acute providers using information relevant to their goals and treatment preferences, while preserving patient choice ([CMS discharge-planning fact sheet](https://www.cms.gov/newsroom/fact-sheets/cms-discharge-planning-rule-supports-interoperability-and-patient-preferences)).

**One promising source.** A de-identified export of responses to skilled-nursing referrals from Cedars-Sinai's case-management or electronic-referral workflow. Cedars-Sinai staff would originate the referral, receiving facilities would report whether and when they could accept it, and Cedars-Sinai care-coordination staff would maintain the resulting operational record. Access to such an export has not been confirmed; it is an organization-collected source proposed for investigation, not a claim that Cedars-Sinai currently exposes these exact fields.

**What one row would represent.** One facility's response to one de-identified referral at a recorded time. Multiple facilities could therefore appear for the same referral, and a later response would supersede an earlier one rather than being treated as an independent patient.

**Likely fields.** A pseudonymous referral ID; facility's internal ID; CMS Certification Number (CCN) if maintained; response timestamp; proposed admission date; response status; bed available; weekend admission available; patient needs accepted; payer accepted; estimated travel time; and an expiration or last-confirmed timestamp. The shared project repository must not contain names, medical-record numbers, dates of birth, diagnoses, free-text clinical notes, or other protected health information.

**How to obtain and connect it.** With organizational approval, Cedars-Sinai could export only the minimum de-identified operational fields needed for the analysis. The best join to PBJ is the facility's six-character CCN, stored as `PROVNUM` in PBJ. If the referral system lacks CCN, the organization would first create and validate a facility-ID-to-CCN crosswalk; facility names alone are not safe join keys. The latest eligible referral response would be joined to the most recently available PBJ facility summary. Current availability and historical PBJ staffing must remain separately labeled because PBJ is released months after the quarter ends.

**New question made answerable.** Among nearby facilities that confirmed an appropriate Friday bed for this referral, which three have the strongest relevant historical PBJ staffing profile to present as feasible options to the patient? The output would support a patient choice conversation, not automatically place the patient or rank every facility as universally best.

**What could fail.** The internal data may be unavailable for a class project; facility responses may be stale, incomplete, or self-reported; a positive response may later be withdrawn; clinical acceptance cannot safely be reduced to a few generic flags; the facility system may not store CCN; and a crosswalk based on names may misidentify facilities. Referral-level data may also contain protected health information and require privacy, security, and organizational approvals. Even with a clean join, historical daily paid hours do not prove that the right staff will be present for this particular patient or shift.

**Synthetic prototype if access is unavailable.** The following records are entirely fictional. The deliberately non-CMS identifiers prevent them from being mistaken for real facilities or evidence.

| referral_id | facility_ccn | response_time | friday_bed | needs_accepted | payer_accepted | minutes_from_hospital | status |
|---|---|---|---:|---:|---:|---:|---|
| SYN-REF-01 | SYN001 | 2026-09-14 09:10 | yes | yes | yes | 18 | feasible |
| SYN-REF-01 | SYN002 | 2026-09-14 09:25 | no | yes | yes | 12 | unavailable |
| SYN-REF-01 | SYN003 | 2026-09-14 10:05 | yes | no | yes | 22 | clinical mismatch |

A prototype could pair `SYN001` with a small synthetic PBJ-style facility summary and demonstrate the filter-and-join workflow. It could show how an available, compatible facility reaches the comparison set, but it could not support any factual claim about Cedars-Sinai, a real patient, or a real nursing home.

## 2. Aya Healthcare: local nurse employment and wages

**Decision.** Which counties are promising candidates for an Aya Healthcare branch serving nursing homes?

**Missing input.** PBJ shows where nursing homes used contract hours, but it contains no measure of the local pool of nurses and nursing assistants or the wages Aya may have to compete with. Without labor-supply and wage context, high contract use could indicate an attractive unmet need, a market that is unusually difficult to recruit in, or both.

**One promising source.** The U.S. Bureau of Labor Statistics Occupational Employment and Wage Statistics (OEWS) metropolitan and nonmetropolitan area files. BLS publishes downloadable area-level tables annually ([OEWS data tables](https://www.bls.gov/oes/tables.htm)) and a workbook mapping counties to OEWS areas ([May 2025 area estimates and definitions](https://www.bls.gov/OES/current/oessrcma.htm)). BLS and participating state workforce agencies collect the underlying survey data from establishments. The May 2025 methodology describes OEWS as a survey of businesses and government agencies measuring occupational employment and wages ([OEWS May 2025 survey methods](https://www.bls.gov/oes/methods_25.pdf)).

**What one row represents.** One occupation in one OEWS metropolitan or nonmetropolitan area for the May 2025 estimate period. Relevant occupation codes are `29-1141` for registered nurses, `29-2061` for licensed practical and licensed vocational nurses, and `31-1131` for nursing assistants.

**Likely fields.** OEWS area code and title; area type; occupation code and title; estimated employment; employment relative standard error; jobs per 1,000 total jobs; location quotient; mean and median hourly wage; annual wage estimates; and wage relative standard error.

**How to obtain and connect it.** Download the May 2025 metropolitan/nonmetropolitan data file and its area-definitions workbook from BLS. In PBJ, preserve `STATE` and the three-character `COUNTY_FIPS` as text, attach the state's two-digit FIPS code, and construct a five-digit county code. Use the BLS definitions workbook to map each county to its OEWS area, then join the three selected occupations by OEWS area code. Aggregate PBJ to county-quarter measures such as contract nursing hours, contract share, and contract hours per resident day before attaching the area-level labor measures. Every county in the same OEWS area will inherit the same OEWS estimate, so the final table must retain both county and area identifiers.

**New question made answerable.** Which counties combine sustained nursing-home contract demand in PBJ with a sufficiently large local workforce and a wage environment that merits deeper branch research? For example, the prototype could flag counties with high contract hours but low nursing employment per 1,000 jobs as recruiting-constrained markets, while separately identifying high-demand markets with a larger recruitable base. This is a screening tool, not a profitability forecast.

**What could fail.** OEWS is annual rather than real time; its estimates are survey-based and some small-area values may be suppressed or imprecise; metro areas can span several counties or states; employment counts jobs located in the area rather than workers available for travel assignments; and the estimates cover each occupation across industries, not just nursing homes or staffing agencies. PBJ contract hours show realized use, not unfilled orders or Aya's addressable demand. The combined data still lack Aya's bill rates, recruiter capacity, competitors, operating costs, client pipeline, and licensing considerations, all of which would be needed before opening a branch.

**Synthetic fallback.** Real OEWS data are publicly available, so synthetic labor-market evidence is unnecessary. If a prototype is built before the BLS files are connected, any placeholder area, employment, or wage values must be labeled `synthetic` and used only to test the county-to-area join and scoring logic.

## Boundaries for interpretation

- Join PBJ facility data using `PROVNUM`, never `PROVNAME`.
- Treat `PROVNUM` and FIPS components as text so leading zeros survive.
- Drop or separately handle zero-census days before calculating hours per resident day.
- Describe PBJ's population as homes that reported plausible staffing; CMS exclusions mean it is not every U.S. nursing home.
- Do not claim that either addition proves causation, quality for an individual patient, market profitability, or the actual practices of Cedars-Sinai or Aya Healthcare.
- Validate both audience decisions with the organizations or credible documentation before treating the illustrative examples as confirmed operating decisions.
