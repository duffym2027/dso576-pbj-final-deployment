# Final product: completed work and remaining handoff

The code and local verification are complete. This repository is not yet ready to upload as the final course submission because the public site still serves its earlier release and the required final-live recording has not been made.

## Complete

- All five teammates' fixes are integrated on `final/team-integration-20261203` and pushed to `mvp/integration-20261103`, the branch configured for the existing live app.
- All ten recorded automated cycles passed. Cycles 1–2 had 157 tests; the final suite has 158, including the clean-archive cycle. The committed fixture snapshot makes the full test command work from a ZIP without Git or private data.
- The independent original CMS/BLS/Census check reproduces all 2,792 scores, the complete 717-county opening order, 3,223 county rows and 29,038 facility-quarter rows. Full-precision comparisons and raw buying-home examples are saved.
- Thirteen deliberately wrong calculations were rejected by real failed assertions.
- Local browser checks pass map/scatter/table selection, state and precise-rate filters, the Vermont recommendation, Reset, retained shortlist, both downloads and all five case walkthroughs.
- The validation and point-by-point response letter are written and rendered as clearly labeled review PDFs. The final-live recording script, narration and real address-bar capture are prepared.

## Existing-host deployment handoff

The public URL is https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/ . Its public metadata identifies owner `yanfei7777`, repository `dso576-pbj-staffing-project`, branch `mvp/integration-20261103`, entry point `app.py`. The branch push succeeded, but fresh anonymous checks still showed the earlier 716-county application.

The person who already manages this app can open its existing Streamlit workspace, open the app menu and choose **Reboot app**. Check the deployment logs if it does not load the pushed revision. This uses the existing app and hosting account.

Expected final release:

- Opening count **717**, fixed reference **2,792**.
- Eight decimal places in the HPRD minimum box.
- Facility names and cities in county evidence.
- Working county selection on the map and buyer-count/concentration summaries.
- Current publication `a36530832db20c6088bb39c2def585fb51ed76c33a28f49618b45434ffae19ff`. Its six artifacts are byte-identical to independently audited release `87e7d082a3f7cc0e94d1bba7d8b4ff0feee90a5dea17502eab1ec4a960e3cf5e`; comment-only rebuild headers change no application behavior or package pins.

The final-live browser check must also compare its downloaded source/artifact metadata with the committed release. An opening-count match alone is insufficient to claim every release file matches.

## Finish before handing in

1. Confirm anonymous live access to the final pushed code/data and run the final browser/case capture script against that public URL.
2. Record the new roughly five-minute video of that actual live app, with its real address bar and every needed action visible. Save it as root `demo.mp4`; the recording code checks its size is below 100 MB.
3. Rebuild the final validation and response letter using the fresh live evidence. Replace the historic root `validation.pdf` and add root `response-letter.pdf`. Remove the review-draft status only after these steps are actually complete.
4. Commit and push the final documents/video, verify the exact archive's code/data and required root files, and make the final ZIP with `git archive`. Keep the live release unchanged through grading.

`validation-preview.pdf` and `response-letter-preview.pdf` are for review, not hand-in. They explicitly mark local captures and the pending final-live video. The historic MVP video/report are not substitutes for the required new final-live evidence.
