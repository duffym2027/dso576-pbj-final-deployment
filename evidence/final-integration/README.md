# Final integration evidence

The final app is deployed at https://dso576-nurse-market-final.streamlit.app/ and the final walkthrough is root `demo.mp4`. `review-readiness.json` records the current final state; the root `SUBMISSION.md` and `SUBMISSION-AUDIT.md` identify the handed-in deliverables and evidence.

- `cycles/`: ten successful complete automated-suite runs plus deployment integrity checks. Cycles 1–2 passed 157 tests; cycles 3–10 passed 158. Cycle 10 ran from a fresh Git archive after `uv sync --locked`, restoring only the committed checked fixture snapshot. Earlier interrupted/development runs are not counted as successes.
- `original-results-check.json`: the independent original CMS/BLS/Census audit, with file sizes/hashes, full-case figures, paired facility values and raw buying-home day examples. The check imports no application helpers and computes before reading app outputs solely for comparison.
- `independent-opening-ranking.csv` and `opening-comparison.csv`: the complete ordered 717-county opening result and paired full-precision comparisons/differences.
- `address-correction-effects.csv`: affected county hours, resident-days, rates and reporter counts before/after the eleven reviewed address corrections.
- `mutations/`: thirteen intentional wrong calculations rejected by actual failed assertions, not setup/import failures. Production files were never mutated.
- `browser-local-cases/`: actual local browser screenshots, downloaded CSV/JSON and recorded workflows/timings for all five cases. These are explicitly local captures, not final-live evidence. Navigation-to-DOM and click-dispatch times are not full app/rerun completion times.
- `publication-equivalence.json`: all six artifact files are byte-identical to the independently audited release. `verify_performance_release.py` confirms that only UI callback/caching/transport functions changed; processing modules, calculation helpers and dependency pins remain unchanged.
- `final-pdf-check.json`: final report coverage, rendered pages, missing-glyph and page-bound checks. Obsolete preview reports are excluded from the hand-in.
- `live-release-check.json`: verified final public opening count, 717; source/artifact metadata matches the committed publication.
- `browser-live/`: final public screenshots for the five cases, real controls, all three selection routes and verified CSV/JSON downloads.
- `browser-live-isolated/` and `browser-live-before-performance/`: the pre-optimization isolated timing baseline. Current optimized observations and final captures are in `browser-live/`; their competing verification load is explicitly disclosed in validation §4.
- `fixture-portability-fix.json` and `cross-platform-{windows,linux}.*`: repaired test-snapshot paths, unchanged prepared table bytes, and clean Git-archive setup/full-suite results on both operating systems.
- `original-download-dates.json`: UTC original-file acquisition/retention dates, recovered filesystem timestamps, date basis and rechecked hashes.
- `final-demo-check.json`: checked final recording, exact video hash, audio/duration and one-second continuity review.

## Commands

Normal offline app/tests use only the root README. The full-source audit is an additional command requiring the original publisher files listed in its receipt. The mutation check is `uv run python -X utf8 scripts/check_mutations.py`.

The optional real-browser checks use Windows Edge and Playwright:

```text
uv run --locked --with playwright python -X utf8 scripts/browser_final_workflows.py --url https://dso576-nurse-market-final.streamlit.app/ --output evidence/final-integration/browser-live --cases
```

To reproduce the completed final-live recording, prepare and record the real desktop browser with its genuine address bar (Windows SAPI narration and ffmpeg):

```text
uv run --locked --with playwright --with imageio-ffmpeg python -X utf8 scripts/record_final_demo.py --prepare
uv run --locked --with playwright --with imageio-ffmpeg python -X utf8 scripts/record_final_demo.py
```

The recorder requires the 717-county public app before it records. It does not create or sign into a hosting account. It verifies the Napa CSV and source metadata afterward and checks that the final video is under 100 MB.

Build final report Markdown after final-live captures exist:

```text
uv run python -X utf8 scripts/build_final_documents.py
```

For clearly labeled local review drafts, add `--local-preview`. Render with `uv run tools/render_mvp_documents.py --source validation.md --output validation.pdf --render-dir tmp/final/validation --footer "TEAM FINAL | Nurse Market Explorer"` and likewise for response-letter.md. `uv run scripts/check_report_pdfs.py` checks the final rendered reports. These documentation tools declare their own optional dependencies and do not change the app environment.
