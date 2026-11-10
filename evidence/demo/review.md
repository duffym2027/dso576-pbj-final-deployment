# Superseded screenshot-demo package and Napa handoff review

**Historical review:** the selected submission demo is now the [replacement live recording](https://youtu.be/LdgPhP9mxi8). See [replacement review](replacement-review.md). The findings below describe the earlier screenshot-card draft and remain preserved; its format objection is not the current demo status.

User-supplied demo URL: [Nurse Market Explorer walkthrough](https://youtu.be/TXUTyCJbToo). The local package is preserved byte-for-byte under `nurse-market-demo/`; [package-review.json](package-review.json) records original hashes, archive identity and inspection scope. The package's production notes predate the supplied YouTube URL: their statement that no upload had been made is historical, not the current delivery status. No assertion is made that the uploaded bytes equal the local MP4.

## What the demo contains

The local MP4 container is 300.000 seconds. Seven source captures and eight chapter cards were visually inspected; the production script was read, not rerun. The edited walkthrough narrates Napa's bounded research decision, visible filters, quarterly evidence, missing RN wage, concentration, shortlist and export contents. It uses AI narration, genuine screenshot crops and explicitly labeled editorial analysis. Card 5 labels the concentration calculation as an export recomputation rather than an app feature; card 7 labels its export summary as editorial rather than UI. The blank map is omitted from the crops, as the preserved production notes disclose. This is not evidence that the map works.

The source package preserves the MP4, original narration, captures, cards, production script, original CSV/JSON, production notes and upstream verification receipt. The build script contains its original environment-specific audio/font paths; it is provenance rather than a portable app dependency. No voice identity, complete audio-quality review or continuous interaction recording is independently attested by this documentation pass.

## Live downloads and actual calculations

The production record reports that both files were obtained through the live export controls, with browser-returned completion paths and bytes copied unchanged. That record plus the actual files supports completed downloads for this Napa scenario. Local Codex inspected the saved bytes and ran [check_napa_demo_exports.py](check_napa_demo_exports.py); it did not repeat browser downloads. [Exact output](check-output.txt) is preserved. Run from the team repository:

```text
uv run python evidence/demo/check_napa_demo_exports.py
```

Exit 0: original hashes match; one Napa `06055` row, area `34900`, 66 CSV fields with the same ordered JSON schema; CA-only/HPRD 0/homes 5; eligible true; RN median wage empty with `source_marker:*`. All 58 prepared county fields agree with the active publication, and JSON run/source/quality objects equal its saved counterparts. The check verifies active pointer/manifest and artifact hashes before comparing prepared evidence. It imports no production aggregation, scoring or export functions.

| Period | Contract hours / resident-days | Recomputed HPRD | Homes; valid/observed days |
|---|---|---|---|
| CY2025Q1 | 17,175.46 / 43,544 | 0.394439187948 | 6; 540/540 |
| CY2026Q1 | 22,744.63 / 44,362 | 0.512705243226 | 6; 540/540 |

Both quarters have zero excluded days. Independent arithmetic also checks persistent demand, change, geometric-mean score 37.769221968606 and occupational sums: density 20.648 + 3.549 + 5.966 = 30.163 (display 30.16), and employment 2,350. These are **prepared-export consistency and arithmetic checks**, not an independent reconstruction of raw PBJ/BLS or proof of reporting truth/current commercial demand.

CSV export time is `2026-11-10T04:36:07.963830+00:00`; JSON time is `2026-11-10T04:37:09.303532+00:00`, 61.339702 seconds later. Settings and publication agree. Separate export clicks explain distinct generation times; the metadata does not embed a CSV checksum or establish one atomic transaction. The upstream receipt provides separate hashes, both independently matched here. Active bundle: `c216bf610f7e60916137db6a0ce49f63a3224bd6480e09e7c93a15fa940a525d`.

## Playback and rubric limits

A single browser inventory attempt exposed no apps or browsers and reported a native-pipe startup failure. No repeated browser automation was attempted. A supplemental web open failed to fetch the YouTube page; it did not verify playback. **Signed-out/private-window video playback remains pending**, as does confirming the uploaded video's identity/content. User provision of a URL does not establish its visibility setting or availability.

Module 11 `mvp.md`, Section 1, asks for about five minutes, a user/decision story using the live app, public playback without sign-in, and screen recording while talking. The local duration and labeled decision story support the first two goals. **Material mismatch:** this edited still-image walkthrough does not follow the screen-recording instruction and does not show clicks/loading/transitions continuously. Criteria 1–2 judge whether a new user understands how to use the app and finds the decision story compelling; the cards explain evidence and limits but leave the operational action sequence less demonstrable. No instructor acceptance of this substitute is claimed. A recording showing actual live interactions would address the format gap; public playback must still be checked separately.

This package closes the missing-demo-URL and Napa saved-download-content gaps only. Fresh incognito app access, map/full linkage, keyboard selection, startup/warm timing and roster completeness stay unresolved. The earlier Shasta-session download limitation remains historical. The team ZIP is a submission candidate, not a claim of full rubric compliance.
