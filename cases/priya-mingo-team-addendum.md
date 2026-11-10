### Priya/Mingo — team reconstruction and evidence qualification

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

**Live gap remains:** a capture showing all-state selection, current HPRD minimum 0.00, one reporting home, the sparse-reporting warning and selected Mingo result is still needed (`priya-mingo-filters-live.png`). Browser control remains unavailable after documented recovery. No planned interaction is described as completed. The real county image was extracted without alteration from the submitted PDF as [priya-mingo-submitted-evidence.png](screenshots/priya-mingo-submitted-evidence.png); it is existing submitted evidence, not a new capture. Its older labels refer to a possible full-quarter denominator; the active implementation uses valid/observed days. Both happen to be 90/90 here, so the arithmetic agrees, while the definitions should not be conflated.

**Verdict scope:** the original limited facility-lead conclusion is numerically consistent with the checked release. Keep the five-home county gate, and treat a facility call as a proposed follow-up. The team does not certify the missing live-filter observation or infer current buyer demand.
