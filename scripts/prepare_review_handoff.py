"""Summarize completed checks and prepare an explicitly unfinished review handoff."""
import ast
from datetime import datetime,timezone
import hashlib
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence/final-integration'
cycles=[json.loads((E/f'cycles/cycle-{n:02}.json').read_text()) for n in range(1,11)]
assert all(c['pass'] for c in cycles)
counts=[]
for n in range(1,11):
    output=(E/f'cycles/cycle-{n:02}-step-2.txt').read_text(encoding='utf-8')
    counts.append(int(re.findall(r'(\d+) passed',output)[-1]))
audit=json.loads((E/'original-results-check.json').read_text())
mutations=json.loads((E/'mutations/results.json').read_text())
browser=json.loads((E/'browser-local-cases/results.json').read_text())
assert audit['status']=='PASS' and browser['pass'] and all(m['rejected_wrong_calculation'] for m in mutations)
current=json.loads((ROOT/'deployment/current.json').read_text())['bundle_id']
summary={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'ready_to_submit':False,
    'reason':'The public site still serves the prior release. Final-live captures/video and final root PDFs await the existing host refresh.',
    'completed_test_cycles':10,'tests_passed_by_cycle':counts,'final_suite_tests':counts[-1],
    'clean_archive_cycle':10,'intentional_wrong_calculations_rejected':len(mutations),
    'original_source_audit':audit['status'],'opening_rank_order_equal':audit['full_rank_order_equal'],
    'independently_scored_counties':audit['independently_scored_counties'],
    'expected_final_opening_count':717,'local_browser_cases_passed':True,
    'current_publication':current,'audited_publication':audit['publication'],
    'host_refresh_equivalence':'publication-equivalence.json','last_anonymous_live_check':json.loads((E/'live-release-check.json').read_text())}
(E/'review-readiness.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
tree=ast.parse((ROOT/'scripts/record_final_demo.py').read_text(encoding='utf-8'))
narration=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='NARRATION' for t in n.targets))
script='# Prepared final-live demo script\n\n**Recording pending the existing public host loading the final release. This is a plan, not a claim that a video has been recorded.**\n\n'
script+='The recording must show the real browser address bar, every state/county/facility/shortlist/download action, and each discussed value while it is readable. Use the assigned Napa research decision, not an unsupported claim that Napa ranks highest.\n\n'
for n,(name,text) in enumerate(narration,1):script+=f'## {n}. {name.replace("_"," ").title()}\n\n{text}\n\n'
(ROOT/'demo-script.md').write_text(script,encoding='utf-8')
(E/'README.md').write_text('''# Final integration evidence

The application and local checks are complete; the public deployment and final-live recording remain pending. `review-readiness.json` is the current machine-readable handoff. The root `SUBMISSION.md` lists the remaining steps through the existing hosting account.

- `cycles/`: ten successful complete automated-suite runs plus deployment integrity checks. Cycles 1–2 passed 157 tests; cycles 3–10 passed 158. Cycle 10 ran from a fresh Git archive after `uv sync --locked`, restoring only the committed checked fixture snapshot. Earlier interrupted/development runs are not counted as successes.
- `original-results-check.json`: the independent original CMS/BLS/Census audit, with file sizes/hashes, full-case figures, paired facility values and raw buying-home day examples. The check imports no application helpers and computes before reading app outputs solely for comparison.
- `independent-opening-ranking.csv` and `opening-comparison.csv`: the complete ordered 717-county opening result and paired full-precision comparisons/differences.
- `address-correction-effects.csv`: affected county hours, resident-days, rates and reporter counts before/after the eleven reviewed address corrections.
- `mutations/`: thirteen intentional wrong calculations rejected by actual failed assertions, not setup/import failures. Production files were never mutated.
- `browser-local-cases/`: actual local browser screenshots, downloaded CSV/JSON and recorded workflows/timings for all five cases. These are explicitly local captures, not final-live evidence. Navigation-to-DOM and click-dispatch times are not full app/rerun completion times.
- `publication-equivalence.json`: all six artifact files are byte-identical to the independently audited release. Comment-only app/requirements headers change no application AST, other application module, package version or pinned hash. This was an attempt to refresh the existing host through its repository connection.
- `preview-pdf-check.json`: report coverage, rendered pages, missing-glyph/bounds checks. The review PDFs are labeled drafts on every page.
- `live-release-check.json`: the latest anonymous public opening count; the required final code opens on 717, while the prior hosted release opens on 716.

## Commands

Normal offline app/tests use only the root README. The full-source audit is an additional command requiring the original publisher files listed in its receipt. The mutation check is `uv run python -X utf8 scripts/check_mutations.py`.

The optional real-browser checks use Windows Edge and Playwright:

```text
uv run --locked --with playwright python -X utf8 scripts/browser_final_workflows.py --url https://dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app/ --output evidence/final-integration/browser-live --cases
```

Once that final-live check passes, prepare and record the real desktop browser with its genuine address bar (Windows SAPI narration and ffmpeg):

```text
uv run --locked --with playwright --with imageio-ffmpeg python -X utf8 scripts/record_final_demo.py --prepare
uv run --locked --with playwright --with imageio-ffmpeg python -X utf8 scripts/record_final_demo.py
```

The recorder requires the 717-county public app before it records. It does not create or sign into a hosting account. It verifies the Napa CSV and source metadata afterward and checks that the final video is under 100 MB.

Build final report Markdown after final-live captures exist:

```text
uv run python -X utf8 scripts/build_final_documents.py
```

For clearly labeled local review drafts, add `--local-preview`. Render with `uv run tools/render_mvp_documents.py --source validation.md --output validation.pdf --render-dir tmp/final/validation --footer "TEAM FINAL | Nurse Market Explorer"` and likewise for response-letter.md. `uv run scripts/check_report_pdfs.py` checks the final rendered reports. These documentation tools declare their own optional dependencies and do not change the app environment.
''',encoding='utf-8')
print(json.dumps({'completed_cycles':10,'test_counts':counts,'mutation_checks':len(mutations),'ready_to_submit':False}),flush=True)
