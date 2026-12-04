# Nurse Market Explorer — final validation

Nurse Market Explorer helps a nursing staffing agency decide where to spend recruiting research and client-call time. It combines county contract-staffing observations, regional workforce estimates, and named facility evidence into a reviewable research shortlist. It does not establish current vacancies, available recruits, agency margins, or branch feasibility.

This report documents the final product, including five different decisions, the complete opening ranking, an independent original-source check, and observed tests and hardening. The people and internal research rules in the cases are constructed scenarios; source definitions and observed values are distinguished from those assumptions.

[Open the final live app](https://dso576-nurse-market-final.streamlit.app/). The team final branch is `final/team-integration-20261203`; the public host follows `duffym2027/dso576-pbj-final-deployment`, branch `main`, containing the same application and checked release `4bc1c22c8feb4084ee35c01ce894e40791bd44601de82945865441ef0fe50c50`. The root README launches the app and all automated tests from the submitted ZIP. The root `demo.mp4` is a new, AI-narrated recording of the actual final public app, including the real browser address bar.

## 1. Design

### User, task, and evidence

The intended user is a staffing-agency account manager screening nursing-home territories before committing recruiting and sales effort. The cases also cover market analysis, regional recruiting research, sparse-county screening, and within-county lead preparation. These are research decisions, not an automatic investment recommendation. BLS describes compensation, recruiting packages and site selection among employer uses of occupational statistics: [OEWS overview](https://www.bls.gov/oes/handout.htm). That supports the information need, not the assumed decision thresholds.

CMS PBJ records paid staffing hours and resident census. Contract hours can include direct contracts with homes, not just agency work. Our H is RN + LPN/LVN + CNA contract hours, excluding director-of-nursing and administrative nursing, trainees, medication aides, and the separate non-nurse file. This consistent three-occupation scope matches the labor-market screen; it is not total nursing staffing. [CMS PBJ data and documentation](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission) defines the source. Neither observed contracts nor a zero report establishes current unfilled orders.

OEWS employment is jobs across surveyed employers, not available applicants or nursing-home-only staffing. Wages are all-employer occupation/area median hourly wages; benefits and premium pay are excluded, and self-employed workers are outside the survey. Shared labor-area estimates repeat across counties. [BLS concepts](https://www.bls.gov/opub/hom/oews/concepts.htm) and [May 2025 area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm) support these interpretations.

### Why these features and weights

The opening defaults select every loaded state, a zero current-quarter minimum and five reporting homes in each quarter. All states reveal the national research list without requiring a first click; zero avoids inventing a commercial demand cutoff and retains explicitly marked zero use. Five reporters limits the most fragile county comparisons while allowing users to inspect smaller groups with a warning. It is a product assumption, not a publisher reliability rule. The fixed CY2025Q1/CY2026Q1 pair compares the same season a year apart; May 2025 OEWS is a single consistent workforce vintage rather than a claim about today's available workers.

State and minimum-rate/home filters narrow a research territory. Map, scatterplot and ranked-table selection lead to the same county evidence. The evidence exposes quarterly hours, resident-days, reporting homes, valid/observed days, buying-home counts, concentration, names and cities, workforce measures and missingness. A session shortlist preserves both eligible and subsequently excluded counties, with readable reasons and CSV/source-JSON exports.

The map supports territory location; the scatterplot exposes the relationship between contract use and workforce concentration; the descending score table gives an exact ordered alternative to selecting small shapes. Ties use current-quarter HPRD and then county FIPS for reproducible order. HPRD divides by resident-days so a large county is not preferred solely for its size; total hours and buying-home concentration remain visible to judge scale. The eight-decimal input and six-decimal rate display prevent a small positive threshold or rate from appearing as zero. Session-only shortlists avoid requiring agency users to create accounts or upload confidential CRM data; CSV plus source JSON provides a portable handoff instead.

We considered a profitability forecast, automated recruiting recommendation, and a county-level count of available nurses, but did not build them because PBJ/OEWS contain neither current orders and agency margins nor available candidates. License-specific rankings, a county search box and per-home started/stopped labels were also considered. The first two add research views beyond this combined three-occupation screen; the last risks treating an absent report as a buying decision. Facility rows by quarter, explicit reporting statuses, and three existing selection routes meet the present research task without those claims.

For each county and quarter, HPRD = sum(valid RN + LPN/LVN + CNA contract hours) / sum(resident census on those same valid days). The lower of the two quarterly rates is used for demand. Supply density is the sum of the three occupations' jobs per 1,000. Each component becomes its ascending national percentile: 100 × (average rank − 1)/(n − 1), with average ranks for ties and 50 for a singleton. Score = sqrt(demand percentile × supply percentile). The reference is fixed before filters, so narrowing the territory cannot manufacture a better score.

Equal geometric weighting is specific to the account manager's two needs: evidence of historical buying and a workforce base to investigate for recruitment. With no validated conversion from either input to commercial return, giving both the same exponent avoids assuming either need should dominate. The geometric form penalizes imbalance. This is an explicit screening assumption, not a learned weight or estimated success probability. The score can be positive when observed demand is zero because tied zeros receive a positive average percentile; quarter-specific zero indicators therefore accompany the score. A zero is never silently converted to missing or omitted from the reference.

Five reporting homes is a product screening caution, not a statistical confidence threshold. Buyer counts and concentration answer a different question: nine reporters can still mean only two buying homes. A county-specific warning follows sparse evidence in the ranking, map/scatter, detail and retained shortlist, including outside-filter context. Missing wages remain plain-language unavailable values and do not disqualify otherwise scorable counties. Missing required workforce estimates do.

### Named alternatives and when switching is useful

[PBJ320](https://www.pbj320.com/data-sources) combines PBJ with CMS provider information and supports facility, ownership/chain, state and staffing comparisons. It is better for a user investigating facility ownership, ratings, and staffing history, or seeking a newer published period. For our territory decision, Nurse Market Explorer assembles a narrower county contract-only, matched-quarter screen with OEWS workforce context and an exportable research shortlist. We do not claim PBJ320 lacks all related comparisons.

[NursingHome411](https://nursinghome411.org/data/staffing/staffing-q1-2026/) publishes staffing files with employee/contract detail and broader staffing-quality context, including weekend and turnover measures. It better serves a resident advocate or analyst asking about staffing adequacy and quality. A staffing-agency account manager currently downloading those files and separately joining BLS data has a reason to switch to our app for this first county research screen: the join, two-quarter evidence, named buying homes and shortlist are already together. No measured time saving or superiority for every user is claimed.

Direct facility conversations, the agency CRM, job postings and candidate records remain better sources for current orders, buying authority, relationship history and recruit availability. The app deliberately leaves these questions for follow-up. Counties are not validated commuting catchments. Comparing first quarters reduces seasonal mismatch but does not establish continuous demand between them; the selected vintages are fixed for a reproducible year-apart comparison, not presented as the latest CMS release.

## 2. Five realistic decision cases

All case screenshots below were captured from the final anonymous public URL after deployment. Each controls/detail pair retains actual browser pixels; it does not redraw numbers. The full original screen captures are adjacent in `evidence/final-integration/browser-live/`. Numeric tables use original-source calculations verified against the final app. Each case ends with a next action and distinguishes assumed research gates from source facts.

Original case contributors: Grant Woolf (Alex), Yanfei/Helen Li (Sophia), Michael Duffy (Jordan), Deven Iyer (Priya), and Lorraine Wangsawidjaja (Maya, completed by the team). This edition integrates the team fixes and new verification; original case files remain as history.

### Alex Rivera — a bounded Napa compensation study

Alex is an account manager already assigned to Napa, not a manager choosing the highest-ranked California county. The assumed choice is to spend up to two hours checking compensation and buyer access, or set the territory aside. His assumed gate is at least five reporting homes and positive observed contract use in both quarters, plus interpretable workforce evidence. The five-home gate and two-hour budget are scenario assumptions, not source-established standards.

**Selections:** CA; current-quarter minimum 0.00000000; reporting-home minimum 5. PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.

**Napa (06055) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 17,175.46 | 22,744.63 |
| Resident-days | 43,544 | 44,362 |
| Hours / resident-day | 0.394439 | 0.512705 |
| Reporting homes | 6 | 6 |
| Buying homes | 5 | 5 |
| Largest buyer share (%) | 71.1 | 77.9 |
| Valid / observed facility-days | 540 / 540 | 540 / 540 |

Score 37.77 / 100; lower quarterly rate 0.394439; supply density 30.163 jobs / 1,000; shared-area employment 2,350 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Napa](evidence/final-integration/browser-live/alex-06055-controls.png)

![Final live detail: Napa](evidence/final-integration/browser-live/alex-06055-detail.png)

*Final public-app capture: Napa, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Interpretation, verdict and next action.** Napa passes this limited gate: six reporters and five positive-hour buyers in each quarter, positive rates, and available employment/density estimates. Missing RN median pay does not become zero or a reason to invent a wage. The largest buyer is provider 555095, VETERANS HOME OF CALIFORNIA - YOUNTVILLE, in Yountville; its dominance makes procurement access a material question. A state home may buy through formal procurement, which must be verified rather than assumed to be accessible through a sales call. Advance only to the bounded study: compare current advertised terms, ask recruiters about candidate availability and verify that buyer’s procurement route. No campaign, bill rate, or branch investment follows from this screen. The combined evidence is more useful for that next investigation than a county score alone; current contacts and market access remain outside the data. [California DGS’s State Contracting Manual, Volume 1](https://www.dgs.ca.gov/OLS/Resources/Page-Content/Office-of-Legal-Services-Resources-List-Folder/State-Contracting) documents the state non-IT services contracting process. It supports the need to check a procurement route; it does not establish a current award, an open solicitation or this agency’s access.

**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.

### Sophia Chen — prioritize a focused buyer investigation

Sophia is a market analyst choosing whether Olmsted MN or Lauderdale MS should receive the first contract-buyer investigation. Her current-quarter HPRD minimum of 0.55 is an assumed internal screen, not a CMS or BLS benchmark. She requires five reporting homes in both quarters. Direct CMS analysis and the named alternatives above could answer staffing questions, but the app lets her inspect the reporting base and buying concentration before deciding.

**Selections:** MN / MS; current-quarter minimum 0.00000000; reporting-home minimum 5. Sophia first inspects both counties at zero, then applies her assumed 0.55000000 gate in the final Lauderdale capture. PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.

**Olmsted (27109) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 20,323.43 | 18,571.11 |
| Resident-days | 33,771 | 34,674 |
| Hours / resident-day | 0.601801 | 0.535592 |
| Reporting homes | 8 | 8 |
| Buying homes | 8 | 7 |
| Largest buyer share (%) | 29.3 | 32.9 |
| Valid / observed facility-days | 720 / 720 | 720 / 720 |

Score 96.09 / 100; lower quarterly rate 0.535592; supply density 69.244 jobs / 1,000; shared-area employment 8,510 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Olmsted](evidence/final-integration/browser-live/sophia-27109-controls.png)

![Final live detail: Olmsted](evidence/final-integration/browser-live/sophia-27109-detail.png)

*Final public-app capture: Olmsted, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Lauderdale (28075) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 28,004.35 | 32,488.07 |
| Resident-days | 55,007 | 55,539 |
| Hours / resident-day | 0.509105 | 0.584960 |
| Reporting homes | 9 | 9 |
| Buying homes | 3 | 2 |
| Largest buyer share (%) | 59.5 | 53.7 |
| Valid / observed facility-days | 810 / 810 | 810 / 810 |

Score 93.50 / 100; lower quarterly rate 0.509105; supply density 56.181 jobs / 1,000; shared-area employment 6,950 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Lauderdale](evidence/final-integration/browser-live/sophia-lauderdale-28075-controls.png)

![Final live detail: Lauderdale](evidence/final-integration/browser-live/sophia-lauderdale-28075-detail.png)

*Final public-app capture: Lauderdale, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Interpretation, verdict and next action.** Lauderdale passes the assumed current-quarter 0.55 gate; Olmsted does not. This does not demonstrate a broad Lauderdale opportunity: only two of its nine current-quarter reporters buy contract hours, against seven of eight in Olmsted. Lauderdale’s two buyers, Reginald P White Nursing Facility and James T Champion in Meridian, account for all observed current-quarter purchases. A few state-home purchasing arrangements can therefore explain the county result. Sophia prioritizes checking those two buyers’ current procurement access, not a county-wide campaign, and retains Olmsted as the broader-buyer comparison. If diversification were the objective, Olmsted could be preferable. At a 0.53 minimum both pass; at 0.55 only Lauderdale passes; at 0.59 neither passes. The verdict depends on the stated research rule and must be revisited if that rule changes. The prior quarter reverses the ordering: Olmsted is 0.601801 HPRD and Lauderdale 0.509105. Olmsted also has the higher lower-of-two-quarter rate, 0.535592 versus 0.509105. Thus one quarter and the assumed current-quarter gate can explain Lauderdale’s selection; this is not a persistent-demand advantage. Sophia keeps only the narrow current-buyer verification step and would favor Olmsted if stability or diversification were the decision rule. Current orders and incumbent contracts are unobserved, not estimated: the CMS PBJ fields record historical staffing hours/census, not an agency CRM or active contract pipeline. [Mississippi’s state purchasing/contract resources](https://www.dfa.ms.gov/contracts) support checking the applicable purchasing route, but do not establish either home’s current eligibility or contract availability.

**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.

### Jordan Ellis — one shared workforce study

Jordan is a regional recruiting director choosing one coordinated workforce study for Hennepin and Ramsey or two separate studies. The choice and research budget are assumed. BLS county-area definitions place both counties in area 33460; the app’s area label and shared-estimate warning are the evidence for avoiding duplicate workforce totals. Candidate records and recruiter conversations would be better for actual travel preferences and availability.

**Selections:** MN; current-quarter minimum 0.00000000; reporting-home minimum 5. PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.

**Hennepin (27053) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 21,139.77 | 9,692.72 |
| Resident-days | 436,729 | 436,775 |
| Hours / resident-day | 0.048405 | 0.022192 |
| Reporting homes | 54 | 53 |
| Buying homes | 21 | 19 |
| Largest buyer share (%) | 19.4 | 18.8 |
| Valid / observed facility-days | 4860 / 4860 | 4770 / 4770 |

Score 32.03 / 100; lower quarterly rate 0.022192; supply density 33.043 jobs / 1,000; shared-area employment 64,490 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Hennepin](evidence/final-integration/browser-live/jordan-27053-controls.png)

![Final live detail: Hennepin](evidence/final-integration/browser-live/jordan-27053-detail.png)

*Final public-app capture: Hennepin, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Ramsey (27123) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 44,378.64 | 28,945.19 |
| Resident-days | 193,340 | 193,871 |
| Hours / resident-day | 0.229537 | 0.149301 |
| Reporting homes | 28 | 28 |
| Buying homes | 15 | 17 |
| Largest buyer share (%) | 19.1 | 18.3 |
| Valid / observed facility-days | 2520 / 2520 | 2520 / 2520 |

Score 40.12 / 100; lower quarterly rate 0.149301; supply density 33.043 jobs / 1,000; shared-area employment 64,490 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Ramsey](evidence/final-integration/browser-live/jordan-27123-controls.png)

![Final live detail: Ramsey](evidence/final-integration/browser-live/jordan-27123-detail.png)

*Final public-app capture: Ramsey, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Interpretation, verdict and next action.** Both counties repeat the same 64,490-job, three-occupation regional estimate. Adding them would double-count the same complete area estimate, not discover 128,980 distinct local workers. Their county contract rates and facility evidence remain separate. Jordan commissions one shared regional workforce study, with separate facility follow-up by county. Next, map actual candidates’ locations, availability and travel preferences and ask facilities about current orders. The shared area is an administrative statistical region, not proof of a single practical recruiting catchment. The shortlist now exposes the common area so this mistake is visible at handoff.

**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.

### Priya Nair — reject a one-home county campaign

Priya is a territory-screening manager deciding whether Mingo’s high rate justifies a county campaign. Her ordinary five-home gate is an assumed research policy. She temporarily lowers the displayed minimum to one only to diagnose the excluded county; that is not approval to relax the policy. CMS observations identify one home, provider 515069, in each quarter. No source says it represents a diversified county market.

**Selections:** WV; current-quarter minimum 0.00000000; reporting-home minimum 1. PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.

**Mingo (54059) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 16,265.25 | 18,763.73 |
| Resident-days | 6,640 | 6,959 |
| Hours / resident-day | 2.449586 | 2.696326 |
| Reporting homes | 1 | 1 |
| Buying homes | 1 | 1 |
| Largest buyer share (%) | 100.0 | 100.0 |
| Valid / observed facility-days | 90 / 90 | 90 / 90 |

Score 86.45 / 100; lower quarterly rate 2.449586; supply density 46.437 jobs / 1,000; shared-area employment 3,530 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Mingo](evidence/final-integration/browser-live/priya-54059-controls.png)

![Final live detail: Mingo](evidence/final-integration/browser-live/priya-54059-detail.png)

*Final public-app capture: Mingo, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*

**Interpretation, verdict and next action.** The high rate rests on one home: 16,265.25 / 6,640 and 18,763.73 / 6,959 give about 2.449586 and 2.696326 hours per resident-day. Each quarter has 90 valid / 90 observed days, which does not repair the one-buyer concentration. The county-specific small-home warning remains visible after lowering the minimum. Priya keeps the ordinary five-home gate and rejects a county-wide recruiting campaign on this evidence. A facility-specific conversation may be appropriate if independently assigned, but present interest and candidate supply must be checked. She is better off seeing the source concentration than interpreting a high county rate as a broad opportunity.

**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.

### Maya Patel — prepare named Los Angeles leads

Maya is a sales manager deciding which Los Angeles facilities to verify first before possible calls. Her assumed rule orders identity/account checks by current-quarter observed contract hours, not HPRD or county score. This is a lead-preparation rule, not a prediction of sales. The agency CRM and direct conversations remain necessary for current contacts, buying authority, incumbent contracts and present orders.

**Selections:** CA; current-quarter minimum 0.00000000; reporting-home minimum 5. PBJ CY2025Q1 / CY2026Q1 and OEWS May 2025 remain fixed.

**Los Angeles (06037) — units and reporting base.**

| Measure | CY2025Q1 | CY2026Q1 |
| --- | --- | --- |
| Contract hours | 293,278.06 | 208,456.77 |
| Resident-days | 2,957,140 | 2,953,193 |
| Hours / resident-day | 0.099176 | 0.070587 |
| Reporting homes | 363 | 363 |
| Buying homes | 168 | 144 |
| Largest buyer share (%) | 4.8 | 5.6 |
| Valid / observed facility-days | 32565 / 32670 | 32670 / 32670 |

Score 27.25 / 100; lower quarterly rate 0.070587; supply density 29.663 jobs / 1,000; shared-area employment 186,040 jobs. These are screening measures, not present demand or recruit counts.

![Final live controls: Los Angeles](evidence/final-integration/browser-live/maya-06037-controls.png)

![Final live detail: Los Angeles](evidence/final-integration/browser-live/maya-06037-detail.png)

*Final public-app capture: Los Angeles, settings stated above. Full-screen, buyer and facility captures are in the same evidence folder.*


| Provider | Name and city | Current hours | Resident-days | Hours / resident-day |
| --- | --- | --- | --- | --- |
| 056195 | LA BREA REHABILITATION CENTER, LOS ANGELES | 11,693.00 | 11,989 | 0.975311 |
| 056188 | LONG BEACH CARE CENTER, INC, LONG BEACH | 9,027.64 | 13,397 | 0.673855 |
| 056488 | SUNNYSIDE NURSING CENTER, TORRANCE | 7,934.56 | 22,233 | 0.356882 |
| 555839 | DREIER'S NURSING CARE CENTER, GLENDALE | 5,234.50 | 4,897 | 1.068920 |

**Interpretation, verdict and next action.** Provider 056195 leads current-quarter observed volume at 11,693.00 hours, followed by 056188 at 9,027.64 and 056488 at 7,934.56. Provider 555839 has the highest rate among these focal leads, 1.068920, but only 5,234.50 hours: intensity and purchase volume answer different questions. The app now supplies quarter-specific names and cities, making identity verification possible. Provider 056188 has no record in the earlier PBJ file; its earlier purchases are unavailable, not zero, and no opening/closure explanation is inferred. Maya checks the top-volume identities and CRM history first, then verifies current interest before calls. The app improves historical contact preparation but cannot establish the final sales-call order or that the agency can fill an order. The first-place lead changes with the quarter: in CY2025Q1, provider 056488 bought 14,181.91 hours, exceeding 056195’s 13,631.17. Maya retains 056195 first only for the explicitly current-quarter verification queue and checks 056488 as a substantial repeat buyer; she does not claim one home is the stable largest purchaser. PBJ has no CRM contacts, incumbent-contract expiry dates or current order records, so those factors have no observable values in these files. Their verification is an assumed agency next step, not evidence that a sale is accessible.

**Sources and limits of the decision:** CMS PBJ paid-hour/resident-census definitions and BLS all-employer/area definitions cited in section 1 establish the meaning and population of the observations. All budgets, gates, assignments and priorities stated in this case are explicit scenario assumptions. No actual client interview, CRM review, procurement confirmation or facility conversation is claimed. The original-source check in section 3 verifies the arithmetic, not current commercial opportunity.

## 3. Main results and independent original-source verification

The main opening result is the complete ordered 717-county list, its score, current-quarter contract rate, both-quarter reporting-home counts and quarter-specific contract-use indicators. Cases and the video also rely on quarterly contract hours, resident-days, rates, lower-of-two demand, workforce density and employment, percentiles, coverage, buying-home counts/concentration, shared-area identity, and the named facility totals. Missing values and reporting base are part of their meaning.

`scripts/check_original_results.py` imports no application modules or aggregation/scoring helpers. It verifies the original files' hashes, reads the original CMS CSVs, BLS Excel workbooks and Census shapefiles, and calculates its own county mapping, valid-day totals, rates, workforce measures, tie-aware percentiles and ranking before reading application output. It uses the committed teammate-reviewed address labels as explicit external corrections. It reads the app tables only at the comparison stage. The README gives its runnable command; original downloads are required for this additional audit, not for the ordinary app or automated tests.

**Get the original inputs and run the check.** Obtain the two full Daily Nurse Staffing CSVs from the CMS PBJ source linked in section 1. Obtain May 2025 OEWS area estimates and area definitions from BLS, and the 2025 US county/state TIGER archives from Census. The release's `source_manifest.json` records the exact publisher URLs and complete checksums; `evidence/final-integration/original-input-acquisition.json` records retrieval attempts and the successful original downloads. Put the unchanged originals in `data/raw/`. From the repository root, run this single command (substitute paths only if stored elsewhere):

```text
uv run python -X utf8 scripts/check_original_results.py --pbj "CY2025Q1=data/raw/PBJ_dailynursestaffing_CY2025Q1.csv" --pbj "CY2026Q1=data/raw/PBJ_dailynursestaffing_CY2026Q1.csv" --raw-dir data/raw
```

The saved check output, `evidence/final-integration/original-results-check.json`, reports:

```json
{"status":"PASS","independently_scored_counties":2792,
 "opening_ranked_counties":717,"all_county_rows":3223,
 "compared_facility_rows":29038,"full_rank_order_equal":true,
 "max_numeric_difference":1.1641532182693481e-10}
```

The check covers all 3,223 county rows, all 2,792 scores, all 717 opening positions, all 29,038 facility-quarter rows and their quarter-source identities. Maximum numeric discrepancy is 1.1642e-10, due to floating-point summation order. No ranking or eligibility discrepancy remains. Appendix A prints the entire opening list with independent and app values beside one another. The accompanying `opening-comparison.csv` contains paired full-precision values and differences for all opening measures, including hours, resident-days, lower-of-two demand and percentiles.

### Case values beside the final app


| Case / quarter | Check hours | App hours | Check HPRD | App HPRD |
| --- | --- | --- | --- | --- |
| Napa CY2025Q1 | 17,175.46 | 17,175.46 | 0.394439 | 0.394439 |
| Napa CY2026Q1 | 22,744.63 | 22,744.63 | 0.512705 | 0.512705 |
| Olmsted CY2025Q1 | 20,323.43 | 20,323.43 | 0.601801 | 0.601801 |
| Olmsted CY2026Q1 | 18,571.11 | 18,571.11 | 0.535592 | 0.535592 |
| Lauderdale CY2025Q1 | 28,004.35 | 28,004.35 | 0.509105 | 0.509105 |
| Lauderdale CY2026Q1 | 32,488.07 | 32,488.07 | 0.584960 | 0.584960 |
| Hennepin CY2025Q1 | 21,139.77 | 21,139.77 | 0.048405 | 0.048405 |
| Hennepin CY2026Q1 | 9,692.72 | 9,692.72 | 0.022192 | 0.022192 |
| Ramsey CY2025Q1 | 44,378.64 | 44,378.64 | 0.229537 | 0.229537 |
| Ramsey CY2026Q1 | 28,945.19 | 28,945.19 | 0.149301 | 0.149301 |
| Mingo CY2025Q1 | 16,265.25 | 16,265.25 | 2.449586 | 2.449586 |
| Mingo CY2026Q1 | 18,763.73 | 18,763.73 | 2.696326 | 2.696326 |
| Los Angeles CY2025Q1 | 293,278.06 | 293,278.06 | 0.099176 | 0.099176 |
| Los Angeles CY2026Q1 | 208,456.77 | 208,456.77 | 0.070587 | 0.070587 |

**Result equivalence after UI optimization:** The original-source audit uses release `87e7d082a3f7cc0e94d1bba7d8b4ff0feee90a5dea17502eab1ec4a960e3cf5e`. The current release changes UI event scheduling, map caching and redundant chart transport metadata only. Every processing module and dependency pin is unchanged. Score/rate/buyer calculation functions are unchanged; all six artifact files, including every data table and metadata/source/quality file, are byte-identical. `scripts/verify_performance_release.py` verifies the permitted UI function changes and complete artifact hashes; `publication-equivalence.json` records the result. Clean Windows/Linux archives and final-live selections separately test the optimized UI. No calculation or data result changed.

### Individual buying-home and concentration comparisons

The cases also use individual facility figures. Each pair below is original-source calculation / value derived from the app’s saved facility evidence. An absent source record remains absent, not zero. Provider 056188’s earlier-quarter absence is explicit. Names and cities were checked against each original quarter for all 29,038 facility rows.


| Provider / quarter | Hours: check / app | Resident-days: check / app | HPRD: check / app |
| --- | --- | --- | --- |
| 555095 CY2025Q1 | 12,211.13 / 12,211.13 | 13,907 / 13,907 | 0.878056 / 0.878056 |
| 555095 CY2026Q1 | 17,725.64 / 17,725.64 | 14,650 / 14,650 | 1.209941 / 1.209941 |
| 056195 CY2025Q1 | 13,631.17 / 13,631.17 | 12,027 / 12,027 | 1.133381 / 1.133381 |
| 056195 CY2026Q1 | 11,693.00 / 11,693.00 | 11,989 / 11,989 | 0.975311 / 0.975311 |
| 056188 CY2025Q1 | absent / absent | absent / absent | absent / absent |
| 056188 CY2026Q1 | 9,027.64 / 9,027.64 | 13,397 / 13,397 | 0.673855 / 0.673855 |
| 056488 CY2025Q1 | 14,181.91 / 14,181.91 | 21,115 / 21,115 | 0.671651 / 0.671651 |
| 056488 CY2026Q1 | 7,934.56 / 7,934.56 | 22,233 / 22,233 | 0.356882 / 0.356882 |
| 555839 CY2025Q1 | 4,885.75 / 4,885.75 | 4,840 / 4,840 | 1.009452 / 1.009452 |
| 555839 CY2026Q1 | 5,234.50 / 5,234.50 | 4,897 / 4,897 | 1.068920 / 1.068920 |
| 515069 CY2025Q1 | 16,265.25 / 16,265.25 | 6,640 / 6,640 | 2.449586 / 2.449586 |
| 515069 CY2026Q1 | 18,763.73 / 18,763.73 | 6,959 / 6,959 | 2.696326 / 2.696326 |
| 25A123 CY2025Q1 | 10,924.25 / 10,924.25 | 5,702 / 5,702 | 1.915863 / 1.915863 |
| 25A123 CY2026Q1 | 17,434.56 / 17,434.56 | 5,671 / 5,671 | 3.074336 / 3.074336 |
| 25A418 CY2025Q1 | 16,674.75 / 16,674.75 | 5,565 / 5,565 | 2.996361 / 2.996361 |
| 25A418 CY2026Q1 | 15,053.51 / 15,053.51 | 5,390 / 5,390 | 2.792859 / 2.792859 |


| Case / quarter | Positive-hour buyers: check / app | Largest share (%): check / app |
| --- | --- | --- |
| Napa CY2025Q1 | 5 / 5 | 71.1 / 71.1 |
| Napa CY2026Q1 | 5 / 5 | 77.9 / 77.9 |
| Olmsted CY2025Q1 | 8 / 8 | 29.3 / 29.3 |
| Olmsted CY2026Q1 | 7 / 7 | 32.9 / 32.9 |
| Lauderdale CY2025Q1 | 3 / 3 | 59.5 / 59.5 |
| Lauderdale CY2026Q1 | 2 / 2 | 53.7 / 53.7 |
| Hennepin CY2025Q1 | 21 / 21 | 19.4 / 19.4 |
| Hennepin CY2026Q1 | 19 / 19 | 18.8 / 18.8 |
| Ramsey CY2025Q1 | 15 / 15 | 19.1 / 19.1 |
| Ramsey CY2026Q1 | 17 / 17 | 18.3 / 18.3 |
| Mingo CY2025Q1 | 1 / 1 | 100.0 / 100.0 |
| Mingo CY2026Q1 | 1 / 1 | 100.0 / 100.0 |
| Los Angeles CY2025Q1 | 168 / 168 | 4.8 / 4.8 |
| Los Angeles CY2026Q1 | 144 / 144 | 5.6 / 5.6 |

All displayed pairs agree at the shown precision; the source-check JSON retains full precision and all other case measures, including each occupation’s employment, density and wage. Buyer counts and largest-buyer shares are derived independently from the original accepted facility-days and compared with the final facility totals.

### Records behind the top of the opening list

The top three counties are Olmsted MN, Lauderdale MS and Coos NH. The audit saved actual source-day records for their two largest current-quarter buyers. The following rows expose each of the three contract-hour columns and census. Each sampled row has at least two nonzero categories: Olmsted and Lauderdale examples have zero LPN hours, while Coos examples buy LPN and CNA hours with zero RN hours. A check of RN alone would miss those Coos purchases. These are illustrative original days; the independent quarter totals use every valid day.


| FIPS | Provider | Day | Census | RN h | LPN h | CNA h |
| --- | --- | --- | --- | --- | --- | --- |
| 27109 | 245626 | 20260101 | 34 | 18.5 | 0 | 30.5 |
| 27109 | 245349 | 20260101 | 38 | 5.75 | 0 | 34.22 |
| 28075 | 25A123 | 20260101 | 63 | 40.12 | 0 | 162.69 |
| 28075 | 25A418 | 20260101 | 63 | 11.98 | 0 | 101.66 |
| 33007 | 305102 | 20260101 | 76 | 0 | 60.75 | 88.25 |
| 33007 | 30E076 | 20260101 | 51 | 0 | 16 | 44.5 |

The records show that LPN and CNA hours materially contribute; a check of RN alone would miss real purchases. Lauderdale’s concentration is visible in the state-home identities, while its nine reporters must not be read as nine buyers. Coos’s top records similarly contain substantial practical-nurse and aide hours. Original names, cities, source county codes and independently summed quarter hours are saved in `original-results-check.json`. These checks cannot establish current orders or remove CMS publication exclusions.

### Original input ledger

Exact publisher URLs are in the checked release source manifest and acquisition receipt. These are unchanged publisher files, not app exports. Downloaded/retained dates below are UTC dates recovered from filesystem creation timestamps of the actual retained originals, with full hashes rechecked. For the older CMS CSVs, this is the kept local acquisition/copy date, not an invented HTTP timestamp or the publisher’s release date. BLS/Census dates identify the retained final-integration copies. `original-download-dates.json` preserves exact creation/modification timestamps and the basis for each date. The frozen publication’s original null retrieval fields are preserved as history; this recovered ledger supplies the dated evidence.


| Original file | Downloaded / retained (UTC) | Bytes | SHA-256 (first 16) |
| --- | --- | --- | --- |
| PBJ_dailynursestaffing_CY2025Q1.csv | 2026-11-30 | 234,703,869 | 2c3df765aeb672de |
| PBJ_dailynursestaffing_CY2026Q1.csv | 2026-11-30 | 234,273,667 | 32873501edc3383e |
| oesm25ma.zip | 2026-12-04 | 39,932,338 | cc3e6fa80edf64ab |
| area_definitions_m2025.xlsx | 2026-12-04 | 127,583 | 6a0013fb0005c549 |
| tl_2025_us_county.zip | 2026-12-04 | 83,989,800 | 9c6e9d9076abce26 |
| tl_2025_us_state.zip | 2026-12-04 | 9,956,072 | 59a220888a8d9be8 |

## 4. Tests and hardening

### Automated tests, wrong-calculation evidence and portability

The normal command is `uv run python -X utf8 -m pytest -q`. All tests run from a clean archive using the committed checksum-verified test snapshot; Git, private source files and sibling repositories are not needed. The app reads its separate checked publication. The full-source audit remains a separate command because the original files are not shipped. The earlier fixed-score self-comparison was supplemented by a test of displayed filtered values with explicit expected scores; the new test fails if the view substitutes new scores.

The requested ten recorded successful cycles are listed below. Early development failures and the interrupted run are not silently counted as successful cycles. Cycles 1–2 checked the 157-test integrated release; an additional hand-worked buyer/concentration test brings the final suite to 158 tests. Final cycles check the final release. The clean-copy cycle also checks archive portability and runtime integrity. Saved JUnit XML and command outputs identify what actually ran, rather than inferring a pass from a screenshot.


| Cycle | Seconds | Publication prefix | Outcome |
| --- | --- | --- | --- |
| 1 | 221.4 | 7cb1b07c3008 | PASS |
| 2 | 281.7 | 7cb1b07c3008 | PASS |
| 3 | 262.6 | 87e7d082a3f7 | PASS |
| 4 | 217.3 | 87e7d082a3f7 | PASS |
| 5 | 265.1 | 87e7d082a3f7 | PASS |
| 6 | 266.6 | 87e7d082a3f7 | PASS |
| 7 | 201.9 | 87e7d082a3f7 | PASS |
| 8 | 200.4 | 87e7d082a3f7 | PASS |
| 9 | 377.7 | 87e7d082a3f7 | PASS |
| 10 | 337.8 | 87e7d082a3f7 | PASS |

### Clean Git-archive checks on Windows and Linux

The final review found that the Windows-built fixture stored ten nested artifact names with backslashes, which Linux treated as literal filename characters. We rewrote fixture artifact keys with portable forward slashes, updated all dependent manifest hashes and derived run IDs/pointers, and regenerated the fixture checksum. All prepared Parquet table bytes are unchanged; no application or published data file changed. `fixture-portability-fix.json` records the repair. Original publisher-path strings remain provenance text, not filesystem artifact references.

Each platform check extracted the same Git archive into a new temporary directory, then ran exactly `uv sync --locked` and `uv run python -X utf8 -m pytest -q`. Linux was Ubuntu in WSL, not a Windows Python process. The logs below are new checks of the repaired snapshot; earlier Windows-only cycle evidence does not establish Linux portability. macOS was not available and is not claimed as tested.


| Platform | Archive commit | Tests | Outcome |
| --- | --- | --- | --- |
| windows | 0b194d596eb9 | 158 | PASS |
| linux | 0b194d596eb9 | 158 | PASS |

**windows output** (`cross-platform-windows-tests.txt`):

```text
158 passed in 228.88s (0:03:48)
```

**linux output** (`cross-platform-linux-tests.txt`):

```text
158 passed in 192.09s (0:03:12)
```

The mutation runner creates isolated source copies and intentionally changes one calculation at a time. Each mutation below produces a real failed assertion, not an import, syntax or setup error. Production source is not changed. Outputs are saved under `evidence/final-integration/mutations/`.


| Wrong calculation | Failing test | Observed |
| --- | --- | --- |
| count_observed_instead_of_valid_homes | test_sums_coverage_missing_and_movers | Assertion failure; rejected |
| omit_resident_days | test_all_three_contract_occupations_and_sum_before_division | Assertion failure; rejected |
| count_zero_hour_homes_as_buyers | test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours | Assertion failure; rejected |
| divide_buyer_share_by_home_count | test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours | Assertion failure; rejected |
| omit_LPN_hours | test_all_three_contract_occupations_and_sum_before_division | Assertion failure; rejected |
| omit_CNA_hours | test_all_three_contract_occupations_and_sum_before_division | Assertion failure; rejected |
| wrong_HPRD_denominator | test_all_three_contract_occupations_and_sum_before_division | Assertion failure; rejected |
| higher_instead_of_lower_quarter | test_persistent_demand_uses_lower_unequal_quarter | Assertion failure; rejected |
| omit_supply_component | test_four_county_supply_percentiles_and_scores | Assertion failure; rejected |
| arithmetic_instead_of_geometric_score | test_four_county_supply_percentiles_and_scores | Assertion failure; rejected |
| reverse_ranked_order | test_rank_order_uses_score_then_current_rate_then_fips | Assertion failure; rejected |
| wrong_percentile_denominator | test_four_county_supply_percentiles_and_scores | Assertion failure; rejected |
| replace_filtered_scores | test_displayed_scores_are_not_recomputed_for_filtered_subset | Assertion failure; rejected |

### Actual failed-test output for each deliberately wrong calculation

These are excerpts from the saved mutation-run outputs, not hypothetical expected failures. Each named file in `evidence/final-integration/mutations/` contains the complete traceback and command result. Only isolated copies were changed.

**count_observed_instead_of_valid_homes** — `tests/test_piece5.py::test_sums_coverage_missing_and_movers`

```text
E   assert (0.0, 1, None, 1) == (0, 0, None, 1)
E     At index 1 diff: 1 != 0
E     Use -v to get more diff
1 failed in 8.51s
```

**omit_resident_days** — `tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division`

```text
E   assert 42.0 == 40.0
1 failed in 8.59s
```

**count_zero_hour_homes_as_buyers** — `tests/test_screening_calculations.py::test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours`

```text
E   AssertionError: assert {'Quarter': '...re (%)': 75.0} == {'Quarter': '...re (%)': 75.0}
E     Omitting 2 identical items, use -vv to show
E     Differing items:
E     {'Homes buying contract hours': 3} != {'Homes buying contract hours': 2}
E     Use -v to get more diff
1 failed in 5.02s
```

**divide_buyer_share_by_home_count** — `tests/test_screening_calculations.py::test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours`

```text
E   AssertionError: assert {'Quarter': '... (%)': 1500.0} == {'Quarter': '...re (%)': 75.0}
E     Omitting 2 identical items, use -vv to show
E     Differing items:
E     {'Largest buyer share (%)': 1500.0} != {'Largest buyer share (%)': 75.0}
E     Use -v to get more diff
1 failed in 5.03s
```

**omit_LPN_hours** — `tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division`

```text
E   assert 14.0 == 21.0
1 failed in 3.55s
```

**omit_CNA_hours** — `tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division`

```text
E   assert 12.0 == 21.0
1 failed in 3.94s
```

**wrong_HPRD_denominator** — `tests/test_piece5.py::test_all_three_contract_occupations_and_sum_before_division`

```text
E   assert 0.5121951219512195 == 0.525
1 failed in 3.59s
```

**higher_instead_of_lower_quarter** — `tests/test_screening_calculations.py::test_persistent_demand_uses_lower_unequal_quarter`

```text
E   assert 0.75 == 0.25 ± 1.0e-12
E     comparison failed
E     Obtained: 0.75
E     Expected: 0.25 ± 1.0e-12
1 failed in 3.40s
```

**omit_supply_component** — `tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores`

```text
E   assert 2.0 == 3.0 ± 3.0e-12
E     comparison failed
E     Obtained: 2.0
E     Expected: 3.0 ± 3.0e-12
1 failed in 3.43s
```

**arithmetic_instead_of_geometric_score** — `tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores`

```text
E   assert 66.66666666666667 == 57.73502691896258 ± 5.8e-11
E     comparison failed
E     Obtained: 66.66666666666667
E     Expected: 57.73502691896258 ± 5.8e-11
1 failed in 3.37s
```

**reverse_ranked_order** — `tests/test_screening_calculations.py::test_rank_order_uses_score_then_current_rate_then_fips`

```text
E   AssertionError: assert ['01001', '01...007', '01005'] == ['01005', '01...003', '01007']
E     At index 0 diff: '01001' != '01005'
E     Use -v to get more diff
1 failed in 3.32s
```

**wrong_percentile_denominator** — `tests/test_screening_calculations.py::test_four_county_supply_percentiles_and_scores`

```text
E   assert 25.0 == 33.333333333333336 ± 3.3e-11
E     comparison failed
E     Obtained: 25.0
E     Expected: 33.333333333333336 ± 3.3e-11
1 failed in 3.39s
```

**replace_filtered_scores** — `tests/test_screening_calculations.py::test_displayed_scores_are_not_recomputed_for_filtered_subset`

```text
E   AssertionError: assert [('01003', 50...01001', 50.0)] == [('01003', 78...01001', 11.0)]
E     At index 0 diff: ('01003', 50.0) != ('01003', 78.0)
E     Use -v to get more diff
1 failed in 3.49s
```

### Test groups, protected decisions and replaced tests

PBJ ingestion and metrics tests protect the hours/census numerator and denominator used to judge historical buying. Normalization and join tests protect facility identity, county assignment and regional workforce context. Scoring tests protect percentile construction, the lower-quarter rule, complete ranking order and fixed scores after filtering. Controls, shortlist and export tests protect the research handoff and prevent a changed filter from silently discarding prior choices. Published-data integration and Streamlit AppTests read the actual committed publication, not just invented fixtures. The browser acceptance separately covers layout, actual map/scatter/table events and hosting.

Bug-specific regression coverage includes `test_helens_exact_zero_is_never_confused_with_unavailable`, `test_devens_reassignment_and_michaels_identity_precede_aggregation`, `test_quarter_identity_conflicts_and_partial_values_are_visible`, `test_real_app_warns_in_detail_ranking_and_retained_shortlist`, and `test_combined_flow_lauderdale_names_shortlist_filters_and_reset`. The hardening/browser evidence covers the map event wiring, labels, wage text, eight-decimal input, actionable empty message and three real selection paths. The complete test files are in `tests/`.

The older `tests/test_piece7.py::test_real_filtering_keeps_scores_fixed` remains as an input-immutability and state-filter check; its table self-comparison alone cannot prove that displayed scores stay fixed. We added `tests/test_screening_calculations.py::test_displayed_scores_are_not_recomputed_for_filtered_subset`, which checks explicit expected displayed scores. The `replace_filtered_scores` mutation fails that new test. No MVP test function was removed relative to base commit `9e9762d`; preparation/deployment checks were kept and made portable with verified fixtures.

Final clean-archive cycle output (`evidence/final-integration/cycles/cycle-10-step-2.txt`):

```text
158 passed in 307.89s (0:05:07)
```

Hand-worked fixtures include RN 5 + LPN 7 + CNA 9 = 21 hours and 40 resident-days, yielding HPRD 0.525; the expected answer is a ratio of sums, not an average of home rates. Other fixtures establish average-rank ties, fixed national percentiles, score tie-break order, missing estimates, quarter statuses, valid-versus-observed homes and a 75% largest-buyer share with zero/unavailable rows excluded from buyer counts. Integration tests connect address reassignment, names, county results, warnings, filtering, shortlist retention and export content. Browser evidence separately verifies actual pointer behavior.

### Address corrections and their county effects — R3.1

Eleven apparent provider moves were traced to county codes that did not match teammate-reviewed street addresses. We apply the reviewed county before observation counts and hours/census aggregation. Provider IDs, dates, valid-day hours and resident census are preserved. Two source-quarter codes change in CY2025Q1 and nine in CY2026Q1; no apparent cross-quarter county moves remain among these providers. The reviewed address snapshot is applied consistently to both quarters; separate historical address verification was not available. This is a reviewed correction of the flagged set, not a nationwide geocoding validation or proof that no real relocation ever occurred.


| Provider | Reviewed county | Address / city |
| --- | --- | --- |
| 255101 | Pike County 28113 | 415 MARION AVE, MCCOMB MS |
| 255106 | Rankin County 28121 | 355 CROSSGATE BLVD, BRANDON MS |
| 255113 | Sunflower County 28133 | 800 STANSEL DR, RULEVILLE MS |
| 255114 | Bolivar County 28011 | 4036 HIGHWAY 8 EAST, CLEVELAND MS |
| 255115 | Hinds County 28049 | 4540 MANHATTAN RD, JACKSON MS |
| 255116 | Hinds County 28049 | 3680 LAKELAND LANE, JACKSON MS |
| 255125 | Hinds County 28049 | 1900 CHADWICK DRIVE, JACKSON MS |
| 335802 | Orange County 36071 | 214 Harriman Drive, Goshen NY |
| 465170 | Utah County 49049 | 1992 South Columbia Lane, Orem UT |
| 065191 | Denver County 08031 | 3131 S FEDERAL BLVD, DENVER CO |
| 495272 | Henrico County 51087 | 1776 CAMBRIDGE DRIVE, RICHMOND VA |


| County / quarter | Old hours | Final hours | Old HPRD | Final HPRD | Homes old → final |
| --- | --- | --- | --- | --- | --- |
| Arapahoe 08005 CY2025Q1 | 18,153.93 | 8,475.86 | 0.109276 | 0.052858 | 20 → 19 |
| Denver 08031 CY2025Q1 | 22,175.86 | 31,853.93 | 0.138649 | 0.192217 | 22 → 23 |
| Bolivar 28011 CY2026Q1 | 0.00 | 875.30 | 0.000000 | 0.030714 | 4 → 5 |
| Hinds 28049 CY2026Q1 | 793.88 | 18,306.68 | 0.012093 | 0.190203 | 8 → 11 |
| Lee 28081 CY2026Q1 | 35,957.37 | 2,806.07 | 0.310317 | 0.070078 | 11 → 4 |
| Pike 28113 CY2026Q1 | 0.00 | 0.00 | 0.000000 | 0.000000 | 2 → 3 |
| Rankin 28121 CY2026Q1 | 33,712.89 | 48,476.09 | 0.808889 | 0.826292 | 8 → 9 |
| Sunflower 28133 CY2026Q1 | 17,322.28 | 17,322.28 | 1.621026 | 0.885642 | 2 → 3 |
| New York 36061 CY2026Q1 | 146,111.31 | 143,165.97 | 0.314546 | 0.310136 | 17 → 16 |
| Orange 36071 CY2026Q1 | 3,252.90 | 6,198.24 | 0.031773 | 0.058879 | 9 → 10 |
| Salt Lake 49035 CY2026Q1 | 25,062.28 | 25,047.20 | 0.119117 | 0.120121 | 35 → 34 |
| Utah 49049 CY2026Q1 | 5,423.10 | 5,438.18 | 0.077890 | 0.076048 | 13 → 14 |
| Goochland 51075 CY2025Q1 | 4,672.80 | 1,771.40 | 0.150614 | 0.117678 | 3 → 2 |
| Henrico 51087 CY2025Q1 | 52,832.04 | 55,733.44 | 0.381008 | 0.360417 | 13 → 14 |

National valid hours and resident-days are unchanged; only county allocation changes. Hinds’s lower quarterly rate becomes about 0.130254 instead of about 0.012. Bolivar gains its fifth current-quarter home and is the only addition to the default eligible set, changing 716 to 717. Recomputing the fixed national percentiles can change scores elsewhere even when a county’s raw rate is unchanged. This correction effect differs from filtering, which never recomputes a score. The full before/final county comparison is saved with the report evidence.

### Five kinds of hardening — what we tried, found, and changed

**Heavy everyday use.** We exercised repeated full-suite runs, county changes, state changes, resets, add/retain/remove shortlist behavior and both real browser downloads. The case-capture timings below may include concurrent verification load. The separate isolated repeat compares the same controls before and after the performance change. Selection callbacks now update the county before rendering, eliminating the former second full-page map render. A bounded cache reuses up to sixteen map figures keyed by checked publication, eligible county IDs and selected county. Tooltips retain all evidence while redundant copies of long labels are removed from GeoJSON transport. Warm cache hits do not skip publication-integrity checks.


| Observed browser action | Seconds |
| --- | --- |
| navigation to DOM (not app ready) | 1.969 |
| full opening app ready | 14.001 |
| map selects Lauderdale | 10.123 |
| shortlist add completed | 6.979 |
| Vermont empty-result guidance | 10.979 |
| Vermont home gate 4 | 5.233 |
| reset restores defaults | 6.501 |
| small positive HPRD threshold | 6.644 |
| reset after precise threshold | 5.419 |
| alex state filter | 26.409 |
| alex county 06055 | 8.360 |
| sophia state filter | 11.450 |
| sophia county 27109 | 8.405 |
| sophia-lauderdale state filter | 15.733 |
| sophia-lauderdale county 28075 | 10.030 |
| jordan state filter | 16.671 |
| jordan county 27053 | 8.329 |
| jordan county 27123 | 7.818 |
| priya state filter | 10.147 |
| priya county 54059 | 10.019 |
| maya state filter | 10.372 |
| maya county 06037 | 8.770 |

### Isolated final-live timing repeat — baseline and optimized observations

The before column is the prior isolated public workflow, retained in `browser-live-before-performance/results.json`. The optimized observations come from fresh final acceptance in `browser-live/results.json`, during concurrent verification/recording activity. They are not an isolated or controlled after-benchmark. The state-change measurement includes clearing the old state and selecting Vermont (two updates); map selection includes pointer/hover and readiness waits, not just server execution. These are observed user-workflow durations, not a server-only benchmark or a universal speed guarantee.


| Isolated public-app action | Seconds |
| --- | --- |
| navigation to DOM (not app ready) | 1.969 |
| full opening app ready | 14.001 |
| map selects Lauderdale | 10.123 |
| shortlist add completed | 6.979 |
| Vermont empty-result guidance | 10.979 |
| Vermont home gate 4 | 5.233 |
| reset restores defaults | 6.501 |
| small positive HPRD threshold | 6.644 |
| reset after precise threshold | 5.419 |
| alex state filter | 26.409 |
| alex county 06055 | 8.360 |
| sophia state filter | 11.450 |
| sophia county 27109 | 8.405 |
| sophia-lauderdale state filter | 15.733 |
| sophia-lauderdale county 28075 | 10.030 |
| jordan state filter | 16.671 |
| jordan county 27053 | 8.329 |
| jordan county 27123 | 7.818 |
| priya state filter | 10.147 |
| priya county 54059 | 10.019 |
| maya state filter | 10.372 |
| maya county 06037 | 8.770 |


| Same workflow action | Before (s) | Optimized (s) |
| --- | --- | --- |
| navigation to DOM (not app ready) | 2.140 | 1.969 |
| full opening app ready | 11.183 | 14.001 |
| map selects Lauderdale | 15.876 | 10.123 |
| shortlist add completed | 6.963 | 6.979 |
| Vermont empty-result guidance | 14.182 | 10.979 |
| Vermont home gate 4 | 4.515 | 5.233 |
| reset restores defaults | 6.108 | 6.501 |
| small positive HPRD threshold | 6.464 | 6.644 |
| reset after precise threshold | 6.012 | 5.419 |

**Known performance cost and what changed.** The comparison reports actual observed workflow times, including pointer/hover, rerun, network and browser-readiness waits. Caches were warmed through ordinary verification actions; these are not cold-server guarantees. Because after-observations had competing verification load, the table cannot isolate the exact causal speedup. The implementation removes a redundant render, caches identical map views and trims duplicate transport properties. The strengthened AppTest proves an unchanged view and Reset reuse the map while changed eligibility builds a different map, preserving session isolation. All three real selection routes are checked after deployment. During deployment the hot host retained an older imported module and briefly raised a TypeError; a full hosting reboot cleared it. Fresh anonymous acceptance verifies the optimized transport and complete county workflow. The final static ZIP starts in a fresh process. Browser rendering and network latency remain; no promise of zero wait is made.

**Unusual selections.** We tried no states, Vermont alone at five homes, the suggested four-home value, a tiny positive HPRD threshold, extreme inputs and Reset. Empty Vermont results now explain that reducing the home gate from five to four returns four counties; no rule is silently relaxed. The input displays the same eight-decimal minimum that is applied. The retained shortlist explains exclusion after a state or threshold change. Reset restores the 717-county default. Automated tests cover extreme and invalid actions and session isolation; browser outputs cover the visible control paths.

**Tiny groups.** We lowered the home minimum and inspected Mingo’s single home and Lauderdale’s two current-quarter buyers among nine reporters. A county-specific warning now follows evidence based on fewer than five reporters. The buyer summary separately exposes concentrated purchasing even when the reporter count passes five. A five-home cutoff is not a confidence interval and cannot make two buyers representative; the cases restrict their conclusions accordingly.

**Data problems, including the dataset overview’s Watch out for list.** The table below records the applicable traps, safeguards and limits. The original-source run found 1,309,590 and 1,303,830 raw facility-days; 1,308,808 and 1,303,639 survive the valid-measure rules. Census-zero days are excluded from both the hours numerator and resident-day denominator. High valid values are retained, not silently capped.


| Trap tested / reviewed | Finding and treatment |
| --- | --- |
| Windows-1252 and CRLF | Strict source encoding/transcoding tests; names with special characters retained. Publication bytes preserved across Windows/Git/Linux and checked from a clean ZIP. |
| Provider and county leading zeros | Identifiers remain text; state FIPS + three-digit county component forms the national key. Tests include leading-zero/alphanumeric providers. |
| Text dates and mismatched quarter labels | Reject invalid calendar dates, wrong-quarter records and duplicate facility-days before aggregation; test fixtures cover each. |
| Connecticut county equivalents | Use 2025 planning-region geography; do not join to obsolete Connecticut county codes. Geometry absence remains explicit. |
| Zero versus missing | Retain exact zero hours on valid days; quarter-specific status distinguishes zero, positive and unavailable. A reporting zero may still reflect an unknown reporting problem. |
| Administrator blanks / footnotes | Administrative columns are outside this three-occupation sum; never impute their blank hours as zero inside our measure. Required input blanks are rejected. |
| Zero census | Exclude the day from numerator and denominator; raw counts reconcile to source-day exclusions. |
| Extremes and CMS truncation | Retain valid extremes; inspect concentration and denominators. CMS-excluded homes are invisible, so an observed maximum is not an industry maximum. |
| Names are not identifiers | Join by provider ID and quarter; names/cities are descriptive only. Conflicting identities are withheld, partial identities marked, source whitespace handled. |
| Disappearance and county-code changes | No absence means closure. Eleven reviewed address corrections precede aggregation; effects shown above. No nationwide address-validation claim. |
| Changed historical definitions / pre-2018 measures | Use only the two specified matched quarters and explicit columns, rather than stacking incompatible historical schemas. |
| Staffing standards and lack of causal/outcome data | Do not calculate legal compliance, resident outcomes, staffing adequacy or causal effects from this screen. |
| Already published CMS measures | Compare PBJ320/NursingHome411; our contract-only county research join is not claimed as a new CMS staffing-quality measure. |
| Unverified overview percentages | Do not quote its unverified RN/therapy shares; compute the actual selected-hour totals from the originals. |
| 2026 submission-system changes | Selected first quarters predate the cited system transition; no claim about later quarters. |
| Excel row limit / random row samples | Process full national files with Python/DuckDB; no truncated spreadsheet import or random facility-day sample. |

**Consistency.** We compare actual map/scatter/table selections, county detail, typed CSV downloads and source JSON, precise thresholds, H/R ratios, fixed scores and named facility totals. An unavailable Durham score is explained by missing required RN workforce estimates, rather than an unexplained purple county. Wages show dollars or readable unavailability. Both home counts are moved toward the front of the ranked table; remaining wide columns can be scrolled. Independent results and final-live values match at displayed precision. The final README, case tables, response letter and video refer to the same frozen release. Historical evidence is retained as history, not passed off as final captures.

Remaining limits are intrinsic to the sources: delayed historical observations, unknown reasons for missing reports, CMS publication exclusions, no current orders or candidate availability, no procurement/CRM history, no agency costs or margins, no resident case mix or outcomes, and regional rather than county workforce estimates. Additional current operational research is required before a commercial commitment. The cases put those limits beside the decision they affect.

## Appendix A. Complete opening ranking — independent values beside the final app

All 717 ordered records are listed. Within each cell, the independent value is before the slash and the app value after it. HPRD units are contract hours per resident-day; N25/N26 are reporting homes. Every position agrees. Score and HPRD differences below printed precision are floating-point summation only. The adjacent full-precision `opening-comparison.csv` contains every compared field and its explicit difference.


| Rank | FIPS | Score check / app | HPRD check / app | N25 check / app | N26 check / app |
| --- | --- | --- | --- | --- | --- |
| 1 | 27109 | 96.09 / 96.09 | 0.535592 / 0.535592 | 8 / 8 | 8 / 8 |
| 2 | 28075 | 93.50 / 93.50 | 0.584960 / 0.584960 | 9 / 9 | 9 / 9 |
| 3 | 33007 | 93.20 / 93.20 | 0.792720 / 0.792720 | 5 / 5 | 5 / 5 |
| 4 | 42097 | 92.67 / 92.67 | 0.558504 / 0.558504 | 7 / 7 | 7 / 7 |
| 5 | 37125 | 91.70 / 91.70 | 0.346263 / 0.346263 | 7 / 7 | 7 / 7 |
| 6 | 33009 | 91.36 / 91.36 | 0.635348 / 0.635348 | 5 / 5 | 5 / 5 |
| 7 | 37067 | 90.82 / 90.82 | 0.360407 / 0.360407 | 13 / 13 | 13 / 13 |
| 8 | 28121 | 90.65 / 90.65 | 0.826292 / 0.826292 | 9 / 9 | 9 / 9 |
| 9 | 42107 | 90.12 / 90.12 | 0.395137 / 0.395137 | 13 / 13 | 13 / 13 |
| 10 | 27137 | 90.04 / 90.04 | 0.377594 / 0.377594 | 17 / 17 | 17 / 17 |
| 11 | 13115 | 89.96 / 89.96 | 0.386440 / 0.386440 | 8 / 8 | 8 / 8 |
| 12 | 37057 | 89.96 / 89.96 | 0.302655 / 0.302655 | 9 / 9 | 9 / 9 |
| 13 | 48451 | 89.95 / 89.95 | 0.373734 / 0.373734 | 7 / 7 | 7 / 7 |
| 14 | 27045 | 89.65 / 89.65 | 0.268040 / 0.268040 | 6 / 6 | 6 / 6 |
| 15 | 38059 | 89.10 / 89.10 | 0.340909 / 0.340909 | 5 / 5 | 5 / 5 |
| 16 | 27013 | 88.94 / 88.94 | 0.454091 / 0.454091 | 5 / 5 | 5 / 5 |
| 17 | 39071 | 88.87 / 88.87 | 0.366813 / 0.366813 | 5 / 5 | 5 / 5 |
| 18 | 22015 | 88.70 / 88.70 | 0.326963 / 0.326963 | 8 / 8 | 8 / 8 |
| 19 | 22055 | 88.24 / 88.24 | 0.442874 / 0.442874 | 10 / 10 | 10 / 10 |
| 20 | 42081 | 88.16 / 88.16 | 0.580845 / 0.580845 | 8 / 8 | 7 / 7 |
| 21 | 17167 | 87.50 / 87.50 | 0.337213 / 0.337213 | 8 / 8 | 8 / 8 |
| 22 | 42095 | 87.04 / 87.04 | 0.738231 / 0.738231 | 12 / 12 | 12 / 12 |
| 23 | 42049 | 87.04 / 87.04 | 0.664534 / 0.664534 | 18 / 18 | 17 / 17 |
| 24 | 45041 | 86.83 / 86.83 | 0.241630 / 0.241630 | 8 / 8 | 9 / 9 |
| 25 | 28089 | 85.95 / 85.95 | 0.305222 / 0.305222 | 5 / 5 | 5 / 5 |
| 26 | 20057 | 85.81 / 85.81 | 0.421082 / 0.421082 | 6 / 6 | 6 / 6 |
| 27 | 39145 | 85.75 / 85.75 | 0.219595 / 0.219595 | 11 / 11 | 11 / 11 |
| 28 | 17091 | 85.67 / 85.67 | 0.213050 / 0.213050 | 6 / 6 | 6 / 6 |
| 29 | 17029 | 84.56 / 84.56 | 0.585237 / 0.585237 | 5 / 5 | 5 / 5 |
| 30 | 19167 | 84.24 / 84.24 | 0.492650 / 0.492650 | 5 / 5 | 5 / 5 |
| 31 | 20177 | 83.76 / 83.76 | 0.208306 / 0.208306 | 16 / 16 | 15 / 15 |
| 32 | 09170 | 83.61 / 83.61 | 0.246080 / 0.246080 | 23 / 23 | 23 / 23 |
| 33 | 38015 | 83.49 / 83.49 | 0.184497 / 0.184497 | 6 / 6 | 5 / 5 |
| 34 | 42043 | 83.22 / 83.22 | 0.536387 / 0.536387 | 8 / 8 | 8 / 8 |
| 35 | 19033 | 83.13 / 83.13 | 0.693533 / 0.693533 | 6 / 6 | 5 / 5 |
| 36 | 55063 | 82.60 / 82.60 | 0.202545 / 0.202545 | 7 / 7 | 7 / 7 |
| 37 | 20035 | 82.45 / 82.45 | 0.375412 / 0.375412 | 6 / 6 | 6 / 6 |
| 38 | 27127 | 82.22 / 82.22 | 0.809757 / 0.809757 | 5 / 5 | 5 / 5 |
| 39 | 28035 | 82.22 / 82.22 | 0.369203 / 0.369203 | 8 / 8 | 8 / 8 |
| 40 | 37021 | 82.08 / 82.08 | 0.596918 / 0.596918 | 18 / 18 | 18 / 18 |
| 41 | 37089 | 81.84 / 81.84 | 0.612669 / 0.612669 | 9 / 9 | 9 / 9 |
| 42 | 29019 | 81.77 / 81.77 | 0.362014 / 0.362014 | 9 / 9 | 9 / 9 |
| 43 | 22017 | 81.74 / 81.74 | 0.149456 / 0.149456 | 22 / 22 | 21 / 21 |
| 44 | 22001 | 81.70 / 81.70 | 0.227155 / 0.227155 | 5 / 5 | 5 / 5 |
| 45 | 05119 | 81.65 / 81.65 | 0.175567 / 0.175567 | 23 / 23 | 23 / 23 |
| 46 | 39141 | 81.65 / 81.65 | 0.155760 / 0.155760 | 6 / 6 | 6 / 6 |
| 47 | 51770 | 81.40 / 81.40 | 0.187931 / 0.187931 | 9 / 9 | 9 / 9 |
| 48 | 34011 | 81.40 / 81.40 | 0.914247 / 0.914247 | 6 / 6 | 6 / 6 |
| 49 | 39055 | 81.26 / 81.26 | 0.562626 / 0.562626 | 8 / 8 | 8 / 8 |
| 50 | 17201 | 81.13 / 81.13 | 0.187100 / 0.187100 | 14 / 14 | 14 / 14 |
| 51 | 18163 | 81.12 / 81.12 | 0.296229 / 0.296229 | 17 / 17 | 17 / 17 |
| 52 | 37147 | 81.01 / 81.01 | 0.149613 / 0.149613 | 6 / 6 | 6 / 6 |
| 53 | 39099 | 80.90 / 80.90 | 0.232926 / 0.232926 | 29 / 29 | 29 / 29 |
| 54 | 36007 | 80.42 / 80.42 | 0.425503 / 0.425503 | 10 / 10 | 9 / 9 |
| 55 | 39023 | 79.86 / 79.86 | 0.181239 / 0.181239 | 13 / 13 | 13 / 13 |
| 56 | 42041 | 79.79 / 79.79 | 0.287433 / 0.287433 | 17 / 17 | 17 / 17 |
| 57 | 42013 | 79.73 / 79.73 | 0.249281 / 0.249281 | 10 / 10 | 10 / 10 |
| 58 | 39003 | 79.55 / 79.55 | 0.137034 / 0.137034 | 11 / 11 | 11 / 11 |
| 59 | 46099 | 79.32 / 79.32 | 0.116801 / 0.116801 | 10 / 10 | 10 / 10 |
| 60 | 42121 | 79.24 / 79.24 | 0.753265 / 0.753265 | 5 / 5 | 5 / 5 |
| 61 | 20115 | 79.01 / 79.01 | 0.245864 / 0.245864 | 6 / 6 | 6 / 6 |
| 62 | 39113 | 78.85 / 78.85 | 0.142769 / 0.142769 | 39 / 39 | 40 / 40 |
| 63 | 10005 | 78.67 / 78.67 | 0.482441 / 0.482441 | 12 / 12 | 12 / 12 |
| 64 | 31153 | 78.31 / 78.31 | 0.449762 / 0.449762 | 5 / 5 | 5 / 5 |
| 65 | 37019 | 78.13 / 78.13 | 0.739488 / 0.739488 | 5 / 5 | 5 / 5 |
| 66 | 46103 | 78.06 / 78.06 | 0.197058 / 0.197058 | 9 / 9 | 9 / 9 |
| 67 | 05125 | 77.85 / 77.85 | 0.126394 / 0.126394 | 6 / 6 | 6 / 6 |
| 68 | 17001 | 77.67 / 77.67 | 0.203843 / 0.203843 | 6 / 6 | 6 / 6 |
| 69 | 39155 | 77.62 / 77.62 | 0.176118 / 0.176118 | 17 / 17 | 17 / 17 |
| 70 | 25003 | 77.61 / 77.61 | 0.635043 / 0.635043 | 13 / 13 | 13 / 13 |
| 71 | 39151 | 77.13 / 77.13 | 0.213581 / 0.213581 | 33 / 33 | 33 / 33 |
| 72 | 17095 | 76.86 / 76.86 | 0.279506 / 0.279506 | 6 / 6 | 6 / 6 |
| 73 | 42003 | 76.71 / 76.71 | 0.552037 / 0.552037 | 52 / 52 | 50 / 50 |
| 74 | 42019 | 76.68 / 76.68 | 0.549213 / 0.549213 | 12 / 12 | 11 / 11 |
| 75 | 20173 | 76.39 / 76.39 | 0.232248 / 0.232248 | 29 / 29 | 29 / 29 |
| 76 | 20113 | 76.37 / 76.37 | 0.169471 / 0.169471 | 7 / 7 | 7 / 7 |
| 77 | 23017 | 76.24 / 76.24 | 0.437678 / 0.437678 | 5 / 5 | 5 / 5 |
| 78 | 45003 | 76.19 / 76.19 | 0.381937 / 0.381937 | 6 / 6 | 6 / 6 |
| 79 | 42075 | 76.19 / 76.19 | 0.234760 / 0.234760 | 10 / 10 | 10 / 10 |
| 80 | 28049 | 75.99 / 75.99 | 0.190203 / 0.190203 | 11 / 11 | 11 / 11 |
| 81 | 39103 | 75.91 / 75.91 | 0.222810 / 0.222810 | 12 / 12 | 13 / 13 |
| 82 | 42125 | 75.89 / 75.89 | 0.486838 / 0.486838 | 12 / 12 | 12 / 12 |
| 83 | 39051 | 75.72 / 75.72 | 0.211467 / 0.211467 | 5 / 5 | 5 / 5 |
| 84 | 26161 | 75.42 / 75.42 | 0.080446 / 0.080446 | 9 / 9 | 9 / 9 |
| 85 | 42129 | 75.37 / 75.37 | 0.439909 / 0.439909 | 19 / 19 | 18 / 18 |
| 86 | 39109 | 75.26 / 75.26 | 0.103843 / 0.103843 | 6 / 6 | 6 / 6 |
| 87 | 08101 | 75.25 / 75.25 | 0.221278 / 0.221278 | 9 / 9 | 9 / 9 |
| 88 | 25013 | 75.23 / 75.23 | 0.173993 / 0.173993 | 25 / 25 | 26 / 26 |
| 89 | 37051 | 75.08 / 75.08 | 0.304013 / 0.304013 | 10 / 10 | 10 / 10 |
| 90 | 42007 | 75.05 / 75.05 | 0.423734 / 0.423734 | 6 / 6 | 5 / 5 |
| 91 | 48181 | 75.00 / 75.00 | 0.162492 / 0.162492 | 11 / 11 | 11 / 11 |
| 92 | 23019 | 74.91 / 74.91 | 0.194486 / 0.194486 | 10 / 10 | 11 / 11 |
| 93 | 44003 | 74.65 / 74.65 | 0.387780 / 0.387780 | 11 / 11 | 11 / 11 |
| 94 | 40047 | 74.65 / 74.65 | 0.108397 / 0.108397 | 6 / 6 | 5 / 5 |
| 95 | 34015 | 74.53 / 74.53 | 0.700254 / 0.700254 | 9 / 9 | 9 / 9 |
| 96 | 25027 | 74.51 / 74.51 | 0.133052 / 0.133052 | 49 / 49 | 50 / 50 |
| 97 | 31055 | 74.11 / 74.11 | 0.211886 / 0.211886 | 23 / 23 | 23 / 23 |
| 98 | 42039 | 73.98 / 73.98 | 0.472258 / 0.472258 | 6 / 6 | 6 / 6 |
| 99 | 39007 | 73.96 / 73.96 | 0.226294 / 0.226294 | 12 / 12 | 12 / 12 |
| 100 | 42029 | 73.93 / 73.93 | 0.644473 / 0.644473 | 20 / 20 | 20 / 20 |
| 101 | 29187 | 73.91 / 73.91 | 0.112957 / 0.112957 | 8 / 8 | 8 / 8 |
| 102 | 22113 | 73.88 / 73.88 | 0.130242 / 0.130242 | 6 / 6 | 6 / 6 |
| 103 | 19043 | 73.83 / 73.83 | 0.266257 / 0.266257 | 5 / 5 | 5 / 5 |
| 104 | 17143 | 73.82 / 73.82 | 0.134403 / 0.134403 | 11 / 11 | 11 / 11 |
| 105 | 16055 | 73.76 / 73.76 | 0.217011 / 0.217011 | 7 / 7 | 7 / 7 |
| 106 | 33013 | 73.65 / 73.65 | 0.982911 / 0.982911 | 7 / 7 | 7 / 7 |
| 107 | 36057 | 73.52 / 73.52 | 0.374846 / 0.374846 | 5 / 5 | 5 / 5 |
| 108 | 42077 | 73.51 / 73.51 | 0.152200 / 0.152200 | 16 / 16 | 16 / 16 |
| 109 | 42071 | 73.39 / 73.39 | 0.305162 / 0.305162 | 31 / 31 | 31 / 31 |
| 110 | 39035 | 73.34 / 73.34 | 0.175179 / 0.175179 | 92 / 92 | 92 / 92 |
| 111 | 17179 | 73.26 / 73.26 | 0.083845 / 0.083845 | 9 / 9 | 8 / 8 |
| 112 | 22079 | 73.23 / 73.23 | 0.065403 / 0.065403 | 9 / 9 | 9 / 9 |
| 113 | 22073 | 73.14 / 73.14 | 0.150551 / 0.150551 | 9 / 9 | 9 / 9 |
| 114 | 44005 | 73.12 / 73.12 | 0.275691 / 0.275691 | 6 / 6 | 6 / 6 |
| 115 | 20169 | 72.83 / 72.83 | 0.223422 / 0.223422 | 6 / 6 | 6 / 6 |
| 116 | 34007 | 72.80 / 72.80 | 0.498431 / 0.498431 | 21 / 21 | 21 / 21 |
| 117 | 25005 | 72.71 / 72.71 | 0.261790 / 0.261790 | 26 / 26 | 28 / 28 |
| 118 | 42091 | 72.71 / 72.71 | 0.491563 / 0.491563 | 56 / 56 | 57 / 57 |
| 119 | 19147 | 72.69 / 72.69 | 0.148690 / 0.148690 | 5 / 5 | 5 / 5 |
| 120 | 20131 | 72.68 / 72.68 | 0.144674 / 0.144674 | 5 / 5 | 5 / 5 |
| 121 | 17105 | 72.62 / 72.62 | 0.196611 / 0.196611 | 6 / 6 | 6 / 6 |
| 122 | 20079 | 72.61 / 72.61 | 0.187768 / 0.187768 | 7 / 7 | 7 / 7 |
| 123 | 51003 | 72.26 / 72.26 | 0.229714 / 0.229714 | 7 / 7 | 7 / 7 |
| 124 | 08077 | 72.21 / 72.21 | 0.189274 / 0.189274 | 7 / 7 | 7 / 7 |
| 125 | 54049 | 71.99 / 71.99 | 0.204508 / 0.204508 | 6 / 6 | 6 / 6 |
| 126 | 39085 | 71.89 / 71.89 | 0.152160 / 0.152160 | 14 / 14 | 14 / 14 |
| 127 | 36065 | 71.66 / 71.66 | 0.294392 / 0.294392 | 17 / 17 | 16 / 16 |
| 128 | 06089 | 71.61 / 71.61 | 0.353604 / 0.353604 | 10 / 10 | 10 / 10 |
| 129 | 34041 | 71.58 / 71.58 | 0.244983 / 0.244983 | 6 / 6 | 6 / 6 |
| 130 | 18003 | 71.44 / 71.44 | 0.102791 / 0.102791 | 29 / 29 | 29 / 29 |
| 131 | 48027 | 71.43 / 71.43 | 0.067498 / 0.067498 | 16 / 16 | 15 / 15 |
| 132 | 42101 | 71.40 / 71.40 | 0.391238 / 0.391238 | 46 / 46 | 45 / 45 |
| 133 | 39057 | 71.31 / 71.31 | 0.066194 / 0.066194 | 11 / 11 | 11 / 11 |
| 134 | 28151 | 71.02 / 71.02 | 0.099164 / 0.099164 | 5 / 5 | 5 / 5 |
| 135 | 12127 | 71.02 / 71.02 | 0.093760 / 0.093760 | 29 / 29 | 29 / 29 |
| 136 | 39093 | 70.79 / 70.79 | 0.138253 / 0.138253 | 19 / 19 | 19 / 19 |
| 137 | 42021 | 70.53 / 70.53 | 0.283187 / 0.283187 | 9 / 9 | 9 / 9 |
| 138 | 22103 | 70.47 / 70.47 | 0.062168 / 0.062168 | 9 / 9 | 9 / 9 |
| 139 | 42017 | 70.38 / 70.38 | 0.520957 / 0.520957 | 29 / 29 | 28 / 28 |
| 140 | 29047 | 70.30 / 70.30 | 0.197262 / 0.197262 | 10 / 10 | 9 / 9 |
| 141 | 48423 | 70.23 / 70.23 | 0.047414 / 0.047414 | 17 / 17 | 17 / 17 |
| 142 | 19149 | 70.21 / 70.21 | 0.116430 / 0.116430 | 5 / 5 | 5 / 5 |
| 143 | 22009 | 69.93 / 69.93 | 0.046024 / 0.046024 | 8 / 8 | 7 / 7 |
| 144 | 30111 | 69.93 / 69.93 | 0.341964 / 0.341964 | 7 / 7 | 7 / 7 |
| 145 | 12061 | 69.78 / 69.78 | 0.200126 / 0.200126 | 6 / 6 | 6 / 6 |
| 146 | 31119 | 69.54 / 69.54 | 0.114031 / 0.114031 | 5 / 5 | 5 / 5 |
| 147 | 20103 | 69.43 / 69.43 | 0.181561 / 0.181561 | 5 / 5 | 5 / 5 |
| 148 | 42045 | 69.40 / 69.40 | 0.297398 / 0.297398 | 28 / 28 | 28 / 28 |
| 149 | 51680 | 69.31 / 69.31 | 0.495633 / 0.495633 | 8 / 8 | 8 / 8 |
| 150 | 19131 | 69.28 / 69.28 | 0.138133 / 0.138133 | 5 / 5 | 5 / 5 |
| 151 | 37087 | 69.19 / 69.19 | 0.718904 / 0.718904 | 5 / 5 | 5 / 5 |
| 152 | 13215 | 69.07 / 69.07 | 0.987771 / 0.987771 | 7 / 7 | 7 / 7 |
| 153 | 39095 | 68.99 / 68.99 | 0.112226 / 0.112226 | 34 / 34 | 34 / 34 |
| 154 | 36067 | 68.93 / 68.93 | 0.164901 / 0.164901 | 14 / 14 | 14 / 14 |
| 155 | 27145 | 68.86 / 68.86 | 0.054530 / 0.054530 | 10 / 10 | 9 / 9 |
| 156 | 39133 | 68.78 / 68.78 | 0.243510 / 0.243510 | 10 / 10 | 10 / 10 |
| 157 | 19035 | 68.78 / 68.78 | 0.146590 / 0.146590 | 5 / 5 | 5 / 5 |
| 158 | 45079 | 68.66 / 68.66 | 0.256752 / 0.256752 | 14 / 14 | 14 / 14 |
| 159 | 17183 | 68.64 / 68.64 | 0.106325 / 0.106325 | 5 / 5 | 5 / 5 |
| 160 | 19061 | 68.58 / 68.58 | 0.289737 / 0.289737 | 12 / 12 | 12 / 12 |
| 161 | 29077 | 68.58 / 68.58 | 0.070750 / 0.070750 | 21 / 21 | 21 / 21 |
| 162 | 29031 | 68.56 / 68.56 | 0.093070 / 0.093070 | 8 / 8 | 8 / 8 |
| 163 | 31109 | 68.50 / 68.50 | 0.304431 / 0.304431 | 14 / 14 | 13 / 13 |
| 164 | 44009 | 68.43 / 68.43 | 0.173775 / 0.173775 | 8 / 8 | 8 / 8 |
| 165 | 17119 | 68.28 / 68.28 | 0.309459 / 0.309459 | 17 / 17 | 17 / 17 |
| 166 | 42073 | 68.20 / 68.20 | 0.193674 / 0.193674 | 8 / 8 | 8 / 8 |
| 167 | 18173 | 68.08 / 68.08 | 0.125070 / 0.125070 | 8 / 8 | 8 / 8 |
| 168 | 44001 | 68.03 / 68.03 | 0.168272 / 0.168272 | 5 / 5 | 5 / 5 |
| 169 | 18035 | 67.94 / 67.94 | 0.130137 / 0.130137 | 12 / 12 | 13 / 13 |
| 170 | 33011 | 67.71 / 67.71 | 0.213037 / 0.213037 | 21 / 21 | 21 / 21 |
| 171 | 39157 | 67.64 / 67.64 | 0.086354 / 0.086354 | 10 / 10 | 10 / 10 |
| 172 | 42069 | 67.63 / 67.63 | 0.205453 / 0.205453 | 17 / 17 | 15 / 15 |
| 173 | 45083 | 67.57 / 67.57 | 0.709774 / 0.709774 | 15 / 15 | 15 / 15 |
| 174 | 06007 | 67.56 / 67.56 | 0.172058 / 0.172058 | 9 / 9 | 9 / 9 |
| 175 | 37155 | 67.44 / 67.44 | 0.193939 / 0.193939 | 6 / 6 | 6 / 6 |
| 176 | 26145 | 67.26 / 67.26 | 0.123078 / 0.123078 | 11 / 11 | 11 / 11 |
| 177 | 17163 | 67.16 / 67.16 | 0.274112 / 0.274112 | 15 / 15 | 15 / 15 |
| 178 | 55009 | 67.12 / 67.12 | 0.379011 / 0.379011 | 9 / 9 | 8 / 8 |
| 179 | 37129 | 67.12 / 67.12 | 0.157471 / 0.157471 | 11 / 11 | 11 / 11 |
| 180 | 19103 | 66.99 / 66.99 | 0.031903 / 0.031903 | 7 / 7 | 7 / 7 |
| 181 | 31079 | 66.92 / 66.92 | 0.248610 / 0.248610 | 6 / 6 | 5 / 5 |
| 182 | 29189 | 66.85 / 66.85 | 0.262045 / 0.262045 | 65 / 65 | 67 / 67 |
| 183 | 39165 | 66.75 / 66.75 | 0.190898 / 0.190898 | 16 / 16 | 16 / 16 |
| 184 | 48485 | 66.74 / 66.74 | 0.038430 / 0.038430 | 9 / 9 | 9 / 9 |
| 185 | 29037 | 66.71 / 66.71 | 0.139049 / 0.139049 | 8 / 8 | 8 / 8 |
| 186 | 05051 | 66.65 / 66.65 | 0.042206 / 0.042206 | 9 / 9 | 9 / 9 |
| 187 | 23003 | 66.60 / 66.60 | 0.173426 / 0.173426 | 8 / 8 | 7 / 7 |
| 188 | 39061 | 66.59 / 66.59 | 0.188708 / 0.188708 | 70 / 70 | 69 / 69 |
| 189 | 21117 | 66.21 / 66.21 | 0.207169 / 0.207169 | 8 / 8 | 8 / 8 |
| 190 | 19155 | 66.20 / 66.20 | 0.104122 / 0.104122 | 7 / 7 | 7 / 7 |
| 191 | 37023 | 66.16 / 66.16 | 0.171716 / 0.171716 | 5 / 5 | 5 / 5 |
| 192 | 39153 | 66.03 / 66.03 | 0.165015 / 0.165015 | 43 / 43 | 43 / 43 |
| 193 | 42083 | 66.02 / 66.02 | 0.125783 / 0.125783 | 6 / 6 | 6 / 6 |
| 194 | 16069 | 66.01 / 66.01 | 0.277091 / 0.277091 | 6 / 6 | 6 / 6 |
| 195 | 47113 | 65.91 / 65.91 | 0.221996 / 0.221996 | 6 / 6 | 6 / 6 |
| 196 | 09110 | 65.85 / 65.85 | 0.211990 / 0.211990 | 65 / 65 | 64 / 64 |
| 197 | 12001 | 65.61 / 65.61 | 0.025205 / 0.025205 | 9 / 9 | 9 / 9 |
| 198 | 21107 | 65.45 / 65.45 | 0.311915 / 0.311915 | 7 / 7 | 7 / 7 |
| 199 | 23011 | 65.35 / 65.35 | 0.133337 / 0.133337 | 7 / 7 | 7 / 7 |
| 200 | 09130 | 65.31 / 65.31 | 0.202181 / 0.202181 | 17 / 17 | 17 / 17 |
| 201 | 34005 | 65.17 / 65.17 | 0.191094 / 0.191094 | 17 / 17 | 17 / 17 |
| 202 | 48037 | 65.14 / 65.14 | 0.032083 / 0.032083 | 7 / 7 | 7 / 7 |
| 203 | 38017 | 64.99 / 64.99 | 0.101034 / 0.101034 | 8 / 8 | 8 / 8 |
| 204 | 13245 | 64.82 / 64.82 | 0.082087 / 0.082087 | 10 / 10 | 10 / 10 |
| 205 | 44007 | 64.67 / 64.67 | 0.137912 / 0.137912 | 41 / 41 | 41 / 41 |
| 206 | 19013 | 64.59 / 64.59 | 0.105763 / 0.105763 | 12 / 12 | 12 / 12 |
| 207 | 40101 | 64.44 / 64.44 | 0.031199 / 0.031199 | 9 / 9 | 10 / 10 |
| 208 | 54039 | 64.29 / 64.29 | 0.046780 / 0.046780 | 11 / 11 | 11 / 11 |
| 209 | 53063 | 64.01 / 64.01 | 0.225129 / 0.225129 | 16 / 16 | 15 / 15 |
| 210 | 40041 | 63.98 / 63.98 | 0.045018 / 0.045018 | 5 / 5 | 5 / 5 |
| 211 | 39043 | 63.97 / 63.97 | 0.697330 / 0.697330 | 8 / 8 | 8 / 8 |
| 212 | 01055 | 63.94 / 63.94 | 0.025889 / 0.025889 | 6 / 6 | 6 / 6 |
| 213 | 55079 | 63.82 / 63.82 | 0.336519 / 0.336519 | 32 / 32 | 32 / 32 |
| 214 | 39045 | 63.75 / 63.75 | 0.104720 / 0.104720 | 10 / 10 | 10 / 10 |
| 215 | 29095 | 63.57 / 63.57 | 0.098115 / 0.098115 | 38 / 38 | 37 / 37 |
| 216 | 10001 | 63.39 / 63.39 | 0.112079 / 0.112079 | 6 / 6 | 6 / 6 |
| 217 | 01127 | 63.33 / 63.33 | 0.022379 / 0.022379 | 5 / 5 | 5 / 5 |
| 218 | 23001 | 63.17 / 63.17 | 0.261502 / 0.261502 | 6 / 6 | 6 / 6 |
| 219 | 24001 | 63.15 / 63.15 | 0.475892 / 0.475892 | 8 / 8 | 8 / 8 |
| 220 | 21111 | 63.13 / 63.13 | 0.138269 / 0.138269 | 39 / 39 | 38 / 38 |
| 221 | 20015 | 63.04 / 63.04 | 0.094081 / 0.094081 | 6 / 6 | 6 / 6 |
| 222 | 17203 | 63.03 / 63.03 | 0.019703 / 0.019703 | 6 / 6 | 6 / 6 |
| 223 | 55035 | 62.90 / 62.90 | 0.086298 / 0.086298 | 5 / 5 | 5 / 5 |
| 224 | 39119 | 62.61 / 62.61 | 0.044498 / 0.044498 | 7 / 7 | 7 / 7 |
| 225 | 21067 | 62.51 / 62.51 | 0.118081 / 0.118081 | 13 / 13 | 12 / 12 |
| 226 | 29021 | 62.48 / 62.48 | 0.170688 / 0.170688 | 6 / 6 | 6 / 6 |
| 227 | 18141 | 62.25 / 62.25 | 0.235711 / 0.235711 | 18 / 18 | 18 / 18 |
| 228 | 12015 | 62.18 / 62.18 | 0.044098 / 0.044098 | 8 / 8 | 8 / 8 |
| 229 | 54019 | 62.14 / 62.14 | 0.014361 / 0.014361 | 6 / 6 | 6 / 6 |
| 230 | 17117 | 62.13 / 62.13 | 0.160223 / 0.160223 | 6 / 6 | 6 / 6 |
| 231 | 20091 | 62.12 / 62.12 | 0.083890 / 0.083890 | 34 / 34 | 35 / 35 |
| 232 | 55133 | 61.92 / 61.92 | 0.276264 / 0.276264 | 17 / 17 | 17 / 17 |
| 233 | 12115 | 61.81 / 61.81 | 0.070405 / 0.070405 | 30 / 30 | 29 / 29 |
| 234 | 39089 | 61.75 / 61.75 | 0.179641 / 0.179641 | 10 / 10 | 10 / 10 |
| 235 | 10003 | 61.73 / 61.73 | 0.131738 / 0.131738 | 25 / 25 | 24 / 24 |
| 236 | 39143 | 61.65 / 61.65 | 0.354431 / 0.354431 | 10 / 10 | 9 / 9 |
| 237 | 29183 | 61.57 / 61.57 | 0.150438 / 0.150438 | 14 / 14 | 15 / 15 |
| 238 | 42051 | 61.54 / 61.54 | 0.094286 / 0.094286 | 7 / 7 | 7 / 7 |
| 239 | 47019 | 61.49 / 61.49 | 0.007085 / 0.007085 | 6 / 6 | 6 / 6 |
| 240 | 42079 | 61.45 / 61.45 | 0.105973 / 0.105973 | 22 / 22 | 22 / 22 |
| 241 | 39049 | 61.42 / 61.42 | 0.078537 / 0.078537 | 56 / 56 | 56 / 56 |
| 242 | 37161 | 61.40 / 61.40 | 0.212832 / 0.212832 | 5 / 5 | 5 / 5 |
| 243 | 37035 | 61.39 / 61.39 | 0.121839 / 0.121839 | 6 / 6 | 6 / 6 |
| 244 | 12085 | 61.37 / 61.37 | 0.030775 / 0.030775 | 6 / 6 | 6 / 6 |
| 245 | 17057 | 60.77 / 60.77 | 0.030408 / 0.030408 | 6 / 6 | 6 / 6 |
| 246 | 39173 | 60.71 / 60.71 | 0.121585 / 0.121585 | 12 / 12 | 12 / 12 |
| 247 | 37085 | 60.33 / 60.33 | 0.129045 / 0.129045 | 5 / 5 | 5 / 5 |
| 248 | 01073 | 60.32 / 60.32 | 0.008647 / 0.008647 | 34 / 34 | 34 / 34 |
| 249 | 23031 | 60.30 / 60.30 | 0.506730 / 0.506730 | 9 / 9 | 9 / 9 |
| 250 | 23005 | 60.26 / 60.26 | 0.504815 / 0.504815 | 17 / 17 | 17 / 17 |
| 251 | 51087 | 60.22 / 60.22 | 0.335093 / 0.335093 | 14 / 14 | 14 / 14 |
| 252 | 48303 | 59.91 / 59.91 | 0.055941 / 0.055941 | 15 / 15 | 15 / 15 |
| 253 | 18043 | 59.90 / 59.90 | 0.102708 / 0.102708 | 7 / 7 | 7 / 7 |
| 254 | 01097 | 59.82 / 59.82 | 0.032338 / 0.032338 | 17 / 17 | 17 / 17 |
| 255 | 36055 | 59.65 / 59.65 | 0.084475 / 0.084475 | 32 / 32 | 31 / 31 |
| 256 | 39139 | 59.60 / 59.60 | 0.046072 / 0.046072 | 10 / 10 | 10 / 10 |
| 257 | 20209 | 59.58 / 59.58 | 0.057751 / 0.057751 | 10 / 10 | 10 / 10 |
| 258 | 13021 | 59.48 / 59.48 | 0.053074 / 0.053074 | 11 / 11 | 11 / 11 |
| 259 | 33015 | 59.30 / 59.30 | 0.499005 / 0.499005 | 12 / 12 | 11 / 11 |
| 260 | 22097 | 59.18 / 59.18 | 0.084175 / 0.084175 | 7 / 7 | 7 / 7 |
| 261 | 47093 | 59.07 / 59.07 | 0.292169 / 0.292169 | 13 / 13 | 13 / 13 |
| 262 | 01125 | 58.83 / 58.83 | 0.094181 / 0.094181 | 6 / 6 | 6 / 6 |
| 263 | 55039 | 58.83 / 58.83 | 0.300867 / 0.300867 | 7 / 7 | 7 / 7 |
| 264 | 39013 | 58.70 / 58.70 | 0.006022 / 0.006022 | 10 / 10 | 10 / 10 |
| 265 | 26077 | 58.69 / 58.69 | 0.138236 / 0.138236 | 9 / 9 | 9 / 9 |
| 266 | 12053 | 58.65 / 58.65 | 0.095674 / 0.095674 | 6 / 6 | 6 / 6 |
| 267 | 17121 | 58.56 / 58.56 | 0.027869 / 0.027869 | 5 / 5 | 5 / 5 |
| 268 | 51710 | 58.51 / 58.51 | 0.315508 / 0.315508 | 8 / 8 | 8 / 8 |
| 269 | 42133 | 58.45 / 58.45 | 0.527995 / 0.527995 | 14 / 14 | 14 / 14 |
| 270 | 48309 | 58.45 / 58.45 | 0.320525 / 0.320525 | 17 / 17 | 17 / 17 |
| 271 | 39017 | 58.34 / 58.34 | 0.072766 / 0.072766 | 25 / 25 | 25 / 25 |
| 272 | 24005 | 58.29 / 58.29 | 0.389184 / 0.389184 | 43 / 43 | 43 / 43 |
| 273 | 47179 | 58.15 / 58.15 | 0.001186 / 0.001186 | 8 / 8 | 8 / 8 |
| 274 | 24003 | 58.06 / 58.06 | 0.377164 / 0.377164 | 13 / 13 | 14 / 14 |
| 275 | 39147 | 57.95 / 57.95 | 0.251428 / 0.251428 | 5 / 5 | 5 / 5 |
| 276 | 55105 | 57.52 / 57.52 | 0.301770 / 0.301770 | 10 / 10 | 10 / 10 |
| 277 | 18019 | 57.52 / 57.52 | 0.070081 / 0.070081 | 7 / 7 | 7 / 7 |
| 278 | 09160 | 57.47 / 57.47 | 0.238627 / 0.238627 | 9 / 9 | 9 / 9 |
| 279 | 24013 | 57.45 / 57.45 | 0.335970 / 0.335970 | 10 / 10 | 10 / 10 |
| 280 | 09190 | 57.42 / 57.42 | 0.376862 / 0.376862 | 20 / 20 | 20 / 20 |
| 281 | 26025 | 57.41 / 57.41 | 0.045583 / 0.045583 | 8 / 8 | 8 / 8 |
| 282 | 17199 | 57.26 / 57.26 | 0.004610 / 0.004610 | 5 / 5 | 5 / 5 |
| 283 | 24510 | 57.22 / 57.22 | 0.322163 / 0.322163 | 27 / 27 | 27 / 27 |
| 284 | 24043 | 57.21 / 57.21 | 0.419568 / 0.419568 | 10 / 10 | 10 / 10 |
| 285 | 39167 | 57.16 / 57.16 | 0.016400 / 0.016400 | 7 / 7 | 7 / 7 |
| 286 | 39025 | 57.11 / 57.11 | 0.059301 / 0.059301 | 15 / 15 | 15 / 15 |
| 287 | 05045 | 57.02 / 57.02 | 0.012827 / 0.012827 | 6 / 6 | 6 / 6 |
| 288 | 12109 | 56.99 / 56.99 | 0.157200 / 0.157200 | 8 / 8 | 8 / 8 |
| 289 | 12055 | 56.90 / 56.90 | 0.000940 / 0.000940 | 5 / 5 | 5 / 5 |
| 290 | 31019 | 56.83 / 56.83 | 0.005149 / 0.005149 | 5 / 5 | 5 / 5 |
| 291 | 06095 | 56.79 / 56.79 | 0.078192 / 0.078192 | 8 / 8 | 8 / 8 |
| 292 | 12071 | 56.78 / 56.78 | 0.035616 / 0.035616 | 20 / 20 | 20 / 20 |
| 293 | 55025 | 56.69 / 56.69 | 0.392691 / 0.392691 | 16 / 16 | 16 / 16 |
| 294 | 21059 | 56.54 / 56.54 | 0.000473 / 0.000473 | 5 / 5 | 6 / 6 |
| 295 | 05085 | 56.37 / 56.37 | 0.000865 / 0.000865 | 7 / 7 | 7 / 7 |
| 296 | 39041 | 56.35 / 56.35 | 0.037699 / 0.037699 | 8 / 8 | 8 / 8 |
| 297 | 36029 | 56.22 / 56.22 | 0.058989 / 0.058989 | 34 / 34 | 34 / 34 |
| 298 | 12017 | 56.17 / 56.17 | 0.010537 / 0.010537 | 9 / 9 | 9 / 9 |
| 299 | 39077 | 56.15 / 56.15 | 0.284182 / 0.284182 | 6 / 6 | 6 / 6 |
| 300 | 39169 | 56.11 / 56.11 | 0.160214 / 0.160214 | 14 / 14 | 14 / 14 |
| 301 | 41029 | 55.90 / 55.90 | 0.090522 / 0.090522 | 5 / 5 | 5 / 5 |
| 302 | 33017 | 55.85 / 55.85 | 0.338212 / 0.338212 | 6 / 6 | 6 / 6 |
| 303 | 17195 | 55.74 / 55.74 | 0.184712 / 0.184712 | 7 / 7 | 7 / 7 |
| 304 | 08041 | 55.59 / 55.59 | 0.123373 / 0.123373 | 20 / 20 | 20 / 20 |
| 305 | 54033 | 55.55 / 55.55 | 0.138787 / 0.138787 | 6 / 6 | 6 / 6 |
| 306 | 22105 | 55.53 / 55.53 | 0.006698 / 0.006698 | 6 / 6 | 6 / 6 |
| 307 | 12083 | 55.48 / 55.48 | 0.032950 / 0.032950 | 11 / 11 | 11 / 11 |
| 308 | 04019 | 55.45 / 55.45 | 0.173038 / 0.173038 | 24 / 24 | 24 / 24 |
| 309 | 12101 | 55.44 / 55.44 | 0.059673 / 0.059673 | 18 / 18 | 18 / 18 |
| 310 | 12111 | 55.42 / 55.42 | 0.000716 / 0.000716 | 9 / 9 | 9 / 9 |
| 311 | 22019 | 55.36 / 55.36 | 0.095395 / 0.095395 | 10 / 10 | 10 / 10 |
| 312 | 40037 | 55.33 / 55.33 | 0.075185 / 0.075185 | 7 / 7 | 7 / 7 |
| 313 | 24025 | 55.28 / 55.28 | 0.246952 / 0.246952 | 6 / 6 | 6 / 6 |
| 314 | 24027 | 55.24 / 55.24 | 0.246281 / 0.246281 | 6 / 6 | 6 / 6 |
| 315 | 41039 | 54.93 / 54.93 | 0.277805 / 0.277805 | 13 / 13 | 13 / 13 |
| 316 | 40143 | 54.80 / 54.80 | 0.069580 / 0.069580 | 33 / 33 | 31 / 31 |
| 317 | 25009 | 54.75 / 54.75 | 0.233818 / 0.233818 | 44 / 44 | 45 / 45 |
| 318 | 29207 | 54.44 / 54.44 | 0.000753 / 0.000753 | 5 / 5 | 7 / 7 |
| 319 | 37171 | 54.37 / 54.37 | 0.164147 / 0.164147 | 5 / 5 | 5 / 5 |
| 320 | 51810 | 54.29 / 54.29 | 0.177224 / 0.177224 | 15 / 15 | 14 / 14 |
| 321 | 51095 | 54.26 / 54.26 | 0.176291 / 0.176291 | 5 / 5 | 5 / 5 |
| 322 | 20155 | 54.10 / 54.10 | 0.005736 / 0.005736 | 7 / 7 | 7 / 7 |
| 323 | 17099 | 54.08 / 54.08 | 0.173662 / 0.173662 | 9 / 9 | 9 / 9 |
| 324 | 36063 | 54.01 / 54.01 | 0.041607 / 0.041607 | 10 / 10 | 10 / 10 |
| 325 | 36083 | 53.86 / 53.86 | 0.280851 / 0.280851 | 9 / 9 | 9 / 9 |
| 326 | 55073 | 53.81 / 53.81 | 0.115989 / 0.115989 | 8 / 8 | 8 / 8 |
| 327 | 29099 | 53.50 / 53.50 | 0.064229 / 0.064229 | 11 / 11 | 10 / 10 |
| 328 | 26081 | 53.40 / 53.40 | 0.462269 / 0.462269 | 28 / 28 | 27 / 27 |
| 329 | 29510 | 53.39 / 53.39 | 0.051108 / 0.051108 | 12 / 12 | 12 / 12 |
| 330 | 12103 | 53.21 / 53.21 | 0.042646 / 0.042646 | 60 / 60 | 62 / 62 |
| 331 | 05131 | 53.08 / 53.08 | 0.000546 / 0.000546 | 8 / 8 | 9 / 9 |
| 332 | 51700 | 53.01 / 53.01 | 0.151711 / 0.151711 | 6 / 6 | 6 / 6 |
| 333 | 28047 | 52.98 / 52.98 | 0.056511 / 0.056511 | 7 / 7 | 7 / 7 |
| 334 | 55139 | 52.97 / 52.97 | 0.572297 / 0.572297 | 8 / 8 | 8 / 8 |
| 335 | 39029 | 52.68 / 52.68 | 0.101651 / 0.101651 | 11 / 11 | 11 / 11 |
| 336 | 09150 | 52.62 / 52.62 | 0.191081 / 0.191081 | 8 / 8 | 8 / 8 |
| 337 | 45045 | 52.47 / 52.47 | 0.327139 / 0.327139 | 19 / 19 | 19 / 19 |
| 338 | 12081 | 52.42 / 52.42 | 0.009411 / 0.009411 | 12 / 12 | 12 / 12 |
| 339 | 36001 | 52.15 / 52.15 | 0.154613 / 0.154613 | 11 / 11 | 11 / 11 |
| 340 | 33005 | 52.15 / 52.15 | 0.596999 / 0.596999 | 7 / 7 | 7 / 7 |
| 341 | 19113 | 52.12 / 52.12 | 0.232472 / 0.232472 | 18 / 18 | 18 / 18 |
| 342 | 29071 | 52.11 / 52.11 | 0.040522 / 0.040522 | 7 / 7 | 7 / 7 |
| 343 | 47149 | 52.06 / 52.06 | 0.406825 / 0.406825 | 7 / 7 | 8 / 8 |
| 344 | 26049 | 52.01 / 52.01 | 0.023792 / 0.023792 | 15 / 15 | 15 / 15 |
| 345 | 45019 | 51.93 / 51.93 | 0.417399 / 0.417399 | 11 / 11 | 11 / 11 |
| 346 | 17073 | 51.81 / 51.81 | 0.347912 / 0.347912 | 5 / 5 | 5 / 5 |
| 347 | 26017 | 51.80 / 51.80 | 0.015368 / 0.015368 | 6 / 6 | 6 / 6 |
| 348 | 55017 | 51.63 / 51.63 | 0.008622 / 0.008622 | 5 / 5 | 5 / 5 |
| 349 | 45077 | 51.59 / 51.59 | 0.315432 / 0.315432 | 5 / 5 | 5 / 5 |
| 350 | 47037 | 51.56 / 51.56 | 0.429433 / 0.429433 | 19 / 19 | 19 / 19 |
| 351 | 17161 | 51.45 / 51.45 | 0.255635 / 0.255635 | 9 / 9 | 7 / 7 |
| 352 | 37049 | 51.42 / 51.42 | 0.029064 / 0.029064 | 5 / 5 | 5 / 5 |
| 353 | 18167 | 51.41 / 51.41 | 0.126156 / 0.126156 | 9 / 9 | 10 / 10 |
| 354 | 42111 | 51.39 / 51.39 | 0.381722 / 0.381722 | 6 / 6 | 6 / 6 |
| 355 | 42011 | 51.23 / 51.23 | 0.211027 / 0.211027 | 15 / 15 | 15 / 15 |
| 356 | 29107 | 51.11 / 51.11 | 0.021418 / 0.021418 | 5 / 5 | 5 / 5 |
| 357 | 29145 | 51.03 / 51.03 | 0.050651 / 0.050651 | 5 / 5 | 5 / 5 |
| 358 | 27111 | 50.86 / 50.86 | 0.000077 / 0.000077 | 7 / 7 | 7 / 7 |
| 359 | 18031 | 50.80 / 50.80 | 0.122833 / 0.122833 | 5 / 5 | 5 / 5 |
| 360 | 12033 | 50.78 / 50.78 | 0.011372 / 0.011372 | 16 / 16 | 16 / 16 |
| 361 | 25017 | 50.71 / 50.71 | 0.140061 / 0.140061 | 72 / 72 | 71 / 71 |
| 362 | 40017 | 50.68 / 50.68 | 0.066701 / 0.066701 | 5 / 5 | 5 / 5 |
| 363 | 25023 | 50.63 / 50.63 | 0.168159 / 0.168159 | 27 / 27 | 27 / 27 |
| 364 | 35001 | 50.63 / 50.63 | 0.519087 / 0.519087 | 18 / 18 | 18 / 18 |
| 365 | 40109 | 50.43 / 50.43 | 0.064154 / 0.064154 | 37 / 37 | 39 / 39 |
| 366 | 51760 | 50.40 / 50.40 | 0.093396 / 0.093396 | 6 / 6 | 6 / 6 |
| 367 | 40027 | 50.37 / 50.37 | 0.074221 / 0.074221 | 10 / 10 | 10 / 10 |
| 368 | 47065 | 50.18 / 50.18 | 0.066192 / 0.066192 | 11 / 11 | 11 / 11 |
| 369 | 29051 | 50.04 / 50.04 | 0.151038 / 0.151038 | 8 / 8 | 8 / 8 |
| 370 | 17141 | 49.99 / 49.99 | 0.085860 / 0.085860 | 5 / 5 | 5 / 5 |
| 371 | 25025 | 49.84 / 49.84 | 0.123381 / 0.123381 | 21 / 21 | 22 / 22 |
| 372 | 47053 | 49.79 / 49.79 | 0.001165 / 0.001165 | 6 / 6 | 6 / 6 |
| 373 | 39033 | 49.78 / 49.78 | 0.063845 / 0.063845 | 6 / 6 | 5 / 5 |
| 374 | 22051 | 49.75 / 49.75 | 0.031027 / 0.031027 | 12 / 12 | 12 / 12 |
| 375 | 47009 | 49.75 / 49.75 | 0.087815 / 0.087815 | 6 / 6 | 6 / 6 |
| 376 | 51041 | 49.70 / 49.70 | 0.084657 / 0.084657 | 6 / 6 | 6 / 6 |
| 377 | 36093 | 49.66 / 49.66 | 0.111819 / 0.111819 | 5 / 5 | 5 / 5 |
| 378 | 09180 | 49.62 / 49.62 | 0.124968 / 0.124968 | 14 / 14 | 14 / 14 |
| 379 | 19111 | 49.56 / 49.56 | 0.153697 / 0.153697 | 6 / 6 | 6 / 6 |
| 380 | 19087 | 49.44 / 49.44 | 0.151869 / 0.151869 | 6 / 6 | 6 / 6 |
| 381 | 17037 | 49.31 / 49.31 | 0.220479 / 0.220479 | 6 / 6 | 6 / 6 |
| 382 | 17089 | 49.26 / 49.26 | 0.218269 / 0.218269 | 25 / 25 | 25 / 25 |
| 383 | 09120 | 49.20 / 49.20 | 0.136708 / 0.136708 | 16 / 16 | 15 / 15 |
| 384 | 17097 | 49.19 / 49.19 | 0.214837 / 0.214837 | 24 / 24 | 23 / 23 |
| 385 | 42085 | 49.12 / 49.12 | 0.436735 / 0.436735 | 10 / 10 | 10 / 10 |
| 386 | 45063 | 49.09 / 49.09 | 0.069513 / 0.069513 | 7 / 7 | 7 / 7 |
| 387 | 18145 | 49.09 / 49.09 | 0.158719 / 0.158719 | 5 / 5 | 5 / 5 |
| 388 | 40125 | 48.98 / 48.98 | 0.058828 / 0.058828 | 6 / 6 | 6 / 6 |
| 389 | 18177 | 48.81 / 48.81 | 0.087846 / 0.087846 | 8 / 8 | 8 / 8 |
| 390 | 37081 | 48.78 / 48.78 | 0.152894 / 0.152894 | 20 / 20 | 20 / 20 |
| 391 | 47187 | 48.76 / 48.76 | 0.231310 / 0.231310 | 5 / 5 | 5 / 5 |
| 392 | 42001 | 48.74 / 48.74 | 0.384906 / 0.384906 | 6 / 6 | 6 / 6 |
| 393 | 25021 | 48.57 / 48.57 | 0.104465 / 0.104465 | 30 / 30 | 32 / 32 |
| 394 | 09140 | 48.39 / 48.39 | 0.145643 / 0.145643 | 23 / 23 | 20 / 20 |
| 395 | 34001 | 48.32 / 48.32 | 0.870781 / 0.870781 | 10 / 10 | 10 / 10 |
| 396 | 39101 | 48.28 / 48.28 | 0.050295 / 0.050295 | 5 / 5 | 6 / 6 |
| 397 | 01015 | 48.27 / 48.27 | 0.014498 / 0.014498 | 5 / 5 | 5 / 5 |
| 398 | 42063 | 48.16 / 48.16 | 0.223587 / 0.223587 | 5 / 5 | 5 / 5 |
| 399 | 19169 | 48.02 / 48.02 | 0.128862 / 0.128862 | 7 / 7 | 7 / 7 |
| 400 | 19163 | 48.00 / 48.00 | 0.161895 / 0.161895 | 11 / 11 | 11 / 11 |
| 401 | 36009 | 47.90 / 47.90 | 0.310436 / 0.310436 | 5 / 5 | 5 / 5 |
| 402 | 48149 | 47.54 / 47.54 | 0.365259 / 0.365259 | 5 / 5 | 5 / 5 |
| 403 | 17043 | 47.44 / 47.44 | 0.169514 / 0.169514 | 38 / 38 | 38 / 38 |
| 404 | 18105 | 47.32 / 47.32 | 0.144038 / 0.144038 | 7 / 7 | 7 / 7 |
| 405 | 18095 | 47.32 / 47.32 | 0.106375 / 0.106375 | 11 / 11 | 11 / 11 |
| 406 | 17197 | 47.27 / 47.27 | 0.195718 / 0.195718 | 16 / 16 | 16 / 16 |
| 407 | 22071 | 47.18 / 47.18 | 0.014160 / 0.014160 | 11 / 11 | 10 / 10 |
| 408 | 40131 | 47.17 / 47.17 | 0.014228 / 0.014228 | 5 / 5 | 5 / 5 |
| 409 | 34009 | 47.07 / 47.07 | 0.505692 / 0.505692 | 7 / 7 | 7 / 7 |
| 410 | 37001 | 46.98 / 46.98 | 0.164005 / 0.164005 | 7 / 7 | 7 / 7 |
| 411 | 18057 | 46.89 / 46.89 | 0.098665 / 0.098665 | 16 / 16 | 17 / 17 |
| 412 | 48441 | 46.88 / 46.88 | 0.103053 / 0.103053 | 12 / 12 | 12 / 12 |
| 413 | 55005 | 46.85 / 46.85 | 0.357949 / 0.357949 | 5 / 5 | 5 / 5 |
| 414 | 17031 | 46.69 / 46.69 | 0.151612 / 0.151612 | 201 / 201 | 201 / 201 |
| 415 | 12031 | 46.67 / 46.67 | 0.032683 / 0.032683 | 33 / 33 | 34 / 34 |
| 416 | 47071 | 46.62 / 46.62 | 0.031703 / 0.031703 | 5 / 5 | 5 / 5 |
| 417 | 47163 | 46.52 / 46.52 | 0.266277 / 0.266277 | 7 / 7 | 7 / 7 |
| 418 | 40121 | 46.40 / 46.40 | 0.016761 / 0.016761 | 6 / 6 | 6 / 6 |
| 419 | 55095 | 46.27 / 46.27 | 0.315217 / 0.315217 | 6 / 6 | 6 / 6 |
| 420 | 18065 | 46.24 / 46.24 | 0.056757 / 0.056757 | 7 / 7 | 7 / 7 |
| 421 | 39075 | 46.23 / 46.23 | 0.033682 / 0.033682 | 5 / 5 | 5 / 5 |
| 422 | 48467 | 46.23 / 46.23 | 0.216702 / 0.216702 | 6 / 6 | 6 / 6 |
| 423 | 18053 | 46.21 / 46.21 | 0.076372 / 0.076372 | 6 / 6 | 6 / 6 |
| 424 | 12057 | 46.20 / 46.20 | 0.004529 / 0.004529 | 30 / 30 | 29 / 29 |
| 425 | 06039 | 46.17 / 46.17 | 0.129293 / 0.129293 | 5 / 5 | 5 / 5 |
| 426 | 36005 | 46.08 / 46.08 | 0.655668 / 0.655668 | 44 / 44 | 44 / 44 |
| 427 | 36081 | 46.01 / 46.01 | 0.628521 / 0.628521 | 55 / 55 | 55 / 55 |
| 428 | 34035 | 45.99 / 45.99 | 0.624024 / 0.624024 | 15 / 15 | 15 / 15 |
| 429 | 34029 | 45.90 / 45.90 | 0.620825 / 0.620825 | 31 / 31 | 32 / 32 |
| 430 | 55109 | 45.77 / 45.77 | 0.408800 / 0.408800 | 8 / 8 | 8 / 8 |
| 431 | 34023 | 45.75 / 45.75 | 0.591069 / 0.591069 | 24 / 24 | 24 / 24 |
| 432 | 55121 | 45.71 / 45.71 | 0.285976 / 0.285976 | 5 / 5 | 5 / 5 |
| 433 | 22033 | 45.58 / 45.58 | 0.091361 / 0.091361 | 25 / 25 | 24 / 24 |
| 434 | 36109 | 45.56 / 45.56 | 0.290540 / 0.290540 | 5 / 5 | 5 / 5 |
| 435 | 36047 | 45.44 / 45.44 | 0.521929 / 0.521929 | 40 / 40 | 39 / 39 |
| 436 | 34025 | 45.28 / 45.28 | 0.506924 / 0.506924 | 33 / 33 | 33 / 33 |
| 437 | 36027 | 45.23 / 45.23 | 0.144872 / 0.144872 | 12 / 12 | 12 / 12 |
| 438 | 18109 | 44.93 / 44.93 | 0.072318 / 0.072318 | 6 / 6 | 6 / 6 |
| 439 | 47157 | 44.92 / 44.92 | 0.088360 / 0.088360 | 26 / 26 | 25 / 25 |
| 440 | 06099 | 44.88 / 44.88 | 0.027414 / 0.027414 | 17 / 17 | 17 / 17 |
| 441 | 26099 | 44.87 / 44.87 | 0.291566 / 0.291566 | 29 / 29 | 29 / 29 |
| 442 | 48499 | 44.83 / 44.83 | 0.311935 / 0.311935 | 5 / 5 | 5 / 5 |
| 443 | 04015 | 44.81 / 44.81 | 0.230645 / 0.230645 | 6 / 6 | 6 / 6 |
| 444 | 39083 | 44.56 / 44.56 | 0.023148 / 0.023148 | 7 / 7 | 6 / 6 |
| 445 | 55059 | 44.38 / 44.38 | 0.078154 / 0.078154 | 7 / 7 | 7 / 7 |
| 446 | 21235 | 44.37 / 44.37 | 0.002296 / 0.002296 | 5 / 5 | 5 / 5 |
| 447 | 19139 | 44.33 / 44.33 | 0.068781 / 0.068781 | 5 / 5 | 5 / 5 |
| 448 | 37151 | 44.31 / 44.31 | 0.077624 / 0.077624 | 6 / 6 | 6 / 6 |
| 449 | 13051 | 44.28 / 44.28 | 0.135844 / 0.135844 | 12 / 12 | 11 / 11 |
| 450 | 37157 | 44.06 / 44.06 | 0.084968 / 0.084968 | 5 / 5 | 5 / 5 |
| 451 | 42055 | 43.99 / 43.99 | 0.521211 / 0.521211 | 9 / 9 | 9 / 9 |
| 452 | 36085 | 43.89 / 43.89 | 0.356511 / 0.356511 | 10 / 10 | 10 / 10 |
| 453 | 12009 | 43.80 / 43.80 | 0.023086 / 0.023086 | 21 / 21 | 21 / 21 |
| 454 | 01095 | 43.73 / 43.73 | 0.033331 / 0.033331 | 5 / 5 | 5 / 5 |
| 455 | 36061 | 43.31 / 43.31 | 0.310136 / 0.310136 | 16 / 16 | 16 / 16 |
| 456 | 17113 | 43.15 / 43.15 | 0.074979 / 0.074979 | 8 / 8 | 7 / 7 |
| 457 | 21151 | 43.12 / 43.12 | 0.041383 / 0.041383 | 5 / 5 | 5 / 5 |
| 458 | 34031 | 42.97 / 42.97 | 0.290239 / 0.290239 | 18 / 18 | 18 / 18 |
| 459 | 06019 | 42.94 / 42.94 | 0.062519 / 0.062519 | 29 / 29 | 30 / 30 |
| 460 | 36059 | 42.91 / 42.91 | 0.288453 / 0.288453 | 36 / 36 | 36 / 36 |
| 461 | 36119 | 42.76 / 42.76 | 0.280967 / 0.280967 | 42 / 42 | 42 / 42 |
| 462 | 37119 | 42.59 / 42.59 | 0.245640 / 0.245640 | 29 / 29 | 28 / 28 |
| 463 | 26125 | 42.44 / 42.44 | 0.134048 / 0.134048 | 45 / 45 | 43 / 43 |
| 464 | 34017 | 42.41 / 42.41 | 0.265427 / 0.265427 | 14 / 14 | 15 / 15 |
| 465 | 47119 | 42.28 / 42.28 | 0.085868 / 0.085868 | 6 / 6 | 6 / 6 |
| 466 | 21009 | 42.25 / 42.25 | 0.725903 / 0.725903 | 5 / 5 | 5 / 5 |
| 467 | 17111 | 42.17 / 42.17 | 0.072640 / 0.072640 | 11 / 11 | 10 / 10 |
| 468 | 18059 | 42.12 / 42.12 | 0.040640 / 0.040640 | 5 / 5 | 5 / 5 |
| 469 | 34013 | 42.12 / 42.12 | 0.252618 / 0.252618 | 31 / 31 | 32 / 32 |
| 470 | 18133 | 42.10 / 42.10 | 0.023697 / 0.023697 | 5 / 5 | 5 / 5 |
| 471 | 37159 | 42.05 / 42.05 | 0.223550 / 0.223550 | 9 / 9 | 9 / 9 |
| 472 | 34021 | 41.97 / 41.97 | 0.344845 / 0.344845 | 16 / 16 | 16 / 16 |
| 473 | 48005 | 41.90 / 41.90 | 0.037795 / 0.037795 | 8 / 8 | 7 / 7 |
| 474 | 34003 | 41.79 / 41.79 | 0.319172 / 0.319172 | 29 / 29 | 29 / 29 |
| 475 | 36103 | 41.69 / 41.69 | 0.233067 / 0.233067 | 41 / 41 | 41 / 41 |
| 476 | 18067 | 41.69 / 41.69 | 0.027992 / 0.027992 | 7 / 7 | 7 / 7 |
| 477 | 18127 | 41.68 / 41.68 | 0.093071 / 0.093071 | 10 / 10 | 10 / 10 |
| 478 | 48213 | 41.68 / 41.68 | 0.103944 / 0.103944 | 6 / 6 | 5 / 5 |
| 479 | 01089 | 41.50 / 41.50 | 0.002911 / 0.002911 | 12 / 12 | 12 / 12 |
| 480 | 37097 | 41.45 / 41.45 | 0.203929 / 0.203929 | 5 / 5 | 5 / 5 |
| 481 | 45007 | 41.34 / 41.34 | 0.056626 / 0.056626 | 5 / 5 | 5 / 5 |
| 482 | 29161 | 41.31 / 41.31 | 0.019530 / 0.019530 | 6 / 6 | 6 / 6 |
| 483 | 37025 | 41.28 / 41.28 | 0.194953 / 0.194953 | 7 / 7 | 6 / 6 |
| 484 | 12105 | 41.22 / 41.22 | 0.001924 / 0.001924 | 25 / 25 | 25 / 25 |
| 485 | 16001 | 41.16 / 41.16 | 0.144990 / 0.144990 | 14 / 14 | 14 / 14 |
| 486 | 37071 | 41.13 / 41.13 | 0.192078 / 0.192078 | 10 / 10 | 10 / 10 |
| 487 | 25001 | 41.12 / 41.12 | 0.114317 / 0.114317 | 15 / 15 | 15 / 15 |
| 488 | 48001 | 41.10 / 41.10 | 0.092438 / 0.092438 | 6 / 6 | 6 / 6 |
| 489 | 36071 | 41.09 / 41.09 | 0.058879 / 0.058879 | 10 / 10 | 10 / 10 |
| 490 | 27003 | 40.93 / 40.93 | 0.171830 / 0.171830 | 6 / 6 | 6 / 6 |
| 491 | 34027 | 40.86 / 40.86 | 0.207226 / 0.207226 | 21 / 21 | 21 / 21 |
| 492 | 26139 | 40.65 / 40.65 | 0.056508 / 0.056508 | 10 / 10 | 11 / 11 |
| 493 | 19153 | 40.62 / 40.62 | 0.073939 / 0.073939 | 29 / 29 | 28 / 28 |
| 494 | 04025 | 40.56 / 40.56 | 0.149228 / 0.149228 | 7 / 7 | 7 / 7 |
| 495 | 18089 | 40.49 / 40.49 | 0.063355 / 0.063355 | 20 / 20 | 20 / 20 |
| 496 | 15003 | 40.38 / 40.38 | 0.307716 / 0.307716 | 26 / 26 | 26 / 26 |
| 497 | 16027 | 40.31 / 40.31 | 0.123812 / 0.123812 | 7 / 7 | 7 / 7 |
| 498 | 34037 | 40.30 / 40.30 | 0.328673 / 0.328673 | 5 / 5 | 5 / 5 |
| 499 | 18097 | 40.26 / 40.26 | 0.027437 / 0.027437 | 46 / 46 | 45 / 45 |
| 500 | 27123 | 40.12 / 40.12 | 0.149301 / 0.149301 | 28 / 28 | 28 / 28 |
| 501 | 19127 | 40.05 / 40.05 | 0.052897 / 0.052897 | 5 / 5 | 5 / 5 |
| 502 | 17115 | 39.99 / 39.99 | 0.038680 / 0.038680 | 6 / 6 | 6 / 6 |
| 503 | 19049 | 39.97 / 39.97 | 0.091876 / 0.091876 | 10 / 10 | 9 / 9 |
| 504 | 47165 | 39.88 / 39.88 | 0.053980 / 0.053980 | 6 / 6 | 6 / 6 |
| 505 | 39081 | 39.73 / 39.73 | 0.000000 / 0.000000 | 6 / 6 | 6 / 6 |
| 506 | 36111 | 39.73 / 39.73 | 0.241114 / 0.241114 | 7 / 7 | 7 / 7 |
| 507 | 18063 | 39.72 / 39.72 | 0.022939 / 0.022939 | 9 / 9 | 9 / 9 |
| 508 | 48183 | 39.71 / 39.71 | 0.068944 / 0.068944 | 13 / 13 | 13 / 13 |
| 509 | 05031 | 39.69 / 39.69 | 0.000000 / 0.000000 | 6 / 6 | 5 / 5 |
| 510 | 18157 | 39.55 / 39.55 | 0.243129 / 0.243129 | 11 / 11 | 11 / 11 |
| 511 | 55101 | 39.52 / 39.52 | 0.662813 / 0.662813 | 6 / 6 | 6 / 6 |
| 512 | 19099 | 39.41 / 39.41 | 0.059328 / 0.059328 | 5 / 5 | 5 / 5 |
| 513 | 48375 | 39.40 / 39.40 | 0.002497 / 0.002497 | 9 / 9 | 9 / 9 |
| 514 | 47001 | 39.35 / 39.35 | 0.024807 / 0.024807 | 5 / 5 | 5 / 5 |
| 515 | 18093 | 39.18 / 39.18 | 0.165926 / 0.165926 | 6 / 6 | 6 / 6 |
| 516 | 27171 | 39.05 / 39.05 | 0.123013 / 0.123013 | 7 / 7 | 7 / 7 |
| 517 | 18081 | 38.89 / 38.89 | 0.016702 / 0.016702 | 10 / 10 | 10 / 10 |
| 518 | 18027 | 38.86 / 38.86 | 0.102179 / 0.102179 | 5 / 5 | 5 / 5 |
| 519 | 06023 | 38.79 / 38.79 | 1.351648 / 1.351648 | 5 / 5 | 5 / 5 |
| 520 | 42027 | 38.79 / 38.79 | 0.107626 / 0.107626 | 6 / 6 | 6 / 6 |
| 521 | 27163 | 38.74 / 38.74 | 0.116815 / 0.116815 | 8 / 8 | 8 / 8 |
| 522 | 34039 | 38.70 / 38.70 | 0.142475 / 0.142475 | 23 / 23 | 23 / 23 |
| 523 | 55117 | 38.60 / 38.60 | 0.888265 / 0.888265 | 8 / 8 | 8 / 8 |
| 524 | 53073 | 38.54 / 38.54 | 0.193922 / 0.193922 | 8 / 8 | 8 / 8 |
| 525 | 40137 | 38.38 / 38.38 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 526 | 19193 | 38.26 / 38.26 | 0.086775 / 0.086775 | 8 / 8 | 9 / 9 |
| 527 | 48355 | 38.22 / 38.22 | 0.000240 / 0.000240 | 14 / 14 | 14 / 14 |
| 528 | 37179 | 38.02 / 38.02 | 0.120717 / 0.120717 | 7 / 7 | 7 / 7 |
| 529 | 48259 | 37.94 / 37.94 | 0.141132 / 0.141132 | 6 / 6 | 6 / 6 |
| 530 | 30029 | 37.92 / 37.92 | 0.280217 / 0.280217 | 5 / 5 | 5 / 5 |
| 531 | 06055 | 37.77 / 37.77 | 0.512705 / 0.512705 | 6 / 6 | 6 / 6 |
| 532 | 45091 | 37.57 / 37.57 | 0.104018 / 0.104018 | 8 / 8 | 8 / 8 |
| 533 | 29023 | 37.49 / 37.49 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 534 | 29091 | 37.49 / 37.49 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 535 | 29201 | 37.49 / 37.49 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 536 | 13121 | 37.39 / 37.39 | 0.190815 / 0.190815 | 18 / 18 | 17 / 17 |
| 537 | 12086 | 37.37 / 37.37 | 0.087230 / 0.087230 | 54 / 54 | 54 / 54 |
| 538 | 26163 | 37.36 / 37.36 | 0.027978 / 0.027978 | 62 / 62 | 62 / 62 |
| 539 | 18083 | 37.30 / 37.30 | 0.074197 / 0.074197 | 6 / 6 | 6 / 6 |
| 540 | 28011 | 37.07 / 37.07 | 0.030714 / 0.030714 | 5 / 5 | 5 / 5 |
| 541 | 18011 | 36.94 / 36.94 | 0.092777 / 0.092777 | 6 / 6 | 5 / 5 |
| 542 | 29029 | 36.84 / 36.84 | 0.000709 / 0.000709 | 5 / 5 | 5 / 5 |
| 543 | 19181 | 36.83 / 36.83 | 0.099790 / 0.099790 | 6 / 6 | 6 / 6 |
| 544 | 36101 | 36.78 / 36.78 | 0.041780 / 0.041780 | 6 / 6 | 6 / 6 |
| 545 | 55071 | 36.69 / 36.69 | 0.437836 / 0.437836 | 6 / 6 | 6 / 6 |
| 546 | 39107 | 36.62 / 36.62 | 0.322822 / 0.322822 | 6 / 6 | 6 / 6 |
| 547 | 26093 | 36.24 / 36.24 | 0.018587 / 0.018587 | 6 / 6 | 6 / 6 |
| 548 | 29097 | 36.04 / 36.04 | 0.001406 / 0.001406 | 7 / 7 | 7 / 7 |
| 549 | 48073 | 35.98 / 35.98 | 0.030573 / 0.030573 | 6 / 6 | 6 / 6 |
| 550 | 21227 | 35.95 / 35.95 | 0.004785 / 0.004785 | 7 / 7 | 7 / 7 |
| 551 | 39037 | 35.63 / 35.63 | 0.219601 / 0.219601 | 6 / 6 | 6 / 6 |
| 552 | 36087 | 35.51 / 35.51 | 0.076603 / 0.076603 | 10 / 10 | 10 / 10 |
| 553 | 36013 | 35.41 / 35.41 | 0.031392 / 0.031392 | 6 / 6 | 5 / 5 |
| 554 | 48091 | 35.39 / 35.39 | 0.085851 / 0.085851 | 6 / 6 | 6 / 6 |
| 555 | 41071 | 35.16 / 35.16 | 0.688650 / 0.688650 | 6 / 6 | 6 / 6 |
| 556 | 41047 | 35.15 / 35.15 | 0.092198 / 0.092198 | 8 / 8 | 8 / 8 |
| 557 | 18077 | 34.94 / 34.94 | 0.062741 / 0.062741 | 5 / 5 | 5 / 5 |
| 558 | 48041 | 34.91 / 34.91 | 0.072497 / 0.072497 | 7 / 7 | 7 / 7 |
| 559 | 27037 | 34.69 / 34.69 | 0.048212 / 0.048212 | 8 / 8 | 9 / 9 |
| 560 | 12011 | 34.38 / 34.38 | 0.038942 / 0.038942 | 33 / 33 | 33 / 33 |
| 561 | 15007 | 34.00 / 34.00 | 0.400851 / 0.400851 | 5 / 5 | 5 / 5 |
| 562 | 05143 | 33.98 / 33.98 | 0.128274 / 0.128274 | 12 / 12 | 12 / 12 |
| 563 | 12095 | 33.74 / 33.74 | 0.040269 / 0.040269 | 34 / 34 | 35 / 35 |
| 564 | 49053 | 33.71 / 33.71 | 0.003273 / 0.003273 | 8 / 8 | 8 / 8 |
| 565 | 53077 | 33.53 / 33.53 | 0.056641 / 0.056641 | 10 / 10 | 10 / 10 |
| 566 | 41005 | 33.52 / 33.52 | 0.372562 / 0.372562 | 13 / 13 | 13 / 13 |
| 567 | 48061 | 33.27 / 33.27 | 0.021952 / 0.021952 | 14 / 14 | 14 / 14 |
| 568 | 55141 | 32.92 / 32.92 | 0.155504 / 0.155504 | 5 / 5 | 5 / 5 |
| 569 | 21093 | 32.86 / 32.86 | 0.277515 / 0.277515 | 7 / 7 | 7 / 7 |
| 570 | 39063 | 32.74 / 32.74 | 0.122895 / 0.122895 | 6 / 6 | 6 / 6 |
| 571 | 41051 | 32.74 / 32.74 | 0.294992 / 0.294992 | 33 / 33 | 32 / 32 |
| 572 | 06065 | 32.67 / 32.67 | 0.058796 / 0.058796 | 54 / 54 | 53 / 53 |
| 573 | 55075 | 32.60 / 32.60 | 0.196569 / 0.196569 | 5 / 5 | 5 / 5 |
| 574 | 55135 | 32.35 / 32.35 | 0.895654 / 0.895654 | 8 / 8 | 8 / 8 |
| 575 | 53011 | 32.31 / 32.31 | 0.268231 / 0.268231 | 8 / 8 | 8 / 8 |
| 576 | 13067 | 32.29 / 32.29 | 0.064431 / 0.064431 | 13 / 13 | 13 / 13 |
| 577 | 18091 | 32.05 / 32.05 | 0.049730 / 0.049730 | 5 / 5 | 5 / 5 |
| 578 | 27053 | 32.03 / 32.03 | 0.022192 / 0.022192 | 54 / 54 | 53 / 53 |
| 579 | 06071 | 31.96 / 31.96 | 0.053805 / 0.053805 | 54 / 54 | 54 / 54 |
| 580 | 05139 | 31.83 / 31.83 | 0.000255 / 0.000255 | 5 / 5 | 5 / 5 |
| 581 | 04013 | 31.69 / 31.69 | 0.106470 / 0.106470 | 78 / 78 | 77 / 77 |
| 582 | 15001 | 31.55 / 31.55 | 0.135660 / 0.135660 | 7 / 7 | 7 / 7 |
| 583 | 18037 | 31.53 / 31.53 | 0.010885 / 0.010885 | 7 / 7 | 7 / 7 |
| 584 | 12069 | 31.37 / 31.37 | 0.018270 / 0.018270 | 17 / 17 | 17 / 17 |
| 585 | 13135 | 31.37 / 31.37 | 0.051898 / 0.051898 | 11 / 11 | 11 / 11 |
| 586 | 12099 | 31.25 / 31.25 | 0.010876 / 0.010876 | 54 / 54 | 54 / 54 |
| 587 | 48029 | 31.22 / 31.22 | 0.029599 / 0.029599 | 62 / 62 | 62 / 62 |
| 588 | 48245 | 31.04 / 31.04 | 0.049954 / 0.049954 | 14 / 14 | 14 / 14 |
| 589 | 01077 | 30.91 / 30.91 | 0.004999 / 0.004999 | 5 / 5 | 5 / 5 |
| 590 | 06061 | 30.86 / 30.86 | 0.045542 / 0.045542 | 10 / 10 | 10 / 10 |
| 591 | 26021 | 30.86 / 30.86 | 0.001171 / 0.001171 | 7 / 7 | 7 / 7 |
| 592 | 06067 | 30.75 / 30.75 | 0.032727 / 0.032727 | 37 / 37 | 34 / 34 |
| 593 | 55111 | 30.72 / 30.72 | 0.420101 / 0.420101 | 5 / 5 | 5 / 5 |
| 594 | 55127 | 30.43 / 30.43 | 0.321873 / 0.321873 | 7 / 7 | 7 / 7 |
| 595 | 48141 | 30.38 / 30.38 | 0.002680 / 0.002680 | 22 / 22 | 22 / 22 |
| 596 | 48293 | 30.29 / 30.29 | 0.001581 / 0.001581 | 5 / 5 | 5 / 5 |
| 597 | 13089 | 30.27 / 30.27 | 0.109514 / 0.109514 | 17 / 17 | 18 / 18 |
| 598 | 12117 | 30.23 / 30.23 | 0.008132 / 0.008132 | 10 / 10 | 10 / 10 |
| 599 | 12097 | 30.06 / 30.06 | 0.007175 / 0.007175 | 10 / 10 | 10 / 10 |
| 600 | 47125 | 29.96 / 29.96 | 0.549023 / 0.549023 | 5 / 5 | 5 / 5 |
| 601 | 37101 | 29.83 / 29.83 | 0.362230 / 0.362230 | 5 / 5 | 5 / 5 |
| 602 | 06077 | 29.78 / 29.78 | 0.007740 / 0.007740 | 24 / 24 | 24 / 24 |
| 603 | 18169 | 29.68 / 29.68 | 0.214741 / 0.214741 | 8 / 8 | 8 / 8 |
| 604 | 16083 | 29.61 / 29.61 | 0.019439 / 0.019439 | 5 / 5 | 5 / 5 |
| 605 | 06113 | 29.61 / 29.61 | 0.021247 / 0.021247 | 6 / 6 | 6 / 6 |
| 606 | 48039 | 29.52 / 29.52 | 0.164157 / 0.164157 | 13 / 13 | 13 / 13 |
| 607 | 01101 | 29.42 / 29.42 | 0.000000 / 0.000000 | 8 / 8 | 8 / 8 |
| 608 | 45051 | 29.41 / 29.41 | 0.021659 / 0.021659 | 8 / 8 | 8 / 8 |
| 609 | 28059 | 29.36 / 29.36 | 0.000000 / 0.000000 | 6 / 6 | 6 / 6 |
| 610 | 25015 | 29.33 / 29.33 | 0.166675 / 0.166675 | 5 / 5 | 5 / 5 |
| 611 | 48187 | 29.33 / 29.33 | 0.010112 / 0.010112 | 8 / 8 | 8 / 8 |
| 612 | 40013 | 29.20 / 29.20 | 0.010261 / 0.010261 | 5 / 5 | 5 / 5 |
| 613 | 40079 | 29.20 / 29.20 | 0.000000 / 0.000000 | 6 / 6 | 6 / 6 |
| 614 | 06073 | 29.15 / 29.15 | 0.137787 / 0.137787 | 79 / 79 | 81 / 81 |
| 615 | 39011 | 29.12 / 29.12 | 0.048382 / 0.048382 | 7 / 7 | 8 / 8 |
| 616 | 55027 | 28.88 / 28.88 | 0.275517 / 0.275517 | 10 / 10 | 10 / 10 |
| 617 | 48199 | 28.85 / 28.85 | 0.011419 / 0.011419 | 5 / 5 | 5 / 5 |
| 618 | 45013 | 28.84 / 28.84 | 0.111428 / 0.111428 | 7 / 7 | 7 / 7 |
| 619 | 41067 | 28.70 / 28.70 | 0.118235 / 0.118235 | 9 / 9 | 9 / 9 |
| 620 | 37183 | 28.63 / 28.63 | 0.237839 / 0.237839 | 20 / 20 | 19 / 19 |
| 621 | 04027 | 28.47 / 28.47 | 0.108452 / 0.108452 | 6 / 6 | 6 / 6 |
| 622 | 48215 | 28.24 / 28.24 | 0.010553 / 0.010553 | 22 / 22 | 22 / 22 |
| 623 | 48367 | 28.07 / 28.07 | 0.296769 / 0.296769 | 9 / 9 | 9 / 9 |
| 624 | 18085 | 27.68 / 27.68 | 0.145901 / 0.145901 | 6 / 6 | 6 / 6 |
| 625 | 12019 | 27.53 / 27.53 | 0.000000 / 0.000000 | 12 / 12 | 12 / 12 |
| 626 | 06107 | 27.29 / 27.29 | 0.004148 / 0.004148 | 16 / 16 | 16 / 16 |
| 627 | 06037 | 27.25 / 27.25 | 0.070587 / 0.070587 | 363 / 363 | 363 / 363 |
| 628 | 55043 | 26.89 / 26.89 | 0.134315 / 0.134315 | 7 / 7 | 7 / 7 |
| 629 | 26057 | 26.89 / 26.89 | 0.071802 / 0.071802 | 5 / 5 | 5 / 5 |
| 630 | 48167 | 26.86 / 26.86 | 0.084218 / 0.084218 | 12 / 12 | 12 / 12 |
| 631 | 26065 | 26.42 / 26.42 | 0.144760 / 0.144760 | 9 / 9 | 9 / 9 |
| 632 | 55087 | 26.19 / 26.19 | 0.163001 / 0.163001 | 7 / 7 | 7 / 7 |
| 633 | 53067 | 26.14 / 26.14 | 0.297306 / 0.297306 | 7 / 7 | 7 / 7 |
| 634 | 05007 | 26.00 / 26.00 | 0.006336 / 0.006336 | 12 / 12 | 13 / 13 |
| 635 | 08059 | 25.57 / 25.57 | 0.285105 / 0.285105 | 23 / 23 | 23 / 23 |
| 636 | 48201 | 25.54 / 25.54 | 0.055947 / 0.055947 | 97 / 97 | 95 / 95 |
| 637 | 29101 | 25.41 / 25.41 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 638 | 12021 | 25.24 / 25.24 | 0.036270 / 0.036270 | 11 / 11 | 11 / 11 |
| 639 | 48339 | 25.20 / 25.20 | 0.049287 / 0.049287 | 11 / 11 | 11 / 11 |
| 640 | 08035 | 25.05 / 25.05 | 0.246338 / 0.246338 | 7 / 7 | 7 / 7 |
| 641 | 06059 | 24.88 / 24.88 | 0.032148 / 0.032148 | 71 / 71 | 71 / 71 |
| 642 | 53033 | 24.76 / 24.76 | 0.063030 / 0.063030 | 46 / 46 | 44 / 44 |
| 643 | 53053 | 24.67 / 24.67 | 0.061372 / 0.061372 | 21 / 21 | 20 / 20 |
| 644 | 53035 | 24.27 / 24.27 | 0.257584 / 0.257584 | 9 / 9 | 9 / 9 |
| 645 | 06075 | 24.24 / 24.24 | 0.276413 / 0.276413 | 17 / 17 | 17 / 17 |
| 646 | 08031 | 24.17 / 24.17 | 0.202748 / 0.202748 | 23 / 23 | 23 / 23 |
| 647 | 06085 | 24.16 / 24.16 | 0.114043 / 0.114043 | 48 / 48 | 48 / 48 |
| 648 | 53061 | 24.09 / 24.09 | 0.051317 / 0.051317 | 17 / 17 | 17 / 17 |
| 649 | 18113 | 23.93 / 23.93 | 0.041531 / 0.041531 | 5 / 5 | 5 / 5 |
| 650 | 26115 | 23.38 / 23.38 | 0.027103 / 0.027103 | 7 / 7 | 7 / 7 |
| 651 | 41043 | 23.16 / 23.16 | 0.248564 / 0.248564 | 5 / 5 | 5 / 5 |
| 652 | 08001 | 23.09 / 23.09 | 0.142111 / 0.142111 | 14 / 14 | 14 / 14 |
| 653 | 06013 | 22.89 / 22.89 | 0.186079 / 0.186079 | 30 / 30 | 29 / 29 |
| 654 | 06001 | 22.59 / 22.59 | 0.170382 / 0.170382 | 68 / 68 | 68 / 68 |
| 655 | 06087 | 22.50 / 22.50 | 0.422512 / 0.422512 | 7 / 7 | 7 / 7 |
| 656 | 06097 | 22.38 / 22.38 | 0.053573 / 0.053573 | 18 / 18 | 18 / 18 |
| 657 | 26147 | 22.37 / 22.37 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 658 | 06081 | 22.09 / 22.09 | 0.145840 / 0.145840 | 14 / 14 | 14 / 14 |
| 659 | 48251 | 22.04 / 22.04 | 0.050167 / 0.050167 | 9 / 9 | 9 / 9 |
| 660 | 01003 | 21.83 / 21.83 | 0.000000 / 0.000000 | 7 / 7 | 7 / 7 |
| 661 | 48157 | 21.76 / 21.76 | 0.005890 / 0.005890 | 15 / 15 | 14 / 14 |
| 662 | 06111 | 21.74 / 21.74 | 0.039451 / 0.039451 | 19 / 19 | 19 / 19 |
| 663 | 18069 | 21.74 / 21.74 | 0.041198 / 0.041198 | 5 / 5 | 5 / 5 |
| 664 | 48397 | 21.45 / 21.45 | 0.038771 / 0.038771 | 5 / 5 | 5 / 5 |
| 665 | 48147 | 21.41 / 21.41 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 666 | 48277 | 21.41 / 21.41 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 667 | 48349 | 21.41 / 21.41 | 0.000000 / 0.000000 | 6 / 6 | 6 / 6 |
| 668 | 48121 | 21.20 / 21.20 | 0.070489 / 0.070489 | 18 / 18 | 18 / 18 |
| 669 | 48113 | 21.13 / 21.13 | 0.033698 / 0.033698 | 83 / 83 | 81 / 81 |
| 670 | 48439 | 20.98 / 20.98 | 0.032269 / 0.032269 | 70 / 70 | 70 / 70 |
| 671 | 24021 | 20.71 / 20.71 | 0.278554 / 0.278554 | 8 / 8 | 8 / 8 |
| 672 | 48049 | 20.55 / 20.55 | 0.003402 / 0.003402 | 7 / 7 | 7 / 7 |
| 673 | 06041 | 20.50 / 20.50 | 0.085669 / 0.085669 | 10 / 10 | 11 / 11 |
| 674 | 08005 | 20.27 / 20.27 | 0.062056 / 0.062056 | 19 / 19 | 19 / 19 |
| 675 | 48231 | 20.01 / 20.01 | 0.017997 / 0.017997 | 5 / 5 | 5 / 5 |
| 676 | 18137 | 19.99 / 19.99 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 677 | 11001 | 19.96 / 19.96 | 0.284830 / 0.284830 | 17 / 17 | 16 / 16 |
| 678 | 35045 | 19.84 / 19.84 | 0.224746 / 0.224746 | 6 / 6 | 6 / 6 |
| 679 | 48139 | 19.77 / 19.77 | 0.052596 / 0.052596 | 10 / 10 | 10 / 10 |
| 680 | 48085 | 19.49 / 19.49 | 0.027559 / 0.027559 | 22 / 22 | 22 / 22 |
| 681 | 06057 | 18.90 / 18.90 | 0.285513 / 0.285513 | 5 / 5 | 5 / 5 |
| 682 | 24033 | 18.68 / 18.68 | 0.166899 / 0.166899 | 19 / 19 | 19 / 19 |
| 683 | 06029 | 18.61 / 18.61 | 0.051034 / 0.051034 | 17 / 17 | 17 / 17 |
| 684 | 24031 | 18.30 / 18.30 | 0.118211 / 0.118211 | 34 / 34 | 32 / 32 |
| 685 | 08043 | 17.84 / 17.84 | 0.151489 / 0.151489 | 6 / 6 | 6 / 6 |
| 686 | 12073 | 17.82 / 17.82 | 0.000211 / 0.000211 | 8 / 8 | 8 / 8 |
| 687 | 06083 | 17.72 / 17.72 | 0.223091 / 0.223091 | 14 / 14 | 14 / 14 |
| 688 | 32003 | 17.47 / 17.47 | 0.077235 / 0.077235 | 42 / 42 | 42 / 42 |
| 689 | 06053 | 17.31 / 17.31 | 0.006957 / 0.006957 | 13 / 13 | 14 / 14 |
| 690 | 51107 | 17.03 / 17.03 | 0.106522 / 0.106522 | 5 / 5 | 5 / 5 |
| 691 | 49011 | 16.92 / 16.92 | 0.420437 / 0.420437 | 7 / 7 | 6 / 6 |
| 692 | 48285 | 16.70 / 16.70 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 693 | 08013 | 16.24 / 16.24 | 0.347703 / 0.347703 | 10 / 10 | 10 / 10 |
| 694 | 13153 | 16.10 / 16.10 | 0.214873 / 0.214873 | 5 / 5 | 5 / 5 |
| 695 | 49035 | 15.17 / 15.17 | 0.120121 / 0.120121 | 34 / 34 | 34 / 34 |
| 696 | 35013 | 14.82 / 14.82 | 0.108261 / 0.108261 | 6 / 6 | 6 / 6 |
| 697 | 48479 | 14.64 / 14.64 | 0.036914 / 0.036914 | 5 / 5 | 6 / 6 |
| 698 | 12005 | 14.52 / 14.52 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 699 | 32031 | 14.11 / 14.11 | 0.055467 / 0.055467 | 9 / 9 | 9 / 9 |
| 700 | 51059 | 14.09 / 14.09 | 0.005521 / 0.005521 | 13 / 13 | 13 / 13 |
| 701 | 49049 | 13.67 / 13.67 | 0.076048 / 0.076048 | 14 / 14 | 14 / 14 |
| 702 | 48257 | 12.39 / 12.39 | 0.000000 / 0.000000 | 8 / 8 | 8 / 8 |
| 703 | 18039 | 12.27 / 12.27 | 0.194863 / 0.194863 | 13 / 13 | 13 / 13 |
| 704 | 49057 | 12.12 / 12.12 | 0.010718 / 0.010718 | 11 / 11 | 11 / 11 |
| 705 | 48491 | 11.37 / 11.37 | 0.141749 / 0.141749 | 15 / 15 | 15 / 15 |
| 706 | 48055 | 11.36 / 11.36 | 0.139408 / 0.139408 | 5 / 5 | 5 / 5 |
| 707 | 48209 | 10.89 / 10.89 | 0.104751 / 0.104751 | 6 / 6 | 6 / 6 |
| 708 | 06079 | 10.88 / 10.88 | 0.000000 / 0.000000 | 7 / 7 | 6 / 6 |
| 709 | 06047 | 10.82 / 10.82 | 0.002065 / 0.002065 | 10 / 10 | 10 / 10 |
| 710 | 48135 | 10.71 / 10.71 | 0.003867 / 0.003867 | 6 / 6 | 6 / 6 |
| 711 | 12091 | 9.89 / 9.89 | 0.000244 / 0.000244 | 8 / 8 | 7 / 7 |
| 712 | 48453 | 9.70 / 9.70 | 0.040213 / 0.040213 | 28 / 28 | 28 / 28 |
| 713 | 18005 | 9.22 / 9.22 | 0.328618 / 0.328618 | 6 / 6 | 6 / 6 |
| 714 | 48021 | 5.58 / 5.58 | 0.000000 / 0.000000 | 5 / 5 | 5 / 5 |
| 715 | 08123 | 5.26 / 5.26 | 0.167083 / 0.167083 | 8 / 8 | 8 / 8 |
| 716 | 26005 | 4.94 / 4.94 | 0.013533 / 0.013533 | 6 / 6 | 6 / 6 |
| 717 | 48329 | 3.63 / 3.63 | 0.011233 / 0.011233 | 5 / 5 | 5 / 5 |
