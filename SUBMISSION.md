# Final team submission

Upload `DSO576_Team_Final_Submission.zip` to Brightspace. It is a Git archive of the final committed team project, with these required files at its root:

- `README.md`: introduction, final live link, data, app setup and full test command.
- `validation.pdf`: design, five final-live cases, original-source result verification and hardening.
- `response-letter.pdf`: each professor and peer feedback item answered by number.
- `demo.mp4`: a new walkthrough of the actual final public app, including its genuine address bar, real interactions and AI narration. Exact duration and file size are in `evidence/final-integration/final-demo-check.json`; the video is below the 100 MB commit limit.

## App and repositories

Public app: https://dso576-nurse-market-final.streamlit.app/

Team source of record: `yanfei7777/dso576-pbj-staffing-project`, branch `final/team-integration-20261203`.

Hosting source: `duffym2027/dso576-pbj-final-deployment`, branch `main`, entry point `app.py`, Python 3.12. The personal repository enables deployment with the owner's administrator permissions. Both repositories contain the same final application and data. The earlier team-hosted URL is historical and is not the submitted live link.

Keep this final app and release unchanged until the team receives its grade, by December 16, 2026 at the latest.

## Verification

- All five teammates' fixes and required feedback corrections are integrated.
- Ten recorded automated cycles passed. Cycles 1–2 had 157 tests; the final suite has 158, including the clean-archive cycle. A subsequent portability review repaired Windows-specific paths in the committed test snapshot. Fresh Git-archive installations and all 158 tests then passed separately on Windows and Ubuntu Linux. Exact commands and outputs are committed; macOS was not available for a separate run.
- The independent original CMS/BLS/Census check reproduces all 2,792 scores, the complete 717-county opening order, 3,223 county rows and 29,038 facility-quarter rows.
- The original input ledger gives all six files' recovered UTC download/retention dates and their filesystem evidence. Sophia and Maya explicitly judge the reversal of their comparisons in the other quarter.
- Thirteen deliberately wrong calculations were rejected by real failed assertions.
- Anonymous final-live browser checks passed all three county-selection routes, filters, the Vermont recommendation, Reset, precise thresholds, shortlist retention, both downloads and all five case walkthroughs.
- The live downloaded source JSON matches all six checked data/processing/configuration metadata fields. The optimized publication is `4bc1c22c8feb4084ee35c01ce894e40791bd44601de82945865441ef0fe50c50`. All six data/metadata artifact files are byte-identical to the independently audited release; UI callbacks and bounded map caching reduce repeated work. Real browser acceptance also checks the optimized map transport.
- The video has H.264 picture and AAC narration. Saved frames, duration, file size and audio level were checked. Both PDFs were checked for required coverage, missing glyphs and content outside page bounds.
- `scripts/package_final_downloads.py` verifies required archive files and the extracted publication's runtime integrity, then writes `DSO576_Final_Submission_Check.json` beside the ZIP in Downloads.

Detailed evidence is in `evidence/final-integration/`. Obsolete preview PDFs have been removed from the final submission; earlier development evidence remains explicitly historical. The README alone provides the commands to start the app and run all tests. See `SUBMISSION-AUDIT.md` for the requirement-by-requirement evidence index.
