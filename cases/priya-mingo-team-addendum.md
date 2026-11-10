# Priya/Mingo — team evidence addendum

**Team MVP addition; authorship unconfirmed.** The [original submitted PDF](priya-mingo-final.pdf) remains unchanged. Commit `d0954ef` identifies Deven Iyer as uploader, but neither the PDF nor repository evidence confirms its author. These additions do not alter an individual Brightspace submission or attribute a new conclusion to the uploader.

**Exactly what the original check claims:** page 3 says running `uv run python mingo_check.py` confirmed one facility-quarter row for CY2025Q1 and one for CY2026Q1, each with 90 valid days. The paragraph identifies provider 515069 alone. Its surrounding text also reports the two H/R ratios and a shared Southern West Virginia area. No such script is present on either fetched remote branch, in the reachable history matching Mingo filenames, or in the available project files.

**Reconstruction, not recovery:** the team wrote [cases/mingo_check.py](mingo_check.py), using [prepared_case_evidence.py](prepared_case_evidence.py). From the repository root:

```text
uv run python cases/mingo_check.py
```

The script reads the committed active publication, checks manifest/artifact/code/config hashes and unique provider/county/quarter keys, then independently sums prepared rows and compares them with the prepared county row. It imports no production aggregation or scoring functions. Actual result:

| Period | Provider | Rows / homes | Hours / resident-days | Recomputed HPRD | Valid / observed |
|---|---|---:|---|---:|---|
| CY2025Q1 | 515069 | 1 / 1 | 16,265.25 / 6,640 | 2.449585843373 | 90 / 90 |
| CY2026Q1 | 515069 | 1 / 1 | 18,763.73 / 6,959 | 2.696325621497 | 90 / 90 |

The claimed provider/row/day facts and displayed rounding are supported by the prepared release. The five-home count component fails in both quarters; a one-home setting passes that component only. Area `5400001`, year 2025, repeats across 12 county rows. Supporting [CSV](evidence/priya-mingo-team-facilities.csv), [source/hash record](evidence/priya-mingo-team-source-record.json) and [executed output](evidence/priya-mingo-team-check-output.txt) are team-derived files, not live downloads. This check cannot attest that the original claimed script ran, verify raw CMS submissions, prove complete reporting, or establish current facility interest.

**Source checks:** [CMS PBJ Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1 and 2.2, supports payroll/auditable records, agency/contract coverage and paid-service hours. [BLS Technical Notes, May 2025](https://www.bls.gov/oes/2025/may/oes_tec.htm), “Scope of the survey,” supports employer-based employment/wage estimates. [May 2025 BLS area definitions](https://www.bls.gov/oes/2025/may/msa_def.htm), Southern West Virginia, lists Mingo within the broader area. The original CMS methodology link returns a JavaScript-only shell in the research tool; the readable CMS manual substantiates the definition instead. None of these sources counts available local recruits.

**Supplied live filter evidence, now reviewed:** the image below shows **WV only**, minimum current-quarter HPRD **0.00**, minimum reporting homes **1**, the below-five-home warning, and **Mingo, WV · 54059**. Both quarters show one reporting home, HPRD **2.450 / 2.696**, and 90/90 valid/observed days with zero excluded days. Visible hours and resident-days also match the reconstructed table above. This is supplied live evidence, not a browser interaction performed by this agent; the capture timestamp is not independently established.

![WV filters, sparse-reporting warning and Mingo quarterly evidence](screenshots/priya-mingo-filters-live-print.png)

*Figure P1. WV only; HPRD minimum 0.00; one-home minimum and sparse-reporting warning. Mingo 54059 shows one reporting home in CY2025Q1 and CY2026Q1, HPRD 2.450 and 2.696, H/R 16,265.25 / 6,640 and 18,763.73 / 6,959, and 90/90 valid/observed days in each quarter. Sidebar and county-panel pixels are arranged from the same [unaltered original](screenshots/priya-mingo-filters-live.png); the blank chart area is omitted. No chart-linking or general acceptance check is inferred.*

**Selection qualification:** the original submitted PDF describes all states. This new capture verifies a **WV-only team walkthrough**, not that earlier all-states observation. It closes the missing visible-filter evidence for this case while retaining that distinction. The original PDF and [its extracted county image](screenshots/priya-mingo-submitted-evidence.png) remain unchanged. That older image uses possible full-quarter coverage labels; this new image shows the current valid/observed-day wording. Both are 90/90 for Mingo, but their definitions should not be conflated. [The capture review](evidence/priya-mingo-live-capture-review.json) records visible values, comparison results, original-image hash and crop coordinates.

**Verdict scope:** the checked release and supplied WV-only view support retaining the five-home county gate and treating a facility call as proposed follow-up. They establish neither present demand nor the original all-states walkthrough/script execution. Authorship and roster confirmation remain unresolved.
