# Nurse Market Explorer

**Release status, December 3:** The integrated code is pushed to the final and existing deployment branches. Ten automated test cycles passed, including all 158 tests from a clean ZIP; the original-source and local-browser checks passed. The public site still showed its prior 716-county release at the last check, while the final code has 717. Final-live captures and the required new video await a refresh through the existing hosting account. The PDFs below are clearly marked review drafts. See [remaining submission steps](SUBMISSION.md).

Help a nursing staffing agency choose counties for recruiting research and client calls. Compare observed contract staffing in two quarters with the surrounding labor market, inspect the homes behind a result, and export a research shortlist. Historical hours do not establish current orders, available recruits, or profitability.

- [Project live app — currently the prior release](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/)
- [Validation review draft and five decision cases](validation-preview.pdf)
- [Response-letter review draft](response-letter-preview.pdf)
- The required final-live walkthrough is pending the hosting refresh. The historic root `validation.pdf` is the old MVP report; use the clearly labeled preview for this review.

## Run from the submitted ZIP

Unzip the entire project and open a terminal in its root folder, beside `app.py`. Install Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/) if needed. Run each command separately:

```text
uv sync --locked
uv run python -X utf8 -m src.deployment --config config.yaml --verify
uv run streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

Open **http://127.0.0.1:8501**. Stop the server with Ctrl+C. If 8501 is occupied, choose another port. The committed `deployment/` release contains the complete prepared data; starting the app needs no Git checkout, sibling course repository, raw downloads, API keys, or account.

## Run all automated tests

After `uv sync --locked`, run this from the same root folder:

```text
uv run python -X utf8 -m pytest -q
```

The first run in a clean ZIP restores checksum-verified preparation fixtures from `tests/fixtures/prepared-release.zip`. These fixtures let preparation and deployment tests run offline, including tests that previously required private prepared data. They are test inputs; the app uses the separately checked `deployment/` release. Do not use `--no-dev` when installing for tests. A partial existing private preparation is preserved and reported rather than overwritten.

Calculation mutation checks are an additional command:

```text
uv run python -X utf8 scripts/check_mutations.py
```

It changes isolated temporary copies, verifies that thirteen deliberately wrong calculations fail their tests, and leaves production source intact. Recorded test-cycle outputs and hardening evidence are in `evidence/final-integration/` and explained in validation section 4.

## Use the app

1. Choose states, a minimum **CY2026Q1 contract hours per resident-day**, and a minimum reporting-home count in **both quarters**. Reset restores the opening screen. An empty result recommends a specific change without applying it for you.
2. Select a county on the map, scatterplot, or ranked table. Compare the two quarterly rates, hours, resident-days, reporting homes, buyer counts, concentration, labor-area estimates, and facility names/cities. Scroll tables horizontally for additional columns.
3. Add counties to the shortlist. Changing filters keeps the shortlist and explains any exclusion. Remove or clear entries and download the CSV plus source/quality JSON. Set FIPS and labor-area IDs to Text when importing into a spreadsheet. Shortlists belong to the browser session; there is no shared saved account.

The opening view has **717 eligible counties**, **3,223 county rows**, and a fixed score reference of **2,792 counties**. Eleven reviewed address corrections are applied before aggregation; Bolivar MS now meets the five-home gate, explaining the increase from the MVP's 716. Scores remain fixed when filters change.

The score is the geometric mean of two national percentile ranks: the lower of the two quarterly contract rates and the sum of RN, LPN/LVN, and nursing-assistant jobs per 1,000. Equal weights represent the account manager's need to investigate both historical buying and workforce context. This is a screening assumption, not an estimated probability or return. The app explains the formula. An observed zero is marked by quarter; unavailable values remain unavailable. Fewer than five reporting homes trigger a county-specific caution, even when the county is outside current filters.

## Data and interpretation

- **CMS PBJ:** full Daily Nurse Staffing files, CY2025Q1 and CY2026Q1, Windows-1252. Identifiers remain text. Hours are `Hrs_RN_ctr + Hrs_LPN_ctr + Hrs_CNA_ctr` on valid facility-days; the denominator is the sum of positive resident census on those same days. Zero hours remain valid. No daily extreme is silently trimmed. Management categories, nurse trainees, medication aides, and the separate non-nurse file are outside this three-occupation measure. Contract hours can include direct contracts with a home, not only staffing-agency work.
- **BLS OEWS:** May 2025 metropolitan/nonmetropolitan estimates for SOC 29-1141, 29-2061, and 31-1131, plus that vintage's county-area definitions. Employment and median hourly wages cover all surveyed employers, not just nursing homes. Jobs are not available applicants; wages exclude benefits and premium pay. Shared area estimates repeat across counties and must not be added as independent workforces. Missing wages do not disqualify a county; missing required workforce measures do.
- **Census:** TIGER/Line 2025 county and state geography. Connecticut planning-region county equivalents are retained. There are 3,222 county geometries for 3,223 county records; missing geometry is disclosed.
- **Reviewed corrections:** `data/address_county_corrections.csv` records eleven provider/address/county decisions supplied by Deven. Names and cities come from each quarter's original PBJ rows, with conflicting or incomplete identity explicitly marked.

These matched first quarters support a same-season year-apart comparison. They do not establish what happened in between, explain changes, or claim to be the latest released quarter. Homes absent from a CMS file have no known absence reason. Valid/observed days measure retained source coverage, not completeness of all calendar days or all certified homes. The app supports research decisions, not staffing compliance findings, quality comparisons, pay setting, or a branch investment.

## Reproduce the original-source check

The independent script imports no application modules. It calculates results from original publisher CSV/Excel/geography files before reading app outputs solely for comparison. The original data are large and are not in the ZIP. Obtain the exact files listed with publisher URLs and SHA-256 checksums in `evidence/final-integration/original-results-check.json`, `original-input-acquisition.json`, and the release source manifest. Place the four auxiliary files in `data/raw/`; provide paths to both PBJ CSVs:

```text
uv run python -X utf8 scripts/check_original_results.py --pbj "CY2025Q1=PATH/TO/PBJ_dailynursestaffing_CY2025Q1.csv" --pbj "CY2026Q1=PATH/TO/PBJ_dailynursestaffing_CY2026Q1.csv" --raw-dir data/raw
```

This is separate from the offline test command. It reproduces the complete opening order, all county calculations, case values, facility totals and identities, and samples raw buying-home records behind the top counties. See validation section 3 and its complete comparison appendix.

To rebuild the app data itself from these originals, use explicit local PBJ paths with the existing preparation command, then publish:

```text
uv run python -X utf8 -m src.prepare --config config.yaml --download --local "pbj_CY2025Q1=PATH/TO/PBJ_dailynursestaffing_CY2025Q1.csv" --local "pbj_CY2026Q1=PATH/TO/PBJ_dailynursestaffing_CY2026Q1.csv"
uv run python -X utf8 -m src.deployment --config config.yaml
```

Source vintages and content hashes are pinned. A changed source, code, config, or artifact is rejected instead of silently substituted. Runtime details are in [DEPLOYMENT.md](DEPLOYMENT.md). Historic MVP cases and evidence are retained for provenance; the final requirements, findings, and screenshots are in the root validation and response letter.

## Team integration and final release

The final branch is `final/team-integration-20261203`. The live host is configured to follow `mvp/integration-20261103`, which has the same pushed application code and release. The hosting refresh has not yet been confirmed: its last anonymous opening count was still 716. The integrated code combines Helen's quarter-specific zero indicators, Michael's facility identities, Deven's address corrections, Lorraine's small-home cautions, and Grant's empty-result guidance. [Team integration record](team-integration.md).

After the final live release is verified and the required video/PDFs are complete, keep it unchanged until the course grade arrives, by December 16, 2026 at the latest. The eventual submission ZIP must be made from that final committed revision:

```text
git archive --format=zip -o team-final-submission.zip HEAD
```
