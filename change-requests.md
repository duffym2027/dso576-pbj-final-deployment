# Change requests

Our team's log of what we found and what should change, kept in the top folder of our team repo
from Module 9 to Module 13. Pull before you edit it and push soon after.

- For each finding, copy the request template below to the end of this file, give it the next
  number and fill in every field.
- Never delete a request. When it is built, set its status to `built` with the commit; when the
  team decides against it, `declined` with the reason.
- When this file gets long, ask Codex to move the built and declined requests into a dated file
  in `change-requests-archive/` (for example `change-requests-archive/2026-11-02.md`) and leave
  only the open ones here. Numbers continue; never reuse one.

Request template:

```markdown
### CR-NN: short title

- **From:** name, YYYY-MM-DD
- **Part:** the feature, number or function
- **Evidence:** what you did and saw: the input, what you expected, what the tool gave
- **Change:** what should change, in a sentence or two
- **Priority:** high, medium or low
- **Status:** open
```

A filled request (from the class lottery app):

```markdown
### CR-01: chance above 100% with two slots

- **From:** Ana, 2026-10-21
- **Part:** `odds` (the chance of selection by wage level)
- **Evidence:** one person at Level I and one at Level IV, two slots. Both must be selected,
  so each chance is 1. `odds` gave 0.4 and 1.6.
- **Change:** select each person at most once (without replacement), so no chance passes 1.
- **Priority:** high
- **Status:** open
```

## Requests

<!-- Add new requests below this comment, at the end of the file, newest last. -->


### CR-01: Show a worked calculation for the selected county’s score

- **From:** Grant Woolf, 2026-10-26
- **Part:** County evidence panel and score interpretation
- **Evidence:** With California selected, demand minimum 0 and minimum reporting homes 5, I inspected Los Angeles (06037), which had a score around 27.25. I found how the score was calculated confusing. The app supplies its general formula and component percentiles (about 55.32 for demand and 13.42 for supply), but I still had to connect the inputs and calculation myself.
- **Change:** Add a selected-county worked calculation connecting quarterly HPRD, persistent demand, workforce density, reference ranks/percentiles, and the final square root. Use full precision internally, explain display rounding, and retain the fixed-reference and screening-only caveats. Acceptance: selecting Los Angeles shows the steps producing approximately 27.25; selecting another county updates every input and result consistently.
- **Priority:** medium
- **Status:** open
- **MVP phase 1 update (2026-11-03):** MVP phase 1 clarifies current-quarter filtering versus lower-quarter persistent demand. The full selected-county worked calculation remains open.

### CR-02: Identify facilities by name and city for follow-up

- **From:** Grant Woolf, 2026-10-26
- **Part:** County evidence — Facility evidence by quarter
- **Evidence:** I expanded Los Angeles’s facility evidence. The table contained provider_id, county_fips, quarter, staffing totals and quality fields, but no facility names or cities. Provider 055034 showed 3,005.8 contract hours for CY2026Q1, but I could not identify the home by name from this view.
- **Change:** Add verified facility names and cities alongside provider IDs, plus official profile links where available, so an account manager can identify facilities for follow-up. Join by provider ID and flag missing or ambiguous matches. Acceptance: names/cities appear where verified, IDs retain leading zeros, and enrichment neither duplicates rows nor changes staffing totals.
- **Priority:** medium
- **Status:** open

### CR-03: Provide actionable explanations for counties that fail eligibility filters

- **From:** Yanfei (Helen) Li, 2026-10-26
- **Part:** Shortlist table — eligibility explanations
- **Evidence:** I added Olmsted County, MN, and Lauderdale County, MS, to the shortlist, then increased minimum current contract HPRD from 0.00 to 0.55 while keeping minimum reporting homes at 5. Olmsted's HPRD was 0.5356, so it became ineligible, while Lauderdale's HPRD was 0.585 and it remained eligible. Both counties stayed shortlisted, but Olmsted's ineligibility explanation was cut off in the app table. The CSV included the complete reason.
- **Change:** Make each failed filter, the county's actual value, and the required threshold fully accessible within the app. Acceptance: Olmsted's explanation shows its current HPRD of approximately 0.5356 versus the minimum of 0.55 without requiring a CSV download, so analysts can understand why the county no longer qualifies.
- **Priority:** medium
- **Status:** open
- **MVP phase 1 update (2026-11-03):** MVP phase 1 implements readable shortlist exclusions with actual values and thresholds, including a full-text explanation beneath the table. Automated Olmsted/Lauderdale acceptance passed. Implementation is included in this MVP release; browser acceptance remains pending, so this request remains open. No duplicate request was added.


### CR-04: Add a county comparison and prioritization summary to the shortlist export

- **From:** Yanfei (Helen) Li, 2026-10-26
- **Part:** Shortlist export — comparison and colleague handoff
- **Evidence:** With minimum current HPRD 0.55 and minimum reporting homes 5, the exported shortlist showed Olmsted County with a higher opportunity score (96.09), but ineligible and with declining contract HPRD. Lauderdale County had a lower score (93.50), remained eligible, and showed increasing HPRD. The CSV provided the metrics and the JSON provided sources and quality information, but neither explained how to prioritize these counties when the indicators conflict.
- **Change:** Add an export comparison summary that states an eligibility-first prioritization rule, then compares opportunity scores and HPRD trends while explaining data limitations. Acceptance: the summary prioritizes Lauderdale for follow-up under that rule, retains Olmsted with its higher score and failed threshold explained, and notes that observed contract use does not directly measure unmet staffing demand.
- **Priority:** medium
- **Status:** open

### CR-05: Add a readable source and quality summary

- **From:** Michael Duffy, 2026-10-26
- **Part:** Source lineage and preparation quality
- **Evidence:** I expanded the source-lineage section. It exposed exact quality fields in one large JSON block, including 782 excluded days in 2025Q1 and 191 in 2026Q1, but I had to calculate that 973 out of 2,613,420 raw rows is about 0.037%. The app said source URLs, vintages, and retrieval times were in the manifest, but I had to download and interpret a second JSON file to see them.
- **Change:** Add a readable summary above the raw JSON showing each main source and vintage, retrieval date, excluded days as counts and percentages, unmatched geography, and a plain-language explanation of what each issue affects. Keep the raw quality JSON and manifest download as the detailed audit trail. Acceptance: a user can see the two quarter exclusion rates and source vintages without downloading or manually calculating anything.
- **Priority:** medium
- **Status:** open

### CR-06: Show when coverage gaps are concentrated

- **From:** Michael Duffy, 2026-10-26
- **Part:** Valid-day coverage among observed providers
- **Evidence:** Providence County's 2026Q1 coverage is 3,641 / 3,690 = 98.7%. A separate loop over provider-quarter rows showed that 40 providers had all 90 valid days, while provider 415066 had only 41. The high county percentage hides that one provider is below 50% coverage.
- **Change:** Next to county coverage, show the number of providers below a clear coverage threshold and the minimum provider coverage. Add a provider-level coverage percentage to the existing facility evidence so the user can see whether missing days are spread out or concentrated. Acceptance: Providence shows one provider below 90% and identifies its 41 / 90 valid-day coverage without changing the county aggregate.
- **Priority:** medium
- **Status:** open

### CR-09: Show why counties are excluded

- **From:** Lorraine Wangsawidjaja, 2026-10-26
- **Part:** Part 1 — county filters and eligibility results.
- **Evidence:** My Part 3 finding states that applying the county filters removes counties without explaining which eligibility requirement they failed. I would expect an excluded county to have a visible reason so I can understand the result. The specific filter settings and excluded county still need to be recorded; Part 1 currently describes an existing exclusion-reasons view, so this finding also needs to identify what that view does not explain.
- **Change:** Show the failed eligibility requirements for each excluded county alongside its relevant values and the required thresholds, accessible from the filtered results.
- **Priority:** medium
- **Status:** open
- **MVP phase 1 update (2026-11-03):** MVP phase 1 improves explanations for retained shortlisted counties only (see CR-03). Inspection of every previously unselected excluded county is outside this phase; this request remains open.


### CR-10: Flag shortlisted counties that no longer pass the filters

- **From:** Lorraine Wangsawidjaja, 2026-10-26
- **Part:** Part 1 — shortlist behavior after county filters change.
- **Evidence:** My Part 3 finding states that the shortlist retains counties excluded by later filter changes without clearly distinguishing them from currently eligible counties. I would expect a retained county to indicate when it no longer meets the current criteria. The county, original settings, and changed settings still need to be recorded; Part 1's automated walkthrough could not add a county to the shortlist because workforce inputs were missing.
- **Change:** Recheck shortlisted counties whenever the filters change. Flag any county that no longer qualifies and show which requirements it fails so the user can review it before relying on the shortlist.
- **Priority:** medium
- **Status:** open
- **MVP phase 1 update (2026-11-03):** MVP phase 1 retains existing eligibility flags and adds full readable reasons for retained shortlisted counties (see CR-03). Implementation is included in this MVP release; automated checks passed and browser acceptance remains pending, so this request remains open.

### CR-11: Show shared workforce areas in the shortlist

- **From:** Michael Duffy, 2026-11-09
- **Part:** Shortlist display and workforce interpretation
- **Evidence:** On the live app with MN selected, minimum current HPRD 0.00 and minimum reporting homes 5, I shortlisted Ramsey (27123) and Hennepin (27053). Both were eligible. Each county's evidence and the live CSV identify May 2025 OEWS area 33460 and repeat employment estimates totaling 64,490. The shortlist's six displayed columns omit the area ID and name. Adding the repeated employment values would give 128,980.
- **Change:** Show the OEWS area ID and name in the shortlist and flag counties sharing the same area and labor year. For this example, show two counties and one distinct labor area. Keep county demand, scores and eligibility separate. Any area employment summary must count the 64,490 estimate once and explain that it does not count available applicants. Counties in different areas remain separate.
- **Priority:** medium
- **Status:** open
