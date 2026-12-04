# Response to MVP feedback — Nurse Market Explorer

We implemented the required fixes and verified the final product against the original data, calculation mutations, complete tests, clean ZIP and anonymous live browser. References below use the report’s original R/O numbering. The final validation’s sections 1–4, full comparison appendix and linked evidence are the supporting record. Historic MVP files remain for provenance; the root documents describe the final release.

## R1.1 — quarter-specific zero contract use

Implemented exact zero/positive/unavailable indicators by quarter in the ranked table, map/scatter tooltips, county evidence, shortlist and CSV. Scores and eligibility are not altered by this display fix. Positive small rates are not mislabeled as zero. See validation 1, 4; src/contract_status.py and team-integration tests.

**Location:** Validation §1 (Design: features and weights) and §4 (Tests and hardening).

## R1.2 — why equal weights

Validation 1 explains the account manager’s joint need for observed buying and workforce context, why neither is assigned dominance without evidence, and that equal exponents are a screening assumption rather than an estimated business relationship. The app also explains this beside the formula.

**Location:** Validation §1 (Design: features and weights) and §4 (Tests and hardening).

## R2.1 — facility names and cities

Quarter-specific names/cities are read from the original PBJ rows and shown in facility evidence; provider IDs remain the keys. Conflicts are withheld and incomplete values labeled. Maya now uses named lead preparation and states what current verification still requires. Validation 2/Maya and 4; src/facility_identity.py. Sophia now explicitly judges the reversed prior-quarter ordering and higher Olmsted lower-of-two rate; Maya names the different prior-quarter volume leader. Both explain why the limited current-quarter verification rule is retained.

**Location:** Validation §2 (Sophia Chen and Maya Patel cases), §3 (Individual buying-home comparisons), and §4 (Regression coverage).

## R2.2(a,b) — buyers and the 0.55 gate

Sophia reports buying homes and concentration in both counties and quarters: current-quarter Lauderdale has 2 buyers of 9 reporters, versus 7 of 8 in Olmsted. Her conclusion is restricted to investigating the concentrated buyers. The 0.55 current-rate gate is explicitly an assumed internal screen; sensitivity near it is shown. Validation 2/Sophia. Sophia now explicitly judges the reversed prior-quarter ordering and higher Olmsted lower-of-two rate; Maya names the different prior-quarter volume leader. Both explain why the limited current-quarter verification rule is retained.

**Location:** Validation §2 (Sophia Chen and Maya Patel cases), §3 (Individual buying-home comparisons), and §4 (Regression coverage).

## R3.1 — county/address mismatches

All eleven flagged provider/address decisions are applied before aggregation, preserving the daily hours and census. Validation 4 lists every corrected provider and all affected county-hour/rate/home changes, including Hinds and the new Bolivar eligibility. The reviewed correction file and original-source audit are committed.

**Location:** Validation §4, Address corrections and their county effects — R3.1.

## R4.1 — unavailable counties

Map tooltips and an explanatory county table identify missing required occupation measures. Durham’s missing RN workforce estimate is stated plainly. Missing wages remain distinct from missing employment/density. Validation 4; src/views.py missing_reason.

**Location:** Validation §2 (Sophia/Priya cases) and §4 (Unusual selections, Tiny groups, and Consistency).

## R4.2 — actionable empty results

Grant’s guidance is retained and verified: Vermont at five homes names the home gate and recommends four, which returns four counties. No setting changes automatically. Browser and unit checks cover the actual recommendation. Validation 4 and browser-live results.

**Location:** Validation §2 (Sophia/Priya cases) and §4 (Unusual selections, Tiny groups, and Consistency).

## R4.3 — sparse county evidence and outside-filter context

Lorraine’s county-specific caution appears next to sparse ranking/context/detail/shortlist evidence. Filtered counties are identified as outside filters, not represented as ranked. Buyer concentration is separately shown even above five reporters. Validation 2/Priya, Sophia; 4; test_small_home_warning.py.

**Location:** Validation §2 (Sophia/Priya cases) and §4 (Unusual selections, Tiny groups, and Consistency).

## R5.1(a,b) — labels, units, missing wages

Ranked and shortlist tables use plain column labels and units; both reporting-home counts are nearer the front. The detail uses readable missing-wage text and dollar signs. Facility/buyer tables have explicit units. Wide supplementary fields remain horizontally scrollable. Validation 2 and 4.

**Location:** Validation §4 (Five kinds of hardening), plus browser-live/results.json and browser-live-isolated/results.json.

## R5.2 — displayed/applied HPRD minimum

The widget displays eight decimals and normalizes input to that same precision before applying it. Browser checks type 0.0001 and verify 0.00010000; the filter does not silently display 0.00. Rates relevant to gates show six decimals. Validation 4.

**Location:** Validation §4 (Five kinds of hardening), plus browser-live/results.json and browser-live-isolated/results.json.

## R5.3 — every named selection route

The national map uses a bundled, token-free county chart with real selection events. Actual pointer checks verify map, scatterplot and ranked-table selection to the county panel. Validation 4 and browser-live results; final demo shows the map path.

**Location:** Validation §4 (Five kinds of hardening), plus browser-live/results.json and browser-live-isolated/results.json.

## R6.1(a,b) — named alternatives and switching user

Validation 1 compares PBJ320 and NursingHome411 for the same research decision, identifies their advantages for ownership/history/quality analysis, and identifies the agency account manager who would switch from manual staffing downloads plus a separate BLS join. No universal superiority claim remains.

**Location:** Validation §1, Named alternatives and when switching is useful.

## R7.1(a,b) — final status and a meaningful fixed-score test

Root README and validation describe final behavior and source limits. They contain no candidate/unresolved status banner. The filtered-view score test has explicit expected scores and is killed by a mutation that replaces them. Validation 4 and mutation outputs. The repaired snapshot now has portable artifact paths and consistent dependent manifests; the complete 158-test suite passed from clean archives on both Windows and Ubuntu Linux. macOS was not available and is not claimed as tested.

**Location:** Validation §4, Clean Git-archive checks on Windows and Linux; Actual failed-test output; Test groups, protected decisions and replaced tests.

## R8.1(a,b,c) — original-file main-result audit

A separate script imports no app modules, calculates from original CMS/BLS/Census files before reading app outputs solely for comparison, and reproduces the whole opening list and case measures. Validation 3 gives paired case numbers, raw buying-home day records and findings; Appendix A prints all 717 ordered opening records beside app values. Full-precision comparisons, file hashes and original records are committed. The original input ledger now includes recovered UTC download/retention dates for all six originals, with filesystem evidence, complete hashes and the date basis in original-download-dates.json. The sampled-record wording now correctly identifies the zero categories.

**Location:** Validation §3, Main results and independent original-source verification, Original input ledger, and Appendix A.

## R9.1 — tests reject wrong calculations

Thirteen isolated mutations produce real failed assertions, including omitted LPN/CNA hours, wrong resident-days/HPRD, observed-versus-valid home counts, wrong lower quarter, supply/percentiles/score, reversed ranking, replaced filtered scores and wrong buyer counts/shares. Validation 4 names each failing test and links actual output. These are calculation failures, not setup errors.

**Location:** Validation §4, Actual failed-test output for each deliberately wrong calculation.

## R10.1(a,b,c) — final-live video

Root demo.mp4 is a new recording of the actual public final app, with its genuine browser address bar, visible state/county/facility/shortlist/export actions and readable discussed values. Buyer concentration is now app UI. The walkthrough states why Napa is assigned and explains the score’s components, weights, fixed reference and meaning. Validation 2/Alex and README link the same live application.

**Location:** Root demo.mp4 and evidence/final-integration/final-demo-check.json; Validation §2, Alex Rivera.

## R11.1(a–e) — hardening report

Validation 4 records what was tried, found and changed for heavy everyday use with timings, unusual selections, tiny groups, dataset-overview traps and cross-view/export/document consistency. It separates completed checks, development failures and source limitations. Ten successful recorded test cycles and clean-copy evidence are included. Selection callbacks now eliminate the second page render, identical maps use a bounded publication/filter/selection cache, and unused duplicate GeoJSON properties are removed. The before/after isolated workflow times and cache-invalidation regression are in §4. A fresh host restart cleared stale imported code during rollout; final anonymous acceptance verifies the running optimized UI.

**Location:** Validation §4, Five kinds of hardening, Isolated final-live timing repeat, and Known performance cost and what was tried.

## O1 — what the quarters show

User-facing wording calls the input the lower of two quarterly rates and says it cannot establish the intervening history. The README/design explain matched first-quarter vintages and do not call them the latest release. Per-home started/stopped classifications were not added: absence is not zero and no continuity reason can be inferred.

**Location:** Validation §1 (data vintages and interpretation) and §2 (quarter comparisons).

## O2 — more ranking entry points

Quarter-specific zero indicators expose the important distinction without relying on rounded current HPRD. Detail shows both component percentiles, lower rate and total hours, and actual map/scatter/table selection works. Extra license-specific rankings, positive-both-quarter toggle and county search are deferred as new features; the three-occupation scope and current-quarter gate remain explicit.

**Location:** Validation §1 (features and rejected alternatives) and §4 (Consistency).

## O3 — buying homes

Added both-quarter positive-hour buyer counts and largest-buyer share in the app and cases. Names/cities and detailed rows are visible. A separate one-row-per-home shortlist download was not added; the existing county CSV and source JSON retain their documented scope.

**Location:** Validation §2 (case buying-home tables) and §3 (Individual buying-home and concentration comparisons).

## O4 — shared areas in shortlist

Shortlist now displays the labor-area ID and name. Jordan uses the repeated estimate to choose one coordinated workforce study instead of adding the shared jobs twice.

**Location:** Validation §2, Jordan Ellis — one shared workforce study.

## O5 — source context

README and validation name included/excluded contract columns, direct-contract coverage, the reported/valid-day population rather than all certified homes, and all-employer OEWS wage/employment scope and exclusions. No unverified national shares are quoted.

**Location:** Validation §1 (CMS/BLS scope) and §3 (main-result definitions).

## O6 — readability and video polish

HPRD gates and displayed precision agree; detailed rates show six decimals and wages show currency. Both home-count columns move earlier in the ranked table, with scrolling for wide evidence. The video explains Napa’s assigned-territory role, shows actual actions and uses narration rather than silent still cards.

**Location:** Root demo.mp4; Validation §2 (final-live captures) and §4 (Consistency).

## O7 — case and portable-test extras

Alex names the dominant Veterans Home and makes procurement verification a next action. Maya explicitly identifies 056188’s absent earlier record without treating it as zero. A committed checked fixture snapshot enables every test in a clean ZIP; no git check-ignore dependency remains. Final cases use the comprehensive original-source check instead of relying on the old Jordan helper.

**Location:** Validation §2 (Alex/Maya), §3 (original-source comparisons), and §4 (Clean Git-archive checks on Windows and Linux).

The final app is a research screen. Source delays, unknown report absences, CMS exclusions, regional estimates, and missing present orders/candidates/costs remain inherent limits beside the affected decisions. The release should remain frozen until the grade arrives.
