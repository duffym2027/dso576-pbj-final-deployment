# Submission evidence index

This index compares the final package with `05-final.pdf`, sections 1–4 and its twelve rubric criteria. It identifies evidence, not a predicted grade. The authoritative deliverables are root `README.md`, `validation.pdf`, `response-letter.pdf` and `demo.mp4`; the public application is https://dso576-nurse-market-final.streamlit.app/ .

## Required hand-in elements

| Requirement | Evidence |
|---|---|
| One ZIP of committed team work | `scripts/package_final_downloads.py` creates a Git archive and verifies its extracted runtime; receipt is supplied beside the ZIP. |
| Root README sufficient to launch and test | README has Python 3.12/uv setup, `uv sync --locked`, deployment verification, app start and complete pytest command. Those exact setup/test commands passed in an extraction of the finished ZIP: 158 tests passed. |
| Final validation with introduction and four parts | `validation.pdf`: 1 Design, 2 Five realistic decision cases, 3 Main results and independent original-source verification, 4 Tests and hardening; full opening ranking in Appendix A. |
| Numbered response letter | `response-letter.pdf` answers all required R1.1–R11.1 points and optional O1–O7 using the feedback's numbering and identifies evidence. |
| New final-live video file | Root `demo.mp4`, H.264/AAC. Exact duration and size are verified in `evidence/final-integration/final-demo-check.json`. Continuous actual live-browser capture with real address bar and synthesized narration; no slides replace the app. The replacement recording was sampled every second for tab/window continuity review. |
| Public app, no sign-in, matching code/data | Anonymous browser acceptance and downloaded six-field release metadata comparison in `evidence/final-integration/browser-live/`. Both repositories contain the same application and publication. |
| Final documents clearly identified | Obsolete root `*-preview.md` and `*-preview.pdf` files removed. Superseded MVP cases, status documents and old recordings are retained in Git but omitted from the submission archive. Final PDF checker rejects the old review-draft banner. |
| Freeze through grading | README and SUBMISSION state to keep the release unchanged until the grade arrives, December 16 at the latest. This is an ongoing obligation, not something a ZIP check can guarantee. |

## All twelve rubric criteria

| Criterion | Where to evaluate it |
|---|---|
| 1. Clear video | Video shows state filtering, actual county-map selection, quarter evidence, score explanation, workforce limits, facility table, shortlist and both downloads. `evidence/final-integration/final-demo-check.json` records timings and release identity. |
| 2. Compelling video | Alex's assigned Napa research choice: advance to a bounded compensation/buyer-access study rather than set the territory aside; positive buying evidence, reporting base and named dominant buyer support the next action. The video explicitly limits the decision. Persuasiveness remains the grader's judgment. |
| 3. Useful and easy to use | Opening 717-county result; plain labels/units, quarterly status, county detail, three selection routes and portable shortlist. Final-live timings are reported in validation 4; responsiveness is an observable usability criterion, not established merely by passing tests. |
| 4. Well-argued design | Validation 1 explains each default, thresholds, weight/formula, visual views, fixed reference, data vintages, rejected alternatives, and named PBJ320/NursingHome411 comparisons including where they serve users better. |
| 5. Realistic cases | Validation 2 contains Alex, Sophia, Jordan, Priya and Maya, distinct selections/decisions, actual final-public controls/detail captures, sourced facts or explicit scenario assumptions, and concrete next actions. |
| 6. Sound interpretation | Every case gives quarterly hours, resident-days, reporting/buying homes, concentration and coverage; decisions consider small groups, two observed quarters, repeated regional estimates, missing wages or absent records as applicable. No current orders, available candidates or profitability are inferred. |
| 7. Verified results | Validation 3 defines main results and displays independent original-file calculations beside app values, including cases, buyers and the complete ordered opening list. Runnable command, saved output, original-file ledger and raw top-buyer records are included. The script imports no app calculation modules. |
| 8. Tests and hardening report | Validation 4 supplies test groups and protected decisions, fixed-bug regression names, retained/supplemented test explanation, clean-archive pass output, 13 actual mutation-failure excerpts and all five hardening categories. Full outputs and JUnit evidence are committed. |
| 9. Robust app | Unit/integration/AppTest coverage plus anonymous actual pointer checks: map/scatter/table, empty-state guidance, tiny groups, precise rates, Reset, retained shortlist, CSV and source JSON. Original-source and release-integrity checks protect numbers and packaging. These are observed checks, not a guarantee against every possible future fault. |
| 10. Meeting requirements | `response-letter.pdf` maps every required numbered point to the implementation, tests, final-live evidence, video or validation section. Inherent source limits are stated beside affected results; optional deferred features have reasons. |
| 11. Response letter | Every R/O heading identifies what changed and where it can be checked. Lettered subchecks are grouped under the same numbered point. Claims can be checked against shipped source, evidence and final public app. |
| 12. Overall quality | Validation 1 names the staffing-agency account manager who benefits from the combined county contract/workforce/facility screen compared with manual downloads and joins; cases demonstrate bounded research choices. Adoption value remains a judgment, not an objectively verified score. |

## Evidence boundaries

The independent audit uses original publisher files and explicitly permitted reviewed address labels. All six release artifacts are byte-identical to the audited publication, as verified in `publication-equivalence.json`. Original files are too large to include and must be obtained separately for rerunning that additional audit; ordinary app startup and the full tests need no raw download. The original-file ledger now includes UTC dates recovered from retained filesystem creation times, including the explicit acquisition/copy-date basis for the older CMS originals. Exact creation/modification times, full hashes and the basis are preserved in `original-download-dates.json`. Clean Git-archive runs on Windows and Ubuntu Linux verify the repaired fixture; a separate macOS run is not claimed.

The earlier browser timings reflect concurrent automated workloads; a separate isolated repeat removes that competing load. Both include redraw/network waits and do not establish that every interaction will be quick on the grader's machine. The tests, evidence and this index cannot promise a numerical grade, future host uptime, or the professor's assessment of presentation and usefulness.

## Follow-up review corrections

The portable fixture repair preserves every prepared table byte and changes only test-snapshot manifest paths, dependent hashes/run pointers and the snapshot checksum. New clean-archive results show 158 passed on Windows and 158 passed on Ubuntu Linux. The final validation includes both actual outputs, recovered dates for all six unchanged originals, the Sophia/Maya quarter reversals and their limited decisions, corrected zero/nonzero sample descriptions, and precise response-letter section locations. `review-readiness.json` and this evidence folder's README identify the final public deployment, not the retired 716-county site.

The subsequent performance change updates county selection before rendering, caches sixteen publication/filter/selection-specific maps, and removes redundant GeoJSON labels while retaining complete tooltips. Clean Windows/Linux tests include cache-hit/invalidation assertions. Original data and all six publication artifacts remain identical; the new UI code has an explicitly rebuilt publication and fresh final-live verification/recording. A hosting reboot cleared stale imports during deployment. The before column in validation §4 is the isolated baseline in `browser-live-before-performance/`; the optimized after observations are in `browser-live/` under concurrent verification/recording load. This is not a controlled isolated after-benchmark. Actual waits remain visible; no universal speed guarantee is claimed. The optional panel-label changes were not made.
