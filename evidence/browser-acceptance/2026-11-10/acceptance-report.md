# Live browser acceptance attempt — 2026-11-10 UTC

**Outcome: BLOCKED, not passed.** Live target: [Nurse Market Explorer](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/). This pass made one browser inventory call. It returned `apps=[]`, `browsers=[]` and a native-pipe startup error. No private browser session or live app interaction was possible. Calls stopped; no failing control method was repeatedly retried. No new screenshots or app CSV/JSON downloads were produced. The JSON in this folder is an agent-written receipt, not an app export.

Machine-readable evidence: [results.json](results.json). Existing case screenshots and Jordan's paired exports remain prior evidence; they are not relabelled as newly exercised acceptance.

| Requested check | Actual observation | Result |
|---|---|---|
| Fresh private/incognito access | No browser surface; private session not opened | Blocked |
| Map/scatter/table select same county | No live selection or evidence/highlight check | Blocked |
| Keyboard fallback-table selection | No focus/key sequence exercised | Blocked |
| Empty/extreme filters and Reset | No live changes or reset performed | Blocked |
| Shortlist add/remove and both downloads | No actions or new completed files | Blocked |
| Startup and warm interaction timing | No usable browser frame or UI update measured | Not measured / blocked |

## Supplementary public-URL HTTP diagnostic

The initial restricted-network request failed DNS resolution (curl exit 6); that is not a global app outage finding. One environment-authorized HTTP check then reached the host but stopped at curl's 50-redirect limit (exit 47), with final status **303** and path **`/-/login`**. The query payload is redacted and the response body was not saved to the repository. The HTTP client transaction took **12.483996 seconds**; final-request timing output was **0.424887 seconds connect** and **12.476612 seconds start-transfer** across this redirecting operation. These are curl/network diagnostic values, not browser startup, app rendering or warm interaction latency. No second HTTP strategy was tried.

A Streamlit login-route redirect chain in this nonbrowser client does **not** prove that a real browser needs an account, nor that the app is private or broken. It also cannot pass anonymous access. No application defect is confirmed, and no app, account, permissions or visibility change was made. Verify actual access in a fresh private browser before recording the demo.

## Targets and limits

`one-shot-prompt.md`, Final checks, specifies **<2 seconds for warm interactions on full national data** and **<4 GB total preparation memory**. `PIECE12.md` reports historical local/server-side timings and explicitly excludes browser paint/network; those are not new measurements here. No separate numeric live startup target was found. Live startup and interaction timings remain unmeasured; cold full-preparation memory was not run and is a separate limit. Do not compare the 12.484-second HTTP redirect diagnostic to the warm-interaction target.

`PIECE12.md` also preserves an earlier download-event timeout and rejected `chrome://downloads` inspection. Neither was retried or bypassed. No new download-event timeout, security rejection or application-control failure occurred here because the UI was never reached.

## Concrete remaining acceptance run (planned, not executed)

1. Open the public URL in a fresh private/incognito browser with no existing Streamlit login. Save the visible first usable screen and source-period labels, or the exact login/error view. Record navigation-to-usable-UI elapsed time and whether any wake step occurred. Do not label a normal authenticated tab anonymous.
2. Set CA only, current HPRD minimum 0.00, five homes. Select Napa (`06055`) through each of map, scatterplot and ranked fallback table. Use visible county/FIPS tooltips to identify chart targets. After each action, record county evidence and selection highlight; verify the two refer to the same county. Exercise a different county between sources so an unchanged stale selection cannot falsely pass.
3. Select the county through the fallback grid using keyboard only. Record the actual successful focus/key sequence and resulting evidence. If the grid cannot be selected without a pointer, document the exact failure; do not infer accessibility from unit tests.
4. Clear States to produce no eligible counties; verify an explanatory empty state and no stale selected detail. Test a large finite HPRD/home threshold, then Reset filters. Verify defaults return, selection clears and existing shortlist membership is retained as specified. Record actual entered values and results. Invalid-value validation is distinct from valid extreme thresholds.
5. Add Napa, confirm one shortlist row and no duplicate after repeated add; exercise both removal paths and Clear shortlist, then re-add for export. Change a filter that excludes a shortlisted county and check retained membership with readable exclusion reasons. Save `Export shortlist CSV` and `Export source and quality JSON` through the ordinary permitted flow; wait for completed files. Inspect text FIPS/area IDs, row count, missing RN wage, eligibility/settings, periods and matching provenance/hash. Save actual files and a receipt. If a browser security action is rejected, stop that action and record it; do not work around it.
6. Measure warm state/filter, county-detail and shortlist interactions after the initial load, using action-to-visibly-updated-UI timing. Report every sample and any miss against <2 seconds, with start/end definitions and session conditions. Avoid claiming a cold-server measurement when the host's prior cache state is unknown.

The code/checklist defines expected behavior; the six steps above have **not** been performed in this pass. No screenshots, selected values or timings from the planned run are asserted as observed.

## Before recording the demo

Restore/enable an available browser-control surface or perform the manual acceptance run and supply the evidence. Resolve any actual observed defect before recording, preserving its finding first. Rehearse the current script on the live app, including both completed downloads. Then record/upload the approximately five-minute demo, verify playback by link without signing in and replace README's pending video URL. Roster completeness remains pending until the user explicitly confirms it. No final ZIP was created.
