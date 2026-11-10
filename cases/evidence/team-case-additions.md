# Team case additions and verification log

These are team MVP evidence additions, not individual Brightspace submissions or newly attributed teammate opinions. Original Sophia Markdown, Maya working draft and Priya PDF remain byte-for-byte unchanged from integration commit `c63b0e0`. Existing Alex/Jordan cases are preserved.

## Sophia

The new `cases/sophia-chen-county-prioritization-final.md` retains Helen's decision/verdict and corrects the geography citation from numbered Source 2 (Care Compare) to Source 3 (BLS May 2025 area definitions and Concepts). The area definitions explicitly list Olmsted under Rochester, MN and Lauderdale under Lower East Mississippi. Team corrections also replace unsupported general phrasing about actual hours and publication exclusions with paid-service definitions and the app's retained-day scope. The original methodology page returns only a JavaScript shell; the official Care Compare staffing page returns no readable text in this research tool. Therefore neither is newly claimed as verified text support, and a turnover-specific assertion was removed. Accessible CMS staffing guidance/manual and BLS pages are linked in the new edition. Ten existing actual live screenshots are preserved and their prior pixel crops used for print. No new Sophia screenshot is claimed.

## Priya

Original PDF page 3 claims the absent `mingo_check.py` confirmed one row per quarter with 90 valid days, for provider 515069 alone. Both fetched branch inventories and reachable filename history were searched; only the original Priya PDF was found. `cases/mingo_check.py` and its shared helper are explicitly team reconstructions. Their actual scope is sums/ratios, key uniqueness, counters, shared area and home-count gates within the checked prepared release. They do not recover the author's script or prove its execution. The original screenshot was extracted from the PDF, not generated or recaptured. The supplied WV-only filter/count/rate capture is now inspected and included, with its selection difference from the original all-states description disclosed. Deven Iyer is the commit uploader; the user has now explicitly confirmed him as the original case author. The reconstruction and addendum remain team-authored.

## Maya

The new `cases/maya-sales-final.md` completes interpretation and verdict as team analysis, preserving Lorraine's uploaded draft unchanged. The team adopts an explicit constructed volume-first identity/account-verification rule, distinguishing it from intensity and current sales demand. `cases/check_maya_sales.py` independently recomputes prepared totals and provider rankings; it does not import app aggregation/scoring functions. Derived CSV/JSON/output are labelled team reconstruction, not downloaded live exports. The original numerical claims reconcile, including different volume and rate leaders. Unsupported prior-capture claims are not promoted to new observations. No original Maya screenshots or calculation files were found on the fetched branches.

## Source access verified in this pass

- NYC Small Business Services, [Recruitment Account Manager – Healthcare Workforce1](https://www.nyc.gov/assets/sbs/downloads/pdf/about/careers/Recruitment%20Account%20Manager.pdf), October 22, 2020, pp. 1–2: account research, staffing needs, facility outreach, employer engagement records and tracking platforms. This is an analogous role at EDSI, not proof of Maya's employer process.
- CMS, [Staffing Data Submission PBJ](https://www.cms.gov/medicare/quality/nursing-home-improvement/staffing-data-submission), public-use-file paragraph: paid nursing hours by day/facility and daily census.
- CMS, [PBJ Policy Manual v2.8](https://www.cms.gov/files/document/pbj-policy-manual-v2-8-august-2026.pdf), sections 1.1–1.2, 2.2(c)–(d): covered direct-care reporting, agency/contract staff, auditable records and service-hour/meal-time rules. The current manual verifies definitions rather than earlier-period accuracy.
- BLS, [OEWS Concepts](https://www.bls.gov/opub/hom/oews/concepts.htm), area definitions/key concepts: occupational jobs and broader metro/nonmetro geographies.
- BLS, [May 2025 Technical Notes](https://www.bls.gov/oes/2025/may/oes_tec.htm), scope/area definitions: employer survey for wage/salary employment and wages.
- BLS, [May 2025 Area Definitions](https://www.bls.gov/oes/2025/may/msa_def.htm): Rochester/Olmsted, Lower East Mississippi/Lauderdale and Southern West Virginia/Mingo.
- Original [CMS methodology URL](https://data.cms.gov/resources/payroll-based-journal-methodology) is reachable but yields a JavaScript-only shell in the research tool; [Care Compare staffing](https://www.medicare.gov/care-compare/resources/nursing-home/staffing/) yields no readable lines. These access limits are disclosed rather than represented as verified source text.

## Calculation scope and provenance

The entry points verify `deployment/current.json`, canonical bundle ID/manifest checksum, all shipped artifact hashes, code/dependency hashes and configuration. The active publication is `c216bf610f7e60916137db6a0ce49f63a3224bd6480e09e7c93a15fa940a525d`. CSV subsets are derived from `facility_quarter.parquet`; county targets come from `screening.parquet`. Calculations use separate Python `math.fsum`, division, distinct keys and sorting. They share all upstream ingestion and normalization with the app. They are prepared-data consistency checks, not new raw-data audits or live browser tests.

Run from the team repository:

```text
uv run python cases/mingo_check.py
uv run python cases/check_maya_sales.py
```

`--save` explicitly regenerates labelled derived CSV/JSON snapshots. The scripts default to read-only checks. Output logs preserve actual execution in this pass. Mingo's original provider/day facts pass. Los Angeles totals/counters and the volume/intensity ranking comparison pass. No facility identities, interviews, calls, orders, availability or commercial feasibility are verified.

## Earlier browser blocker and subsequent supplied-image completion

The supported browser API/recovery documentation was read. Calls failed before observations with a missing `timeoutMs` error. After a runtime reset, inventory had no available browser; the user-requested one fresh documented Chrome connection returned `Browser is not available: chrome`. Browser calls stopped. This is a control-tool failure, not evidence that the public app is down. No alternate/local browser screenshot, re-created image or planned interaction is substituted.

The original missing list has now been updated: Maya’s four supplied captures were uploaded in `ef9ed12`, extracted unchanged from `maya-live-screenshots.zip`, inspected and integrated with clear captions. The county totals and both providers’ live values agree with the prepared checks. Originals, ZIP and pixel-preserving print derivatives remain in `cases/screenshots/`. The default state list is partly visible; obscured movement/quality headers are not newly certified. `maya-live-capture-review.json` records hashes, observations, comparisons and crop coordinates. No browser automation or locally rendered app screenshot was used.

The supplied `cases/screenshots/priya-mingo-filters-live.png` now closes the remaining case capture gap: it shows **WV only**, current HPRD minimum 0.00, home minimum 1, the warning and selected Mingo result. This verifies a WV-only team walkthrough, not the original all-states observation. The untouched original and a clearly captioned actual-pixel print crop are included in the case/validation. `priya-mingo-live-capture-review.json` records its hash, visible H/R, home/coverage counters, displayed HPRD and prepared-data agreement. The new five-page team PDF preserves the three submitted pages and appends the two updated evidence pages. Priya’s authorship is now confirmed by the user; independent repository-roster completeness remains unverified because no explicit named membership roster was found. Remaining general browser acceptance, repository-roster completeness and demo video/public URL are separate requirements. No Brightspace action, final archive, app-code change or visibility/account change is part of this work.

## Case ownership confirmation update

The project user explicitly confirmed Deven Iyer’s ownership of the original Priya case and supplied all five known case-owner mappings. See [case-ownership-confirmation.md](case-ownership-confirmation.md). This closes authorship without attributing reconstructed checks or team-written additions to Deven. No conflicting named roster was found, but an explicit complete membership roster is absent; that independent comparison remains unverified.
