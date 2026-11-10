# MVP review — team evidence completion, November 9, 2026

**Draft; not submission-ready.** The authorized team pass completed the available case analysis and numerical evidence, preserved all original submissions, and generated inspected PDFs. No individual Brightspace submission was changed. The four user-supplied Maya live captures have now been inspected and included; the supplied WV-only Mingo filter capture has now also been inspected and integrated. The original all-states observation remains unattested; Priya’s authorship is now confirmed by the project user; repository-roster completeness remains unverified. This pass reviewed supplied images without browser automation. The video/public URL and remaining general acceptance checks still block the final ZIP.

## Rubric review

| Criterion | Evidence now present | Actual remaining issue |
|---|---|---|
| 1. Clear — video | `demo-script.md`: timed actions, 577 narrated words and conversational distinct adult feminine voice direction | Actual recording/upload and public demo URL missing |
| 2. Compelling — video | Concrete Alex decision, supporting evidence, limitation and CSV/JSON handoff | Record the live user story; no voice/video or measured user benefit claimed |
| 3. Functional — app | Existing live case evidence, Jordan paired download files/check, prior `129 passed in 11.09s` | Latest attempt blocked: browser inventory exposed no surfaces. Fresh private access, linked selection, keyboard, filter/reset, shortlist/download execution and UI timing remain incomplete; supplementary HTTP redirect observation is inconclusive |
| 4. Features — app | Screening, fixed scores, evidence details, missingness, shortlist/exclusion explanations and exports | Open CR-01/02/04/05/06/09/11; browser acceptance for CR-03/10. Maya team analysis supports existing CR-02; no request falsely marked implemented |
| 5. Design — validation 1 | Source-backed needs, feature rationale, alternatives and deliberate limits | Stronger user research and a separately preserved starting-build comparison remain unavailable |
| 6. Cases — validation 2 | Alex, corrected Sophia, Jordan, original Priya plus reconstruction addendum, and team-completed Maya analysis; distinct decisions | Mingo’s WV-only capture and Maya’s four images are now included and agree with selected prepared values. Priya authorship closed by user confirmation; no explicit named repository roster exists for completeness verification; the original all-states observation is not attested |
| 7. Interpretation — validation 2 | Missing wage/concentration, threshold versus rank, shared-area double counting, one-home inference and total-versus-rate facility ranking | Maya's new interpretation/verdict are team additions, not Lorraine's personal conclusions. Maya’s county/provider gap and Mingo’s visible-filter gap are closed. The new Mingo selection is WV only; Priya’s authorship is confirmed; repository-roster completeness remains unverified |
| 8. Numbers — validation 3 | Saved raw audit, prepared SQL, hand scoring fixtures, Napa precision/export, Jordan paired exports; fresh Mingo/Los Angeles reconstructions | New scripts check prepared data, not raw CMS correctness or current commercial facts. No national score reconstruction/external county benchmark established |
| 9. Tests — validation 4 | Prior full-suite result and protected properties; new check scripts execute successfully | App/test/runtime files unchanged; full suite not repeated for case-only additions. Browser acceptance and professor baseline comparison remain separate |
| 10. Overall quality | Preserved originals, labelled team editions, reproducible checks/source notes, corrected links, inspected PDFs | Video, repository-roster verification and remaining acceptance must close before final archive |

This is an evidence/gap review, not an instructor score. Cases justify bounded screening or research decisions, not recruitment availability or commercial feasibility.

## Confirmed ownership and roster comparison

The user explicitly confirms: **Grant Woolf — Alex Rivera; Yanfei (Helen) Li — Sophia Chen; Michael Duffy — Jordan Ellis; Deven Iyer — Priya Nair; Lorraine Wangsawidjaja — Maya Patel**. Priya’s authorship gap is closed. Original submissions remain unchanged; the team’s additions/reconstructions are not newly attributed to the original case owners.

The repository has no explicit named membership roster on either fetched branch. `one-shot-prompt.md` lists five functional contributions, and `git shortlog -sne --all` is consistent with these five identities after Grant’s aliases are combined. No conflicting named roster was found. The discrepancy is an absent membership roster, not a conflicting person list. Accordingly, roster completeness remains unverified rather than being closed using a newly created ownership record. See `cases/evidence/case-ownership-confirmation.md` for source and inspection commands.

## Completed additions

**Sophia / Helen:** original `cases/sophia-chen-county-prioritization.md` remains unchanged. New `cases/sophia-chen-county-prioritization-final.md` corrects the geography reference to BLS Source 3, keeps Helen's decision/verdict, and labels team changes to unsupported source phrasing. BLS May 2025 area definitions substantiate Rochester/Olmsted and Lower East Mississippi/Lauderdale. Accessible CMS guidance/manual replace reliance on unreadable methodology text. Care Compare yielded no readable source text, so no turnover-specific claim is retained. New `cases/case-sophia-chen-county-prioritization.pdf`: **9 pages**, ten actual existing screenshot placements, seven links. No new screenshot was needed or claimed.

**Priya / Deven Iyer (authorship confirmed by the user):** original `cases/priya-mingo-final.pdf` remains unchanged. Its page 3 says `mingo_check.py` confirmed one facility-quarter row in each quarter and 90 valid days; the paragraph identifies provider 515069 alone. Both remote branches, reachable Mingo filename history and available project files were searched; no original script was found. Added `cases/mingo_check.py`, shared `cases/prepared_case_evidence.py`, `cases/priya-mingo-team-addendum.md`, derived `cases/evidence/priya-mingo-team-facilities.csv`, source/hash JSON and actual check-output text. Extracted the real embedded screenshot to `cases/screenshots/priya-mingo-submitted-evidence.png`; it is preserved submitted evidence, not a fresh capture. The supplied `cases/screenshots/priya-mingo-filters-live.png` now corroborates WV only, 0.00 HPRD minimum, one-home minimum, the warning and Mingo 54059 with one home and HPRD 2.450/2.696. Added a captioned pixel crop and `priya-mingo-live-capture-review.json`; visible totals/counters agree with prepared data. The new `cases/case-priya-mingo-team.pdf` has five pages: the three original pages plus the two-page updated addendum. The original all-states walkthrough and script execution are not attested. The user has now explicitly confirmed Deven Iyer as Priya’s original-case author. Team-written addenda, reconstructed scripts and derived evidence remain attributed to the team. No explicit named repository roster was found; contributor history is consistent with the five known owners, but roster completeness is not independently closed.

**Maya / Lorraine draft, team completion:** original `cases/maya-sales.md` remains unchanged. Added `cases/maya-sales-final.md` with five analytical sections, explicitly team-authored interpretation/verdict and a constructed volume-first identity/account-verification rule. Added `cases/check_maya_sales.py`, derived 726-row facility CSV, source/hash JSON, output and verified source notes. Updated `cases/case-maya-sales-team.pdf`: **8 pages**, 13 links and four supplied live screenshot placements. The ZIP uploaded in `ef9ed12` and its four extracted originals are preserved. Actual-pixel print crops include clear captions. The county controls/totals and both providers’ two-quarter hours/resident-days/coverage match the prepared checks. Movement/quality-flag headers are not fully visible, so those claims remain prepared-data findings. The PDF remains a team edition, not an individually attributed Brightspace submission.

**Validation:** Section 2 now includes every case plus identified team additions; Section 3 distinguishes the new prepared-data reconstructions from raw-data audits and live-export checks. README's draft status was updated. Added `tools/render_mvp_documents.py`, an optional documentation exporter with isolated script dependencies rather than app dependency changes. Complete methods/source/access notes are in `cases/evidence/team-case-additions.md`.

## Actual numerical results

Both reconstructed entry points exited 0. Their helper verifies the active pointer, manifest/bundle identity, artifact/code/config hashes and provider/county/quarter uniqueness without importing app aggregation/scoring functions. Then separate Python sums, division and sorting compare prepared facility rows with the prepared county row.

| Check | Actual result | Scope |
|---|---|---|
| Mingo CY2025Q1 / CY2026Q1 | Provider 515069 alone; one row/home per quarter; 90/90 valid/observed days each; H/R 16,265.25/6,640 = 2.449585843373 and 18,763.73/6,959 = 2.696325621497 | Supports the PDF's numerical provider/day claim and rounding within the checked release |
| Mingo gate/geography | Five-home count fails both quarters; one-home count passes that component; area 5400001 repeats across 12 county rows | Home counts/geographic repetition, not complete eligibility, independent workforces or available recruits |
| Los Angeles CY2025Q1 / CY2026Q1 | 363 homes each; H/R 293,278.06/2,957,140 = 0.099176251378 and 208,456.77/2,953,193 = 0.070586910507 | Hours, resident-days, rates and reporter counts reconcile |
| Los Angeles coverage | 32,565/32,670 valid/observed days (105 excluded), then 32,670/32,670 (zero excluded) | Retention counters, not market completeness |
| Facility ranking | 056195 leads hours (11,693.00; HPRD 0.975311); 555839 leads HPRD (1.068920; 5,234.50 hours; tenth by hours) | Confirms total-versus-rate distinction, not current sales interest |

Commands from repository root:

```text
uv run python cases/mingo_check.py
uv run python cases/check_maya_sales.py
```

Both are labelled team reconstructions. Derived CSVs are not live downloads; the scripts do not recover original raw CMS rows, validate reporting truth/completeness, establish current orders, verify account identities or prove that the original author's claimed script ran. The active publication remains `c216bf610f7e60916137db6a0ce49f63a3224bd6480e09e7c93a15fa940a525d`.

## Live screenshot review — case capture gaps closed

The earlier browser-control failure remains historical context; this integration used supplied screenshots and did not retry browser automation. The four images arrived in `cases/screenshots/maya-live-screenshots.zip`, were extracted unchanged, inspected individually, and added to the case and validation. `cases/evidence/maya-live-capture-review.json` records hashes, crop coordinates and manually transcribed values checked against prepared evidence. Capture timestamps are not independently established.

- Defaults image shows FULL data, both PBJ quarters / OEWS May 2025, HPRD minimum 0.00, five homes and no selected county. Its state list is partly visible, so it does not independently enumerate every state.
- Los Angeles image shows CA only, the same thresholds, county 06037, 363 reporting homes per quarter, H/R totals and 32,565/32,670 then 32,670/32,670 valid/observed days; excluded days are 105 then zero.
- Provider 056195 shows H/R 13,631.17/12,027 then 11,693.00/11,989; provider 555839 shows 4,885.75/4,840 then 5,234.50/4,897. Both have 90/90 days, zero exclusions and coverage 1 in both quarters. All four provider-quarter rows match the prepared subset.
- The provider figures pair original header/row regions into identity/hour and coverage panels. Each lower panel repeats the provider ID, with quarter order explicitly retained. Full screenshots and the supplied ZIP remain unchanged.

**Mingo capture now verified:** `cases/screenshots/priya-mingo-filters-live.png` was supplied in `aa86e38` and inspected directly. It shows **WV only**, HPRD minimum **0.00**, home minimum **1**, the below-five-home warning and **Mingo 54059**. Both quarters show one reporting home and HPRD **2.450 / 2.696**. Visible H/R and 90/90 valid/observed days, with zero exclusions, match the prepared county row. This closes the corresponding filter-screenshot gap for the WV-only team walkthrough. It does not verify the original PDF’s all-states description or establish authorship/roster. The screenshot’s original bytes are preserved; the print view arranges its sidebar and county panel without redrawing values. Its review record documents the manual transcription, comparisons and crop coordinates.

The original Priya image uses older full-quarter coverage labels; the new supplied image shows current valid/observed-day labels. Both are 90/90 here, but their definitions remain distinct. The original submission is preserved unchanged.

Maya’s supplied images close the four missing-capture items. They do not establish current calls/orders, every provider rank, private-window access, chart linking or general browser acceptance. The county image has blank chart regions; no passing chart test is inferred. Priya authorship is confirmed by the user; screenshot evidence itself is not the basis for that confirmation.

## PDF inspection and preservation

Root `validation.pdf` is **45 pages**, with four required sections, 27 image placements and 102 hyperlinks. The new Priya team PDF is **5 pages**, with 2 image placements and 19 links. Its first three pages render identically to the preserved original submission; the last two are the updated team addendum. The original PDF itself is unchanged. Sophia remains 9 pages and Maya remains 8 pages.

In this acceptance pass only root validation was regenerated. The sole changed page, page 45, was rendered and visually inspected; it states the blocked browser checks, separately scoped HTTP diagnostic and remaining requirements without clipping, overlap or an orphaned heading. Other pages match the prior inspected rendering. Priya’s five-page team PDF and all case evidence remain unchanged. Earlier verification established that its three original pages render identically to the submitted PDF. No original submission or screenshot was altered.

All local links in the updated validation and team editions resolve. `cases/evidence/team-case-pdf-qa.json` records page/image/link counts, bounds checks and PDF hashes; these automated checks supplement visual review. Original Sophia/Maya/Priya submissions and pre-existing unrelated local work are preserved. No app implementation, tests, runtime dependency/configuration or active publication changed. No app defect was confirmed or fixed in the blocked browser attempt. The prior suite result remains `129 passed in 11.09s`; it is not described as a new run.

## Latest live browser acceptance attempt — 2026-11-10 UTC

**Blocked; no new acceptance pass.** One inventory call returned `apps=[]`, `browsers=[]` and a native-pipe startup error. No incognito session, live chart/table interaction, keyboard selection, filter/reset, shortlist operation or app download was possible. No new screenshots or app CSV/JSON files were produced. Each of the six requested checks is explicitly blocked/unmeasured in `evidence/browser-acceptance/2026-11-10/results.json`; the concise report and concrete unexecuted next run are in `evidence/browser-acceptance/2026-11-10/acceptance-report.md`.

The supplementary HTTP diagnostic first failed DNS in the restricted environment; one authorized network recovery reached the host but stopped after 50 redirects with status 303 and path `/-/login` in 12.483996 seconds. Query payloads are not retained. This does not prove app privacy or a broken browser experience, and is not browser startup or warm interaction timing. No alternate HTTP strategy or repeated browser-control attempt was made. **Finding:** tool access is blocked and public browser access still needs direct verification; no confirmed application defect, code fix, permission or visibility change.

`one-shot-prompt.md` targets <2 seconds for warm full-data interactions and <4 GB preparation memory. No separate live startup threshold was found. New live startup/interaction measurements and comparison with the warm target remain unavailable. Historical server-side timings and Jordan's prior paired export evidence are unchanged; neither substitutes for this run. Respect the prior rejected-download/no-workaround record. Roster completeness remains pending until explicit user confirmation.

## Remaining submission requirements

The Priya authorship gap is closed. Roster completeness remains pending until the user explicitly confirms it; the prior repository comparison found no named membership roster, and commit identities alone do not establish completeness. The Mingo WV-only and four Maya capture requirements are now complete; no duplicate screenshot request remains. The original all-states observation and claimed script execution are not newly verified. Complete the blocked acceptance run once an actual browser is available: private-window access, map/scatter/table identity, keyboard-only selection, empty/extreme filters/reset, shortlist add/remove/retained exclusions, completed CSV/JSON downloads and startup/warm-UI timings. Jordan's saved CSV/JSON pair already substantiates both export types for his scenario; the Napa demo flow still needs recording. Respect the historical download rejection/no-retry note in `PIECE12.md`; no rejected download was retried or bypassed here.

Record/upload the approximately five-minute demo using the existing distinct warm, upbeat feminine voice direction; verify public-by-link playback and replace README's pending URL. No audio/video, final ZIP or Brightspace submission was created. Final ZIP remains pending the video and live acceptance/evidence requirements. Include active app/runtime, dependencies, tests, cases/screenshots and cited evidence; exclude `.venv`, caches, secrets, raw downloads, private datasets, unused historical runtime folders, Git history and unrelated files. Team audit/test summaries not yet supplied and the unavailable starting-build comparison remain evidence limitations rather than newly completed work.
