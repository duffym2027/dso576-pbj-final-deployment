# MVP documentation review — draft, November 9, 2026

**Not the final submission package.** Reviewed against Module 11 README, `mvp.md` and the “Finish the MVP” prompts in `sample-prompts.md`. The current host management panel identifies branch `mvp/integration-20261103` and entry point `app.py`. Documentation and completed Alex evidence are being committed to that branch; no app code/configuration/dependency/runtime changes are part of this pass. `origin/main` does not contain the implemented app. Preserve the existing local preservation branches and untracked historical runtime directory.

## Criterion-by-criterion review

| Rubric criterion | Evidence now present | Remaining gap / strongest next action |
|---|---|---|
| 1. Clear — video | `demo-script.md`: timed user/decision story, screen actions, 577 narrated words, readable numbers | **MISSING actual recording/upload.** Verify every feature and export handoff is visible and comprehensible |
| 2. Compelling — video | Script shows a concrete Napa advance/defer decision and a useful limitation | **MISSING recorded demonstration**, not just narration or a code tour; no actual user preference/benefit measurement claimed |
| 3. Functional — app | Live Napa use, screenshots and 129-test current suite; empty/reset/AppTest and integrity coverage | **UNVERIFIED complete live acceptance:** anonymous/private-window use, extreme/empty selections on host, linked chart/table behavior, keyboard operation, completed paired downloads |
| 4. Features — app | Three investigation workflows; missing-wage status; fixed scoring; readable retained-shortlist exclusions; exports | Open CR-01/02/04/05/06/09 and browser acceptance for CR-03/10; demonstrate user impact and deliberate scope, not merely feature count |
| 5. Design defense — validation 1 | Source-backed user information needs, feature rationale, alternatives and deliberately unsupported predictions in `validation.md` | Stronger user research/feedback and a separately preserved starting-build comparison remain unavailable; do not invent them |
| 6. Realistic cases — validation 2 | Completed Alex missing-wage case, actual selections/live screenshots, source-backed definitions and constructed rule | **MISSING Helen's completed Sophia case, Michael's case and Lorraine's case; full roster/coverage confirmation.** Collect and preserve each teammate's judgment |
| 7. Interpretation — validation 2 | Alex's goals/measure fit, who is represented, outside factors, concentration, wage/rounding checks and bounded verdict | Remaining teammates need equally specific interpretation and conclusions; no inference that Alex covers every user |
| 8. Validating numbers — validation 3 | Matched saved raw audit; prepared daily SQL aggregation for Autauga/Baldwin/Barbour in both quarters; hand scoring fixtures; Napa prepared-export/precision checks | Scopes and limitations explicit. No independent raw-data reconstruction of every measure or real national score, and no external published county benchmark established |
| 9. Tests — validation 4 | Exact current one-run result: `129 passed in 11.09s`; protections, real/synthetic checks and identified team additions | Professor starting-build comparison unavailable; completed live downloads and actual browser behavior remain outside pytest |
| 10. Overall quality — whole MVP | Working portable app, finished individual Alex PDF, editable documentation, checked draft validation PDF and production script | **Not final:** cases/video/browser gaps must be closed and final PDF rechecked before archive/submission |

This is an evidence/gap review, not a predicted instructor score. Feature presence and passing arithmetic do not establish universal usability or commercial validity.

## Exact requested teammate handoffs

1. **Yanfei (Helen) Li:** preserve `cases/sophia-chen-county-prioritization.md`; provide completed `cases/sophia-chen-county-prioritization-final.md` (or confirm her actual final filename), live screenshot files showing selections, sources, calculation code/data if used, and verdict. Existing working file currently only claims the person/decision.
2. **Michael Duffy:** provide `cases/michael-duffy-case-final.md` (suggested filename; no person/decision invented here), live screenshot files, at least two accessible sources, interpretation and verdict, and any calculation script/evidence. CR-05/CR-06 are findings, not a substitute for his individual case.
3. **Lorraine Wangsawidjaja:** provide `cases/lorraine-wangsawidjaja-case-final.md` (suggested filename), the same evidence components and a distinct person/decision. CR-09/CR-10 do not establish a completed case.
4. **Team coordinator:** confirm the full member roster and case coverage; supply any additional member's complete final case and screenshots. Also collect existing teammate `my-audit.md`/`my-tests.md` or equivalent final evidence if not already represented. Grant's Module 10 file exists in the sibling course folder and is not automatically included in the team archive.

Keep screenshot filenames short, without spaces and distinct across cases. Include each completed case in validation Section 2 without rewriting its judgments; adjust heading levels and paths only.

## Browser/video handoff

The script plans a Napa shortlist, `Export shortlist CSV`, and `Export source and quality JSON`. Those clicks and successful file completion are **not** claimed as performed by this documentation pass. `PIECE12.md` records a previous browser-security rejection and no-retry direction; this pass did not retry or bypass it. A human recorder must complete the permitted normal download flow and inspect both actual files. Verify one Napa row, text IDs/leading zeros, unavailable wage, current settings/eligibility and matching JSON provenance. Keep screenshot/video evidence or a dated acceptance note.

Record with a distinct warm, upbeat adult feminine AI voice using the 577-word narration; source style is conversational energy, not voice imitation. Rehearse the actual generated audio and allow clicks/loading. Upload as an accessible unlisted video; verify playback without sign-in and replace README's pending demo field with the real URL. No voice/audio/video has been generated or uploaded in this pass.

## Draft PDF and evidence packaging

`validation.pdf` is explicitly labelled DRAFT. Root sections are exactly `1. Design`, `2. Cases`, `3. Numbers`, `4. Tests`. Alex's memo is embedded with heading/path changes only; missing-case markers remain visible. Saved numerical reports are copied to `evidence/mvp/` without the private inventory/local paths. `publication-match.json` records a fresh byte-level link check; it does not claim a new expensive raw-data audit. `test-run.txt` is the exact result excerpt from the one current suite run.

Do not create the final ZIP until missing cases and actual video URL are included. Then recheck root README and validation, anonymous access, links, all live evidence, and document layout. The committed active runtime publication, source, dependencies, tests and supporting evidence belong in the archive. Exclude `.venv`, caches, `.env`/secrets, raw downloads, private prepared datasets, historical unused runtime directories, Git history and unrelated personal files. `git archive HEAD` omits uncommitted work; review the final tracked inventory first. No ZIP is created by this pass.

## Draft PDF inspection result

The draft `validation.pdf` has 16 pages, four required root sections in order, four real screenshot crops and 37 hyperlinks. Every rendered page was visually inspected after removing an unnecessary forced section break. Tables, screenshot selections, missing-wage evidence, facility/coverage rows, code and output are readable; no clipping or overlap was found. Missing cases, video and browser checks remain explicit. PDF bounds and asset/section checks also passed. These layout checks do not close any missing substantive content.
