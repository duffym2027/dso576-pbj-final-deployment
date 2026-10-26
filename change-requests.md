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

### CR-02: Identify facilities by name and city for follow-up

- **From:** Grant Woolf, 2026-10-26
- **Part:** County evidence — Facility evidence by quarter
- **Evidence:** I expanded Los Angeles’s facility evidence. The table contained provider_id, county_fips, quarter, staffing totals and quality fields, but no facility names or cities. Provider 055034 showed 3,005.8 contract hours for CY2026Q1, but I could not identify the home by name from this view.
- **Change:** Add verified facility names and cities alongside provider IDs, plus official profile links where available, so an account manager can identify facilities for follow-up. Join by provider ID and flag missing or ambiguous matches. Acceptance: names/cities appear where verified, IDs retain leading zeros, and enrichment neither duplicates rows nor changes staffing totals.
- **Priority:** medium
- **Status:** open
