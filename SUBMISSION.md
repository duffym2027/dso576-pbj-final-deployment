# Team MVP submission candidate

This archive is prepared for review, not an assertion that every requirement passes. The actual [demo URL](https://youtu.be/TXUTyCJbToo) and [live app](https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/) are in root README. No Brightspace submission is made.

## Required contents and evidence

| Requirement | Committed evidence | Status / limitation |
|---|---|---|
| Root README: user, decision, significance, live/demo links, data scope, laptop run commands | `README.md` | Included; public video playback pending |
| Root validation, exactly Design/Cases/Numbers/Tests | `validation.pdf`, `validation.md` | Included; PDF rendered and changed pages inspected; gaps explicitly retained |
| Five known cases with screenshots and final PDFs | `cases/`: Alex Rivera/Grant; Sophia Chen/Yanfei (Helen); Jordan Ellis/Michael; Priya Nair/Deven; Maya Patel/Lorraine | Included; original work and labeled team corrections/additions preserved; roster completeness unconfirmed |
| Correctness and tests | `evidence/mvp/`, `cases/evidence/`, `tests/`, case scripts | Prior suite: 129 passed in 11.09s; not rerun for documentation. Independent raw checks, fixtures and prepared-export checks separately scoped |
| Napa demo export handoff | `evidence/demo/` originals, check script and output | Supplied live-completion record plus locally verified bytes/arithmetic/publication; not raw-source validation |
| About-five-minute demo | Supplied YouTube URL; preserved local package | Local MP4 300 seconds; edited narrated live screenshots with labeled analysis. Material mismatch with screen-recording guidance; signed-out playback/upload identity pending |
| Anonymous/live interactive acceptance | Attributed reports in `evidence/browser-acceptance/` | Ordinary access, mouse table/scatter, empty/extreme/reset and shortlist supported; incognito, map/full linkage, keyboard and timing unresolved |
| Reproducible runtime | app/source, config, package declarations/lock, active `deployment/current.json` bundle | Included; exact committed file bytes retained; archive runtime integrity checked separately |

Case PDFs: `cases/case-alex-rivera-napa-feasibility.pdf`, `cases/case-sophia-chen-county-prioritization.pdf`, `cases/jordan-final.pdf`, `cases/case-priya-mingo-team.pdf`, `cases/case-maya-sales-team.pdf`. Original Priya submission and teammate drafts are also preserved. Supporting CSVs here are small prepared evidence, not raw CMS/BLS downloads. See `mvp-review.md` for the full rubric review and ownership distinctions.

## Packaging method

The Module 11 instructions specify a repository ZIP from the latest commit, with `.venv`, caches and raw data downloads excluded, under the 2 GB hand-in limit. This candidate uses `git archive`, preserving repository-relative paths and root README/validation. Before archiving, fetch/pull and reviewed documentation commits are pushed normally to `mvp/integration-20261103`; main is unchanged. The ZIP's archive comment identifies the exact packaged commit. A separate receipt and inventory report its file count, bytes, checksums and exclusions; they are not retroactively inserted into that commit.

Run each command separately from the team repository after reviewing the branch/worktree:

```text
git pull --ff-only
git archive --format=zip -o team-repo-submission-candidate.zip HEAD
```

Archive only committed files. Verify the committed inventory too: a mistakenly committed secret/cache/raw dataset would otherwise ship. Keep the active bundle selected by `deployment/current.json`; inactive local bundles are not part of the archive. Preserve unrelated uncommitted changes without staging them. The candidate ZIP/receipt are delivery artifacts, not new repository inputs.

## Remaining material gaps

Signed-out app and video access; map/full linkage and keyboard acceptance; startup/warm UI timing; explicit roster-completeness confirmation; demo format's difference from the screen-recording instruction. No unavailable check is marked passed. Existing limits on individual audit/test inputs, starting-build comparison and independent numerical validation remain disclosed in validation and `mvp-review.md`. Keep the live link active through December 16. The team must decide whether to submit this candidate with the disclosed gaps or address them before the deadline.
