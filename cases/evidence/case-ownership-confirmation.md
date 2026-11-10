# Confirmed case ownership and roster check

Source: the project user's explicit confirmation in the working conversation, recorded with this documentation update. The user confirmed that Priya Nair’s Mingo case belongs to Deven Iyer and supplied the following known case owners.

| Case owner | Person / case |
|---|---|
| Grant Woolf | Alex Rivera — Napa feasibility research |
| Yanfei (Helen) Li | Sophia Chen — county prioritization |
| Michael Duffy | Jordan Ellis — shared-workforce study |
| Deven Iyer | Priya Nair — Mingo county-versus-facility decision |
| Lorraine Wangsawidjaja | Maya Patel — Los Angeles facility lead preparation |

**Priya authorship gap: closed by explicit user confirmation.** `cases/priya-mingo-final.pdf` remains Deven’s original submission, unchanged. `cases/priya-mingo-team-addendum.md`, the reconstructed checks/derived evidence and the updated combined team PDF contain explicitly labelled team additions. The confirmation does not attribute the reconstructed code or team-written wording to Deven, or attest to his originally claimed script execution or all-states walkthrough. Maya’s team-completed interpretation/verdict likewise remain team additions rather than newly attributed personal conclusions.

**Repository roster comparison: not independently closed.** Both advertised remote branches (`main` and `mvp/integration-20261103`) and tracked Markdown were inspected for a named team roster. No explicit named membership roster was found. `one-shot-prompt.md` describes five functional teammate contributions, not five named people. Git contributor identities are consistent with the five known owners: Grant/gwoolf, yanfei, duffym2027, Deven Iyer and lorraine-vw; Grant’s two commit-name aliases share one email. Commit authorship is not a complete membership register. No contradictory named roster was found, but there is no existing named roster against which to establish completeness. This file records the user-confirmed case ownership list; it is not used circularly as independent roster verification.

Read-only evidence commands:

```text
git grep -n -i -E 'roster|team members|team roster|team composition|five teammate' -- '*.md'
git shortlog -sne --all
git ls-tree -r --name-only origin/main
git ls-tree -r --name-only origin/mvp/integration-20261103
```

Original submissions and unrelated local work are preserved. This is team MVP documentation, not an amendment to an individual Brightspace submission. Browser acceptance and video requirements are unaffected.
