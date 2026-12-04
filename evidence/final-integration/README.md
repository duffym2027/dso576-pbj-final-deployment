# Final integration evidence

The application and local checks are complete; the public deployment and final-live recording remain pending. `review-readiness.json` is the current machine-readable handoff. The root `SUBMISSION.md` lists the remaining steps through the existing hosting account.

- `cycles/`: ten successful complete automated-suite runs plus deployment integrity checks. Cycles 1–2 passed 157 tests; cycles 3–10 passed 158. Cycle 10 ran from a fresh Git archive after `uv sync --locked`, restoring only the committed checked fixture snapshot. Earlier interrupted/development runs are not counted as successes.
- `original-results-check.json`: the independent original CMS/BLS/Census audit, with file sizes/hashes, full-case figures, paired facility values and raw buying-home day examples. The check imports no application helpers and computes before reading app outputs solely for comparison.
- `independent-opening-ranking.csv` and `opening-comparison.csv`: the complete ordered 717-county opening result and paired full-precision comparisons/differences.
- `address-correction-effects.csv`: affected county hours, resident-days, rates and reporter counts before/after the eleven reviewed address corrections.
- `mutations/`: thirteen intentional wrong calculations rejected by actual failed assertions, not setup/import failures. Production files were never mutated.
- `browser-local-cases/`: actual local browser screenshots, downloaded CSV/JSON and recorded workflows/timings for all five cases. These are explicitly local captures, not final-live evidence. Navigation-to-DOM and click-dispatch times are not full app/rerun completion times.
- `publication-equivalence.json`: all six artifact files are byte-identical to the independently audited release. Comment-only app/requirements headers change no application AST, other application module, package version or pinned hash. This was an attempt to refresh the existing host through its repository connection.
- `preview-pdf-check.json`: report coverage, rendered pages, missing-glyph/bounds checks. The review PDFs are labeled drafts on every page.
- `live-release-check.json`: the latest anonymous public opening count; the required final code opens on 717, while the prior hosted release opens on 716.

## Commands

Normal offline app/tests use only the root README. The full-source audit is an additional command requiring the original publisher files listed in its receipt. The mutation check is `uv run python -X utf8 scripts/check_mutations.py`.

The optional real-browser checks use Windows Edge and Playwright:

```text
uv run --locked --with playwright python -X utf8 scripts/browser_final_workflows.py --url https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/ --output evidence/final-integration/browser-live --cases
```

Once that final-live check passes, prepare and record the real desktop browser with its genuine address bar (Windows SAPI narration and ffmpeg):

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
