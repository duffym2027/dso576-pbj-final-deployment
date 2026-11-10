# MVP review — team evidence completion, November 9, 2026

**Draft; not submission-ready.** The authorized team pass completed the available case analysis and numerical evidence, preserved all original submissions, and generated inspected PDFs. No individual Brightspace submission was changed. The four user-supplied Maya live captures have now been inspected and included; only the Mingo filter capture remains missing. This pass reviewed supplied images without browser automation. The video/public URL and remaining general acceptance checks still block the final ZIP.

## Rubric review

| Criterion | Evidence now present | Actual remaining issue |
|---|---|---|
| 1. Clear — video | `demo-script.md`: timed actions, 577 narrated words and conversational distinct adult feminine voice direction | Actual recording/upload and public demo URL missing |
| 2. Compelling — video | Concrete Alex decision, supporting evidence, limitation and CSV/JSON handoff | Record the live user story; no voice/video or measured user benefit claimed |
| 3. Functional — app | Existing live case evidence, Jordan paired download files/check, prior `129 passed in 11.09s` | Saved private-window acceptance, live empty/extreme cases, linked map/scatter/table selection, keyboard operation and performance remain incomplete |
| 4. Features — app | Screening, fixed scores, evidence details, missingness, shortlist/exclusion explanations and exports | Open CR-01/02/04/05/06/09/11; browser acceptance for CR-03/10. Maya team analysis supports existing CR-02; no request falsely marked implemented |
| 5. Design — validation 1 | Source-backed needs, feature rationale, alternatives and deliberate limits | Stronger user research and a separately preserved starting-build comparison remain unavailable |
| 6. Cases — validation 2 | Alex, corrected Sophia, Jordan, original Priya plus reconstruction addendum, and team-completed Maya analysis; distinct decisions | Mingo filter capture still missing. Maya’s four live captures are now included and agree with selected prepared values. Confirm full roster and Priya authorship |
| 7. Interpretation — validation 2 | Missing wage/concentration, threshold versus rank, shared-area double counting, one-home inference and total-versus-rate facility ranking | Maya's new interpretation/verdict are team additions, not Lorraine's personal conclusions. Maya’s county/provider capture gap is closed; Mingo filter evidence remains missing |
| 8. Numbers — validation 3 | Saved raw audit, prepared SQL, hand scoring fixtures, Napa precision/export, Jordan paired exports; fresh Mingo/Los Angeles reconstructions | New scripts check prepared data, not raw CMS correctness or current commercial facts. No national score reconstruction/external county benchmark established |
| 9. Tests — validation 4 | Prior full-suite result and protected properties; new check scripts execute successfully | App/test/runtime files unchanged; full suite not repeated for case-only additions. Browser acceptance and professor baseline comparison remain separate |
| 10. Overall quality | Preserved originals, labelled team editions, reproducible checks/source notes, corrected links, three inspected PDFs | Missing live captures, video and acceptance must close before final archive |

This is an evidence/gap review, not an instructor score. Cases justify bounded screening or research decisions, not recruitment availability or commercial feasibility.

## Completed additions

**Sophia / Helen:** original `cases/sophia-chen-county-prioritization.md` remains unchanged. New `cases/sophia-chen-county-prioritization-final.md` corrects the geography reference to BLS Source 3, keeps Helen's decision/verdict, and labels team changes to unsupported source phrasing. BLS May 2025 area definitions substantiate Rochester/Olmsted and Lower East Mississippi/Lauderdale. Accessible CMS guidance/manual replace reliance on unreadable methodology text. Care Compare yielded no readable source text, so no turnover-specific claim is retained. New `cases/case-sophia-chen-county-prioritization.pdf`: **9 pages**, ten actual existing screenshot placements, seven links. No new screenshot was needed or claimed.

**Priya / uploader Deven Iyer:** original `cases/priya-mingo-final.pdf` remains unchanged. Its page 3 says `mingo_check.py` confirmed one facility-quarter row in each quarter and 90 valid days; the paragraph identifies provider 515069 alone. Both remote branches, reachable Mingo filename history and available project files were searched; no original script was found. Added `cases/mingo_check.py`, shared `cases/prepared_case_evidence.py`, `cases/priya-mingo-team-addendum.md`, derived `cases/evidence/priya-mingo-team-facilities.csv`, source/hash JSON and actual check-output text. Extracted the real embedded screenshot to `cases/screenshots/priya-mingo-submitted-evidence.png`; it is preserved submitted evidence, not a fresh capture. The original claimed execution is not attested. Deven's upload commit does not prove authorship; attribution stays unconfirmed.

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

## Live screenshot review and remaining capture

The earlier browser-control failure remains historical context; this integration used supplied screenshots and did not retry browser automation. The four images arrived in `cases/screenshots/maya-live-screenshots.zip`, were extracted unchanged, inspected individually, and added to the case and validation. `cases/evidence/maya-live-capture-review.json` records hashes, crop coordinates and manually transcribed values checked against prepared evidence. Capture timestamps are not independently established.

- Defaults image shows FULL data, both PBJ quarters / OEWS May 2025, HPRD minimum 0.00, five homes and no selected county. Its state list is partly visible, so it does not independently enumerate every state.
- Los Angeles image shows CA only, the same thresholds, county 06037, 363 reporting homes per quarter, H/R totals and 32,565/32,670 then 32,670/32,670 valid/observed days; excluded days are 105 then zero.
- Provider 056195 shows H/R 13,631.17/12,027 then 11,693.00/11,989; provider 555839 shows 4,885.75/4,840 then 5,234.50/4,897. Both have 90/90 days, zero exclusions and coverage 1 in both quarters. All four provider-quarter rows match the prepared subset.
- The provider figures pair original header/row regions into identity/hour and coverage panels. Each lower panel repeats the provider ID, with quarter order explicitly retained. Full screenshots and the supplied ZIP remain unchanged.

**Only remaining case capture:** `cases/screenshots/priya-mingo-filters-live.png`, showing all states, HPRD minimum 0.00, home minimum 1, the sparse-reporting warning and selected Mingo result. Existing Priya screenshot uses older full-quarter coverage labels; active code uses valid/observed days. Both are 90/90 here but the definitions are not interchangeable.

Maya’s supplied images close the four missing-capture items. They do not establish current calls/orders, every provider rank, private-window access, chart linking or general browser acceptance. The county image has blank chart regions; no passing chart test is inferred. Priya authorship remains unconfirmed.

## PDF inspection and preservation

Root `validation.pdf` is **44 pages**, with four required sections, 26 image placements and 94 hyperlinks. Sophia remains 9 pages; Maya is now 8 pages with four live figures. Both revised PDFs were rendered. Every Maya page and all 17 changed validation pages (1, 3–5, 32–44) were visually inspected; unchanged validation pages match the prior inspected rendering. Tables, captions, screenshots and page breaks were reviewed. No PDF text clipping, overlap or blank pages was found; actual screenshot evidence is readable. Some figure pages retain white space to preserve text size. Priya's original page 3 starts mid-sentence as submitted; its wording was not edited. Links in its original PDF remain available through the linked source, while reproduced page images are not searchable/clickable source text. Maya’s supplied screenshots now appear with readable captions and complete provider numeric columns; the remaining case-image gap is Priya’s filter view.

All local links in the updated validation and team editions resolve. `cases/evidence/team-case-pdf-qa.json` records page/image/link counts, bounds checks and PDF hashes; these automated checks supplement visual review. Original Sophia/Maya/Priya submissions and pre-existing unrelated local work are preserved. No app implementation, tests, runtime dependency/configuration or active publication changed. The prior suite result remains `129 passed in 11.09s`; it is not described as a new run.

## Remaining submission requirements

Obtain the Mingo filter capture above and confirm roster/Priya attribution. Maya’s four capture requirements are complete; no duplicate capture request remains. Recheck any new Mingo evidence and the resulting PDF. Complete saved private-window access acceptance, map/scatter/table identity and keyboard checks, host empty/extreme states and performance review. Jordan's saved CSV/JSON pair already substantiates both export types for his scenario; the Napa demo flow still needs recording. Respect the historical download rejection/no-retry note in `PIECE12.md`; no rejected download was retried or bypassed here.

Record/upload the approximately five-minute demo using the existing distinct warm, upbeat feminine voice direction; verify public-by-link playback and replace README's pending URL. No audio/video, final ZIP or Brightspace submission was created. Final ZIP remains pending the video and live acceptance/evidence requirements. Include active app/runtime, dependencies, tests, cases/screenshots and cited evidence; exclude `.venv`, caches, secrets, raw downloads, private datasets, unused historical runtime folders, Git history and unrelated files. Team audit/test summaries not yet supplied and the unavailable starting-build comparison remain evidence limitations rather than newly completed work.
