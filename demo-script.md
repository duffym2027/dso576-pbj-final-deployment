# Nurse Market Explorer — five-minute demo production script

**Status:** preserved rehearsal script. The supplied [uploaded demo](https://youtu.be/TXUTyCJbToo) instead uses eight narrated cards with genuine live screenshots and labeled analysis, not continuous footage of these planned actions. Napa's supplied CSV/JSON handoff is now checked; signed-out video playback remains pending. See [production review](evidence/demo/review.md) for the screen-recording mismatch and actual evidence.

**Voice direction:** a distinct adult feminine AI voice. Warm, bright and conversational. Use natural contractions, short thought groups and a lightly curious delivery. Let the decision and evidence carry the energy. No imitation of a named assistant or performer. Aim for 145–155 spoken words per minute during narration; leave the marked intervals quiet for screen actions. Do not read headings, action instructions, filenames or timing labels aloud.

**Recording target:** 5:00 including actions/loading. Use the actual [live app](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/), not localhost. Show the URL initially; hide unrelated browser tabs/bookmarks. Prepare a sufficiently wide window and readable zoom. Use the ranked table as the reliable selection route; avoid a lengthy national-map tour. Keep the current-quarter HPRD threshold at 0.00 and minimum reporting homes at 5. Do not change live app code or configuration.

**Evidence lock:** values below are from Alex's live screenshots, facility CSV and original-workbook check, linked in `validation.md`. Before recording, confirm the same FULL data periods and Napa values remain visible. If the deployed data differ, stop and reconcile the script rather than narrating a stale result. The account manager uses Alex's constructed research gate; neither the gate nor two-hour budget is an industry standard.

**Download handoff:** the recorder performs the two normal download clicks. Historical security restrictions on agent download inspection remain respected. Do not retry a rejected action or use a workaround. If a download is blocked, stop that take and leave export acceptance pending. The video must show an actual successful handoff before claiming the files were saved. Recording does not itself submit or email anything.

## 0:00–0:30 — A decision worth investigating

**Screen actions:** 0:00–0:05 show the live URL and title. Start with a fresh session and empty shortlist; wait for the page to finish rendering. Begin narration after the opening view settles. The remainder of this interval supports the opening question.

**Narration:**

> Where should a staffing team spend its next research hour? That's the question behind Nurse Market Explorer. It brings historical nursing-home contract use together with workforce context, so an account manager can choose a county to investigate and explain the choice. Let's walk through Napa, California. We'll look for enough evidence to take a small next step, while keeping the limits right in view.

## 0:30–1:05 — Set a territory and keep the rule visible

**Screen actions:** 0:30–0:38 select only CA in States; retain HPRD minimum 0.00 and home minimum 5. Pause for rerender. Point to both fixed PBJ quarters and OEWS vintage. Read the scenario-rule overlay silently: five homes each quarter; positive HPRD each quarter; reconciling/interpretable evidence; available score supply inputs.

**Narration:**

> First, we'll narrow the territory to California. We'll leave the demand minimum at zero and the reporting-home minimum at five. Those settings make the screen manageable, but they aren't a business approval rule. For this example, our manager also wants positive contract use in both quarters, available workforce inputs, and evidence that reconciles. That rule is a scenario assumption. We're deciding whether to investigate, not whether to launch a campaign.

## 1:05–1:45 — Select Napa and inspect the underlying result

**Screen actions:** 1:05–1:14 scroll to Ranked counties; locate Napa, FIPS 06055, and select its row. Allow detail to update. 1:14–1:45 frame County evidence with sidebar selections visible. Highlight six homes each quarter, both HPRDs and the score; avoid opening a new filter during narration.

**Narration:**

> Now let's select Napa from the ranked table. The detail panel shows six reporting homes in each quarter, so the five-home condition passes. Contract hours per resident-day are positive in both periods, rising from about point three nine to point five one. That's historical contract intensity, not a count of open jobs. The score is a relative screening signal. It helps organize attention; it doesn't tell us what profit or placements to expect.

## 1:45–2:20 — Show the missing-wage limitation

**Screen actions:** 1:45–1:52 scroll within the page to Labor area 34900: Napa, CA and the RN/LPN/CNA details. Keep the RN unavailable wage and its county quality flag readable. Point to available employment/density statuses without reading every value.

**Narration:**

> Here's the important wrinkle. The workforce inputs are available for all three occupations, but the registered-nurse median hourly wage isn't. The app keeps that gap visible. It doesn't quietly replace it with zero. Also, these employment estimates describe jobs already held across industries. They aren't a list of nurses ready to join our agency. So a usable score can coexist with an unanswered compensation question. That's exactly why this stays a research decision.

## 2:20–2:55 — Challenge the county headline

**Screen actions:** 2:20–2:28 expand Facility evidence by quarter. Show provider 555095 in both quarters and the coverage columns. Use a prepared overlay labelled “Recomputed from facility export” for 71.1% / 77.9%; do not present that overlay as an app feature. Keep original values visible alongside it.

**Narration:**

> Let's check what's behind the county headline. The facility export reconciles with the county totals, and the observed-day coverage has no recorded exclusions here. But one facility accounts for about seventy-one percent of contract hours in the earlier quarter and seventy-eight percent in the later one. Six reporting homes doesn't mean six equally active buyers. That concentration gives our manager a focused question for follow-up, rather than a reason to assume county-wide demand.

## 2:55–3:30 — Make the bounded decision

**Screen actions:** 2:55–3:05 show a concise overlay with the four conditions marked pass, labelled “Constructed case rule.” Keep Napa detail visible. 3:05–3:12 click Add to shortlist; wait for rerender. Show Napa under Shortlist with current_filter_eligible true. Do not claim that any facility has been contacted.

**Narration:**

> Under our stated rule, Napa earns a place on the research shortlist. The next step is capped at two hours: check current RN compensation and ask facilities about present agency-staffing interest. Those calls haven't happened. We still need current demand and commercial evidence before any recruiting campaign. The app's job is to make this first decision clear enough to question and defend. Let's save the county and carry its evidence forward.

## 3:30–4:25 — Export an auditable handoff

**Screen actions:** 3:30–3:38 show Napa alone in the shortlist. 3:38–3:50 recorder clicks Export shortlist CSV; wait for actual completion. 3:50–4:02 click Export source and quality JSON; wait for completion. 4:02–4:25 inspect the actual saved files: `nurse-market-shortlist.csv` has one Napa row, county_fips 06055, area_id 34900 and empty RN wage; JSON lists the same county/settings, source periods and provenance. Import IDs as Text if using a spreadsheet. If either file is not saved or does not match, stop the take and retain the gap in validation.

**Narration:**

> The shortlist has two companion downloads. The CSV carries county measures, settings, eligibility and missing values. The JSON carries source and quality context, so a colleague can see where the evidence came from. Save both together. When opening the CSV in a spreadsheet, import identifiers as text so leading zeros survive. These files support a traceable research handoff. They don't turn historical observations into current orders or make the missing wage disappear.

## 4:25–5:00 — Close with the decision and boundary

**Screen actions:** 4:25–4:35 return to Napa detail and shortlist; show the missing RN wage alongside the decision overlay. Hold the final screen for the last five seconds. End with the live URL on screen. Do not add a video URL until an actual upload exists.

**Narration:**

> So here's our decision: advance Napa to a small, clearly defined investigation. The app makes the historical evidence easier to inspect together, and it helps us spot the questions that matter next. Use it to choose where to look and what to ask. Then bring in current pay evidence, facility conversations and your team's commercial judgment. That's a more useful starting point than treating a ranking as the final answer.

## Production checklist — not spoken

- Record the actual screens, clicks and successful CSV/JSON handoff. Numeric overlays must state their source and must not redraw screenshots as app evidence.
- Keep pauses for loading. If a step exceeds its interval, shorten silence elsewhere or rerecord; do not speed through unreadable tables. Rehearse the actual generated voice because its pace may differ from the target.
- Confirm the voice is distinct, friendly and natural; avoid robotic number strings and exaggerated sales claims.
- Review the recorded video for legible selections, both downloads, accurate narration and no accidental personal browser content.
- Upload an approximately five-minute video as Unlisted; verify viewing without sign-in; add its actual URL to README. Neither a finished video nor a successful browser-export acceptance is implied by this script.
