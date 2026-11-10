# Live browser acceptance — partial results

App: https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/
Observed November 9, 2026 (Los Angeles date). Remote Chrome; no application code changed. Exact running commit not exposed.

## Passed observations
- Ordinary browser app load: FULL data, reference 2,792 and default eligible 716 rendered without a sign-in prompt. This does not establish a fresh incognito session.
- CA-only filter: eligible 33.
- Ranked-table mouse selection: Shasta 06089 opened Shasta evidence (score 71.6; current HPRD .354).
- Scatterplot mouse selection: Napa point opened Napa 06055 evidence, HPRD .394/.513, six homes each quarter.
- Shortlist add: Shasta appeared as the sole saved county, FIPS 06089.
- Extreme filter: CA, HPRD minimum100, homes5 yielded eligible0 and explicit no-eligible-counties message. Shortlist retained Shasta and explained current HPRD .3536 below100.
- Reset: all states, HPRD0, homes5, eligible716 restored.
- Empty states: empty-results state observed after clearing states; screenshot saved.
- Shortlist removal: chose06089 in County to remove, clicked Remove selected county; Shortlist(0) and disabled export buttons confirmed.

## Unresolved; do not mark passed
- Fresh incognito: shortcut attempt did not establish a visibly private window. Ordinary public load only is supported.
- Map: blank canvas in this remote browser; no map selection could be verified. Cause undetermined; do not infer all visitors experience it.
- Keyboard table selection: attempts did not establish a county change using keyboard alone; inconclusive.
- Exports: both Export shortlist CSV and Export source and quality JSON controls activated with Shasta saved. No completed files were recovered/verified; completion remains unverified.
- Performance: no valid startup or warm-interaction timing captured; <2-second target remains unmeasured. Tool latency is not app latency.
- Full same-county map/scatter/table linkage is incomplete because map was unavailable.

## Evidence
public-loaded.png; shortlist-added.png; extreme-filter-shortlist-retained.png; reset-defaults.png; no-states.png; scatter-napa-evidence.png; shortlist-removed.png.

Screenshots and this report must be reviewed and incorporated by local Codex; they are not yet committed to the team repository. These observations supplement, rather than overwrite, the earlier blocked local-Codex report.
