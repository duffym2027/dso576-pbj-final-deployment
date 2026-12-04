# Module 13: Lorraine Wangsawidjaja's contribution

**Project:** Nurse Market Explorer  
**Contribution:** County-specific warnings for scores supported by very few reporting homes  
**Work date:** November 29, 2026 (America/Los_Angeles)  
**Implementation checkout:** `../dso576-pbj-staffing-project-lorraine-warning`  
**Local branch:** `lorraine/small-home-warning`  
**Starting implementation commit:** `b29fc177757e39634967a166ed2cc192bce86806`

## Part A: the record of what happened

### A1. The problem

The overall MVP feedback asks the team to **“warn when a score rests on very few homes.”** This contribution addresses that feedback point. It does not claim to complete the other feedback points or the entire final-product checklist.

The existing implementation warns in the sidebar when the user lowers the minimum-home filter below five. It does not connect that warning to a particular county or identify which quarter has limited reporting-home evidence. A retained shortlist can also continue showing a county's score after the filter is raised, when that generic sidebar warning disappears.

The checked runtime data provide a concrete example: Greene County, Mississippi (FIPS 28041), has two reporting homes in each quarter and a score of 97.4323953698396, displayed as 97.4. After lowering the minimum-home filter to one, that county is eligible. A high relative score can therefore be supported by a few facilities; it does not establish broad county coverage or strong statistical confidence. This example comes from the shipped prepared evidence inspected in this session, not a new independent raw-data rebuild.

### A2. Work log

The following entries retain the recorded prompts and distinguish student authorization from agent choices. Later entries marked “Recorded” summarize work completed during this turn; no additional student prompts are invented.

**Entry 1. Recorded 2026-11-29 13:23:40 PST.**

Prompt (copied exactly):

```text
Copy \~/dso576/13-iterate/my-contribution.md into this repo as my-contribution-[your name].md, and add that file name to .git/info/exclude, so that Git never commits it. From now on, after each step of this chat, add a short entry to the work log (A2) of that file: the date and time, the prompt I typed, copied exactly, what you did, and the key output. Where my prompt states a decision or a reason, mark the entry "My decision" and keep my words unchanged. Never log a choice that I did not state, and never write a reason for me: if a step needs a choice that I have not made, stop and ask me. Write only what happened. Never write Part B.
```

Done: Read the template and 13-iterate/AGENTS.md. Git checks in /Users/lorraine/dso576 failed with `fatal: not a git repository (or any of the parent directories): .git`. Found multiple repositories and asked for the destination folder and name. No files were changed in that step. The original step's time was not captured; this entry was recorded after clarification.

**Entry 2. 2026-11-29 13:23:40 PST. My decision**

Prompt (copied exactly):

```text
put it in 13 iterate and my name is lorraine wangsawidjaja
```

Done: Copied the template into 13-iterate as my-contribution-lorraine-wangsawidjaja.md, inserted these A2 entries, and added the file name to 13-iterate/.git/info/exclude. The destination did not previously exist, and Git did not list it as tracked. Part B was left as supplied in the template. No commit was made.

Verification: `git check-ignore -v my-contribution-lorraine-wangsawidjaja.md` returned:

```text
.git/info/exclude:7:my-contribution-lorraine-wangsawidjaja.md	my-contribution-lorraine-wangsawidjaja.md
```

`git status --short` returned no output.

**Entry 3. 2026-11-29 13:36:39 PST.**

Prompt (copied exactly):

```text
based on this context can you fill out all of my contribution lorraine wangsawidjaja md. Here is the feedback that I need to pick one thing to fix. let me know what your fixing before u generate the whole page.

**Overall feedback**

You built a careful, honest screening app with a clear idea: past contract use set against the nursing workforce of each area. A rebuild of all 2,792 scores and the 716-county ranking from the CMS and BLS files gives exactly your values, and the Jordan, Priya and Maya cases are strong work. For the final product, mark counties with no contract hours in a quarter, explain homes counted outside the county of their address, warn when a score rests on very few homes, make the map select counties, and drop the status notes that present the hand-in as unfinished. Then add the parts that *Team final product* (`final.md`) newly asks of every team, including tests that would catch a wrong contract-hours sum.
```

Done: Read the Module 13 instructions, contribution template and existing log, the one-fix prompts, and the final-product requirements for tests and small-group interpretation. Inspected the local team app: app.py warns when the minimum-home filter is below five; src/controls.py filters each quarter by the chosen minimum; src/views.py detail() displays reporting-home counts without a county-specific small-group warning. This is local-code evidence only; the live deployment was not checked. Presented the feedback issues and implementation alternatives for the student to choose before changes. No product code was changed, no fix or test was run, and no diff or completion evidence was generated. Part B was left unchanged.


**Entry 6. Recorded 2026-11-29 13:42:20 PST. Agent's implementation choices and first rerun.**

Prompt: continuation of entry 4; no additional student prompt. Choices below were made by the agent under that authorization.

Done: Added one shared `small_home_warning` rule based on each quarter's reporting-home count, independent of the active minimum-home filter. Added the same warning beside the selected score, in the ranked table, in map/scatter tooltips, and beneath each affected retained-shortlist entry. Counts below five warn; five does not. The message says this is a screening caution, not a statistical confidence threshold. The agent extended the initial detail-only plan to these other comparison points so a warning cannot disappear when a user looks at a ranking or raises the filter after shortlisting. Calculation, ranking, filter and export rules were not changed.

The app verifies source-code hashes against its runtime bundle. To keep the modified local app runnable without weakening that validation, ran an explicit UI-only republication from the already checked shipped bundle. The script checked the original code against Git HEAD, the config hash and every artifact checksum, allowed changes only to app.py and src/views.py, copied the runtime artifacts unchanged and wrote a new content-addressed manifest/pointer. New bundle ID: `d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9`. All data, metadata, source and quality artifact bytes match the original; `load_deployment` verified 3,223 counties and reference 2,792. No raw-data preparation or remote deployment was performed.

First post-fix regression: `1 failed, 8 passed in 9.38s`. The remaining failure was a test-harness error: Pydeck's LocalDeck has no public `tooltip` attribute. Corrected the inspection to the supported `to_html(as_string=True)` output, preserving the assertion that the tooltip contains the warning placeholder. No expected warning, count, score or UI outcome was relaxed. Added README instructions explaining the warning and regression command. Full rerun results follow in the next entry and A4.


### A3. The diff of the change

The fix is not committed. The first diff below is the literal output of `git diff --no-ext-diff -- README.md app.py deployment/current.json src/views.py` from the implementation checkout. The two following diffs are the literal outputs of `git diff --no-ext-diff --no-index -- /dev/null [new file]` for the new regression test and new runtime manifest. No lines inside these outputs were rewritten.

```diff
diff --git a/README.md b/README.md
index b50d2bc..0ad1fb3 100644
--- a/README.md
+++ b/README.md
@@ -157,3 +157,21 @@ Pending manual browser checks: fresh incognito app access; same-county map/scatt
 Future only: scheduled preparation and containerized Streamlit readers. Phase 1
 ships a versioned runtime bundle used by the live deployment.
 The live app is deployed. Historical build reports retain their original dates and acceptance scope. Keep the public app available through December 16. All five cases and the supplied video URL are included. The committed repository is packaged as a submission candidate with unresolved checks and playback limitations disclosed in [SUBMISSION.md](SUBMISSION.md).
+
+## Reporting-home evidence warning
+
+When either PBJ quarter has fewer than five reporting homes, the county detail
+shows a warning beside the score with the affected quarters and their counts.
+The ranked table and map/scatter tooltips carry the same warning. A shortlisted
+county keeps its warning even if a later filter change excludes it. The warning
+does not alter scores, rankings, eligibility, source data or CSV columns. Five
+is the existing default screening minimum, not a statistical confidence
+threshold; five or more homes does not establish complete or representative
+county coverage. Inspect the facility evidence before prioritizing outreach.
+
+Regression checks use boundary fixtures, the shipped county evidence and
+Streamlit AppTest (server-side UI execution, not a browser click test):
+
+```text
+python -m pytest tests/test_small_home_warning.py -q --tb=short
+```
diff --git a/app.py b/app.py
index b7560cc..b2d8c8d 100644
--- a/app.py
+++ b/app.py
@@ -11,7 +11,7 @@ from src.controls import defaults,resolve
 from src.explanations import exclusion_explanations
 from src.runtime import cache_key,load_bundle
 from src.shortlist import update_shortlist,export_shortlist
-from src.views import render_linked,render_detail,selection_action,LIMITATIONS
+from src.views import render_linked,render_detail,selection_action,small_home_warning,LIMITATIONS
 
 CONFIG=Path(__file__).with_name('config.yaml')
 st.set_page_config(page_title='Nurse Market Explorer',layout='wide')
@@ -101,6 +101,9 @@ def main():
     if shortlist_display:
         st.dataframe(pd.DataFrame(shortlist_display),hide_index=True,width='stretch')
         for row in selected_rows:
+            warning=small_home_warning(row)
+            if warning:
+                st.warning(f"{row['county_name'] or row['county_fips']}, {row['state']} ({row['county_fips']}): {warning}")
             explanations=exclusion_explanations(row,state)
             if explanations:
                 st.markdown(f"**{row['county_name'] or row['county_fips']}, {row['state']} ({row['county_fips']}) — outside current filters**")
diff --git a/deployment/current.json b/deployment/current.json
index 21331c7..54b9fee 100644
--- a/deployment/current.json
+++ b/deployment/current.json
@@ -1,4 +1,4 @@
 {
-  "bundle_id": "c216bf610f7e60916137db6a0ce49f63a3224bd6480e09e7c93a15fa940a525d",
-  "manifest_sha256": "984cb175ac89c94dcb94523e03c5d51c10577cfe6d8e4eebb3a6ff780afbe954"
+  "bundle_id": "d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9",
+  "manifest_sha256": "e99eb899a8e89f3251f39bc4138b11160dd1ac104a10a07437bcf344d7da2eaf"
 }
diff --git a/src/views.py b/src/views.py
index a628a87..682032e 100644
--- a/src/views.py
+++ b/src/views.py
@@ -8,6 +8,7 @@ import pydeck as pdk
 from src.contracts import Action
 from src.scoring import ranked
 from src.controls import records
+from src.config import QUARTERS
 
 class LocalDeck(pdk.Deck):
     """Pinned Streamlit 1.66.1 no-basemap sentinel prevents its Carto fallback."""
@@ -19,6 +20,19 @@ class LocalDeck(pdk.Deck):
 
 LAYER_ID='county-polygons' 
 CURRENT='CY2026Q1'
+SMALL_HOME_THRESHOLD=5
+
+
+def small_home_warning(row):
+    """Caution follows each quarter's evidence, independently of user filters."""
+    affected=[f"{q}: {row['reporting_homes_'+q]}" for q in QUARTERS
+              if row['reporting_homes_'+q]<SMALL_HOME_THRESHOLD]
+    if not affected:
+        return ''
+    return ('Few reporting homes — '+ '; '.join(affected)+'. '
+            'Rates and scores can reflect only a few facilities; inspect facility evidence '
+            'before prioritizing outreach. Five homes is a screening caution, '
+            'not a statistical confidence threshold.')
 
 
 def display(value,digits=3):
@@ -43,22 +57,23 @@ def map_chart(screening,counties,eligible_ids,selected=None):
         props=dict(county_fips=c['county_fips'],county_name=c['county_name'],state=c['state'],eligible=eligible,
             score=display(r['score'],1),hprd=display(r['hprd_'+CURRENT]),homes_prior=r['reporting_homes_CY2025Q1'],homes_current=r['reporting_homes_CY2026Q1'],
             area_id=r['area_id'] or 'unavailable',area_name=r['area_name'] or 'unavailable',
+            evidence_warning=small_home_warning(r),
             fill=color,line=[255,150,0,255] if selected==c['county_fips'] else [245,245,245,150],line_width=3 if selected==c['county_fips'] else .5)
         features.append(dict(type='Feature',id=c['county_fips'],properties=props,geometry=json.loads(c['geometry'])))
     layer=pdk.Layer('GeoJsonLayer',dict(type='FeatureCollection',features=features),id=LAYER_ID,
         pickable=True,stroked=True,filled=True,get_fill_color='properties.fill',get_line_color='properties.line',
         get_line_width='properties.line_width',line_width_units='pixels',line_width_min_pixels=.5,auto_highlight=False)
     return LocalDeck(layers=[layer],initial_view_state=pdk.ViewState(latitude=38,longitude=-98,zoom=2.3),
-        map_provider=None,map_style=None,tooltip={'html':'<b>{county_name}, {state}</b> ({county_fips})<br/>Score {score} / 100<br/>Current HPRD {hprd}<br/>Homes 2025Q1 / 2026Q1: {homes_prior} / {homes_current}<br/>Area {area_id}: {area_name}'})
+        map_provider=None,map_style=None,tooltip={'html':'<b>{county_name}, {state}</b> ({county_fips})<br/>Score {score} / 100<br/>Current HPRD {hprd}<br/>Homes 2025Q1 / 2026Q1: {homes_prior} / {homes_current}<br/>{evidence_warning}<br/>Area {area_id}: {area_name}'})
 
 
 def scatter_chart(screening,eligible_ids,selected=None):
     rows=eligible_rows(screening,eligible_ids)
     fig=go.Figure(go.Scatter(x=[r['hprd_'+CURRENT] for r in rows],y=[r['supply_density'] for r in rows],
-        mode='markers',customdata=[[r['county_fips'],r['county_name'],r['state'],r['area_id'],r['area_employment']] for r in rows],
+        mode='markers',customdata=[[r['county_fips'],r['county_name'],r['state'],r['area_id'],r['area_employment'],small_home_warning(r)] for r in rows],
         marker=dict(size=9,color=[r['score'] for r in rows],cmin=0,cmax=100,colorscale='Blues',colorbar=dict(title='Score / 100'),
                     line=dict(color=['orange' if r['county_fips']==selected else 'white' for r in rows],width=[3 if r['county_fips']==selected else 1 for r in rows])),
-        hovertemplate='%{customdata[1]}, %{customdata[2]} (%{customdata[0]})<br/>Current HPRD %{x:.3f}<br/>Supply %{y:.2f} jobs / 1,000<br/>Area %{customdata[3]}<br/>Area employment %{customdata[4]:,.0f}<br/>Score %{marker.color:.1f}<extra></extra>'))
+        hovertemplate='%{customdata[1]}, %{customdata[2]} (%{customdata[0]})<br/>Current HPRD %{x:.3f}<br/>Supply %{y:.2f} jobs / 1,000<br/>Area %{customdata[3]}<br/>Area employment %{customdata[4]:,.0f}<br/>Score %{marker.color:.1f}<br/>%{customdata[5]}<extra></extra>'))
     fig.update_layout(xaxis_title='Current contract hours per resident-day (CY2026Q1)',yaxis_title='Supply density (jobs per 1,000)',height=400,margin=dict(l=10,r=10,t=20,b=10))
     return fig
 
@@ -90,11 +105,11 @@ def render_linked(st,screening,counties,controls,widget_suffix=''):
     st.subheader('Demand vs. labor supply')
     st.caption('Compare realized contract use with workforce concentration. Counties sharing an OEWS area repeat its estimates and form horizontal bands; these are screening signals, not profitability estimates.')
     scatter_event=st.plotly_chart(scatter_chart(screening,ids,selected),key='scatter_'+widget_suffix,on_select='rerun',selection_mode='points',width='stretch')
-    rows=eligible_rows(screening,ids)
+    rows=[dict(r,evidence_warning=small_home_warning(r)) for r in eligible_rows(screening,ids)]
     st.subheader('Ranked counties — selection fallback')
     if not rows:
         st.info('No eligible counties. Adjust filters or reset; thresholds are not relaxed automatically.')
-    columns=['county_fips','county_name','state','score','hprd_CY2026Q1','reporting_homes_CY2025Q1','reporting_homes_CY2026Q1','area_id']
+    columns=['county_fips','county_name','state','score','evidence_warning','hprd_CY2026Q1','reporting_homes_CY2025Q1','reporting_homes_CY2026Q1','area_id']
     table_event=st.dataframe(pd.DataFrame(rows,columns=columns),hide_index=True,on_select='rerun',selection_mode='single-row',key='table_'+widget_suffix,width='stretch')
     return [('map',map_event),('scatter',scatter_event),('table',table_event)],[r['county_fips'] for r in rows]
 
@@ -147,6 +162,9 @@ def render_detail(st,screening,facility_evidence,selected,shortlist,metadata):
             st.write(f"Observed homes: {q['observed_providers']}; zero-valid homes: {q['zero_valid_providers']}")
     st.write(f"Absolute HPRD change: {display(r['delta'])}")
     st.write(f"Score {display(r['score'],1)} / 100 · fixed reference {r['reference_n']:,} counties")
+    warning=small_home_warning(r)
+    if warning:
+        st.warning(warning)
     st.write(f"Persistent demand {display(r['persistent_demand'])}; supply density {display(r['supply_density'],2)} jobs / 1,000")
     st.write(f"Demand percentile {display(r['demand_percentile'],2)}; supply percentile {display(r['supply_percentile'],2)}")
     st.markdown(f"**Labor area {r['area_id'] or 'unavailable'}: {r['area_name'] or 'unavailable'}**")
diff --git a/tests/test_small_home_warning.py b/tests/test_small_home_warning.py
new file mode 100644
index 0000000..e7206ee
--- /dev/null
+++ b/tests/test_small_home_warning.py
@@ -0,0 +1,112 @@
+"""Small-group warnings must follow county evidence, not the active filter."""
+import json
+from pathlib import Path
+
+import pyarrow.parquet as pq
+import pytest
+from streamlit.testing.v1 import AppTest
+
+from src import views
+from src.contracts import Action
+from src.controls import defaults, resolve
+from src.deployment import publication
+
+ROOT = Path(__file__).resolve().parents[1]
+
+
+def shipped_rows():
+    run, _ = publication(ROOT / "config.yaml")
+    return pq.read_table(run / "screening.parquet").to_pylist()
+
+
+@pytest.mark.parametrize("prior,current,affected", [
+    (1, 8, ["CY2025Q1: 1"]),
+    (8, 4, ["CY2026Q1: 4"]),
+    (2, 3, ["CY2025Q1: 2", "CY2026Q1: 3"]),
+    (0, 5, ["CY2025Q1: 0"]),
+    (4, 5, ["CY2025Q1: 4"]),
+    (5, 5, []),
+    (8, 12, []),
+])
+def test_warning_identifies_each_small_quarter_and_boundary(prior, current, affected):
+    row = dict(reporting_homes_CY2025Q1=prior, reporting_homes_CY2026Q1=current)
+    before = row.copy()
+    text = views.small_home_warning(row)
+    assert row == before
+    if not affected:
+        assert text == ""
+        return
+    assert "Few reporting homes" in text
+    assert "not a statistical confidence threshold" in text
+    for fragment in affected:
+        assert fragment in text
+    for quarter, count in [("CY2025Q1", prior), ("CY2026Q1", current)]:
+        if count >= 5:
+            assert quarter not in text
+
+
+def test_real_county_warning_reaches_charts_without_changing_scores():
+    rows = shipped_rows()
+    candidate = next(row for row in rows if row["score"] is not None
+                     and 0 < row["reporting_homes_CY2025Q1"] < 5
+                     and 0 < row["reporting_homes_CY2026Q1"] < 5)
+    fips = candidate["county_fips"]
+    controls = resolve(rows, defaults(rows), Action(kind="set_filters", min_homes=1))
+    assert fips in controls.eligible_ids
+    before = dict(candidate)
+    warning = views.small_home_warning(candidate)
+    run, _ = publication(ROOT / "config.yaml")
+    counties = pq.read_table(run / "counties.parquet")
+    deck = views.map_chart(rows, counties, controls.eligible_ids)
+    features = json.loads(deck.to_json())["layers"][0]["data"]["features"]
+    props = next(feature["properties"] for feature in features if feature["id"] == fips)
+    assert props["evidence_warning"] == warning
+    assert "{evidence_warning}" in deck.to_html(as_string=True)
+    scatter = views.scatter_chart(rows, controls.eligible_ids)
+    point = next(point for point in scatter.data[0].customdata if point[0] == fips)
+    assert point[5] == warning
+    assert "%{customdata[5]}" in scatter.data[0].hovertemplate
+    assert candidate == before
+
+
+def test_real_app_warns_in_detail_ranking_and_retained_shortlist():
+    rows = shipped_rows()
+    # Actual released evidence; no fabricated county or altered home count.
+    candidate = next(row for row in rows if row["score"] is not None
+                     and 0 < row["reporting_homes_CY2025Q1"] < 5
+                     and 0 < row["reporting_homes_CY2026Q1"] < 5)
+    fips = candidate["county_fips"]
+    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
+    assert not app.exception
+    app.number_input(key="filter_homes").set_value(1).run()
+    assert not app.exception
+    state = resolve(rows, app.session_state["business"], Action(kind="select", county_fips=fips)).state
+    app.session_state["business"] = state
+    app.run()
+    assert not app.exception
+    warnings = [item.value for item in app.warning if "Few reporting homes" in item.value]
+    assert len(warnings) == 1
+    for quarter in ("CY2025Q1", "CY2026Q1"):
+        assert f"{quarter}: {candidate['reporting_homes_' + quarter]}" in warnings[0]
+    ranking = next(item.value for item in app.dataframe if "evidence_warning" in item.value.columns)
+    ranked_row = ranking.set_index("county_fips").loc[fips]
+    assert "Few reporting homes" in ranked_row.evidence_warning
+    assert ranked_row.score == candidate["score"]
+    assert any(f"Score {candidate['score']:.1f}" in item.value for item in app.markdown)
+    next(button for button in app.button if button.label == "Add to shortlist").click().run()
+    assert not app.exception
+    # Raising the filter clears detail selection, but a retained shortlist must still warn.
+    app.number_input(key="filter_homes").set_value(5).run()
+    assert not app.exception
+    assert app.session_state["business"].selected_county is None
+    assert fips in app.session_state["business"].shortlist
+    assert any("Few reporting homes" in item.value and fips in item.value for item in app.warning)
+    app.number_input(key="filter_homes").set_value(1).run()
+    large = next(row for row in rows if row["score"] is not None
+                 and row["reporting_homes_CY2025Q1"] >= 5
+                 and row["reporting_homes_CY2026Q1"] >= 5)
+    app.session_state["business"] = resolve(rows, app.session_state["business"],
+        Action(kind="select", county_fips=large["county_fips"])).state.model_copy(update={"shortlist": frozenset()})
+    app.run()
+    assert not app.exception
+    assert not any("Few reporting homes" in item.value for item in app.warning)
diff --git a/deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/manifest.json b/deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/manifest.json
new file mode 100644
index 0000000..0e7480a
--- /dev/null
+++ b/deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/manifest.json
@@ -0,0 +1,58 @@
+{
+  "artifacts": {
+    "counties.parquet": "9ed8e99710efdc503b731af83b23d200af913e70cdc6a18b3920d0a43610b090",
+    "facility_quarter.parquet": "d14b2fffa89749db5b714515dd61a00ac635d2dc2299dab806cfe4954f39eb99",
+    "metadata.json": "d18e660feb670b69e451780016eca0fbf0dc94b3f126a3fc2e8845807638868a",
+    "quality_report.json": "eb36fe93a5e271a9494e441d0796b7e8a4a9963c433c5ddd69b974a3ca0809ac",
+    "screening.parquet": "2e4a7c7321917748bd3abc4be1b07c932b85e1dc74f2749d53365e159adb09b7",
+    "source_manifest.json": "57f8e225c2e8d34e275bb720426977f55f933356cf392f95d982dee5b7c99364"
+  },
+  "code": {
+    "app.py": "715b3e8f601cea4a0a85ec1d0c7cedfbfcf68931fe8d679fb2773aeae42c4898",
+    "pyproject.toml": "4c08adda1af782b5ed520d0e331a2c5e3013ef885bc0b546a49d9d1cc990597c",
+    "requirements.txt": "4609c9c367714dae9c6ec3609a905350699d536fba2ead17efb259f0ce4949d9",
+    "src/__init__.py": "853b6a69b5a06836a20c2c3884b2184912db33a69375a5dfd7fb1f5506968dcc",
+    "src/artifacts.py": "4f4dcd53899df475acd0c662680b2b73d2b8ca238fa3890a605288316f4d20b7",
+    "src/benchmark.py": "6eef6a92d7af993ef23a11321c6d9e2e1f03ec8f6e5eda34edb4e5ed61a7a1fa",
+    "src/check_pbj.py": "bd42e50dc1d7ab0db703a8489723cacf9c9c3984a6d6b4ece7f3b826c776706c",
+    "src/config.py": "bcb8f840d0f2d3ac1da33d2bf1de402044ebde99491febe2b854a02814881b37",
+    "src/contracts.py": "c5f91599467c18d492fe21c26400c89061a0caba48726ab7f2cb5c63f19277c5",
+    "src/controls.py": "ccdb9407c12a506e57cce0a419158b91ca856e382df1fa4554979eb248e4e8ec",
+    "src/data.py": "99d0bd0de70eeeb30276041f30ea126a96b58ff8fd0e74652713b9506f42529b",
+    "src/deployment.py": "e6059468cf6943114aa82746574888b490ede0cae7e7d8184bfaa52fcc746b86",
+    "src/explanations.py": "dde65e4f79446b3995b128498d5aa2ec0e8bea6e6850409ebb3883ae16ec601d",
+    "src/metrics.py": "07d2f508cb6edcc32e4715c152f8a8cfdeac48300ce9ffa4d83f86a5951ad2e9",
+    "src/normalize.py": "2e19fbc3e266fb053a6b01c489c44fff743631388ea9166e19d8d129ed2fee0a",
+    "src/prepare.py": "4931fc9bd7d92952cf7a78a9302cba1abd723baaf09bd77b71458f2639e8fa2d",
+    "src/provenance.py": "65acd60f2c82e64c06efd791a3d7d2599de9b0af7a80cab6ac47915e08e3ec9e",
+    "src/runtime.py": "856b7eb6c2d54af9a5296d57652c0e1afa4089766d55645085093e80665a232b",
+    "src/scoring.py": "d3a437c93a97fe28803befe23de6dca4941ffdd4854215537e66d4a8b0b3d59d",
+    "src/shortlist.py": "f5362813d7bb2983d01bda60ac1d57a28bf763ad1bc1c741cf6afa300b2c2aa9",
+    "src/sources.py": "d200ceb3eb67344a46eb1a401d4ae7acf09720939c3d312687224ca61a5b8504",
+    "src/views.py": "660dec5574736ca677e2ba65d6590ebc704fe2e9932d83186f402e724e5e8f2f",
+    "uv.lock": "0cbd9f280e8e7a7356902beb621ac4ff3d02d9c3211b4e86f6b368602bdee5f4"
+  },
+  "config_sha256": "62c1aa7337b3da248befc8333eefe786a02aa95005c131c19c711b7d439c2e53",
+  "format": "nurse-market-deployment-v1",
+  "upstream": {
+    "source_manifest_sha256": "ce2e41e27f0ae4714ef7d2b2c9dacdfa5ac70de044dbafacaea66e1c8450d047",
+    "stages": {
+      "measures": {
+        "manifest_sha256": "034aaa703b9ac90097b41336e7e24d432dbbc8bcc48899e3e066b4569440da8c",
+        "run_id": "e784ff9df93fa58b20a81427409a27afda086398c82f9f273607d1a61f1adb60"
+      },
+      "normalized": {
+        "manifest_sha256": "b8924b0028ac074d3971c2192d70a5ad2edd90865a26cfdc84a2c9b700ad9ad8",
+        "run_id": "82b64419d210665e0319f6d0eb153161c86b3ccf370d5e505c34b26e691d43fd"
+      },
+      "pbj": {
+        "manifest_sha256": "9becf93934e301daddac1acee4a3ef5eee6c976f32dbfe8d71de49fd044aada0",
+        "run_id": "895e5d2e0ee269298c9f9048a7437268ceec0159af43068ea348ca4a4c8f0e41"
+      },
+      "screening": {
+        "manifest_sha256": "e5bdca946a70edc4cf1f2866048d9c5010d3c26830c116f278a03c0bed6d00f1",
+        "run_id": "44848d57982e60b879d55a49dc0a348f04c7c4e77c8510834ff01564d279ab23"
+      }
+    }
+  }
+}
```

The new runtime directory also contains the following files, omitted from this text diff because their bytes are identical to the corresponding files in the original runtime publication. They are required alongside its new manifest/pointer if this change is later committed. The checksum checks and `load_deployment` verification were retained; they were not disabled.

- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/counties.parquet`
- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/facility_quarter.parquet`
- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/metadata.json`
- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/quality_report.json`
- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/screening.parquet`
- `deployment/d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9/source_manifest.json`

### A4. One check that the fix works

**Expected (agent-authored; recorded before the first regression run):** Before the fix, county-specific warning checks fail. After the fix, either quarter below five triggers a warning naming that quarter and count; five does not. The selected score stays the same, ranking and chart warnings identify the same county, and a retained shortlist continues warning after the minimum-home filter rises.

The regression uses explicit count-boundary fixtures and actual rows from the shipped runtime publication. Its app test uses Streamlit AppTest, including a business-state selection action as the existing suite does. It verifies server-side rendered elements; it is not evidence of actual mouse clicks or visual layout in a browser.

**Command**, run from the implementation checkout using its own project interpreter:

```text
.venv/bin/python -m pytest tests/test_small_home_warning.py -q --tb=short
```

**Complete output before changing production code:**

```text
FFFFFFFFF                                                                [100%]
=================================== FAILURES ===================================
____ test_warning_identifies_each_small_quarter_and_boundary[1-8-affected0] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
____ test_warning_identifies_each_small_quarter_and_boundary[8-4-affected1] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
____ test_warning_identifies_each_small_quarter_and_boundary[2-3-affected2] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
____ test_warning_identifies_each_small_quarter_and_boundary[0-5-affected3] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
____ test_warning_identifies_each_small_quarter_and_boundary[4-5-affected4] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
____ test_warning_identifies_each_small_quarter_and_boundary[5-5-affected5] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
___ test_warning_identifies_each_small_quarter_and_boundary[8-12-affected6] ____
tests/test_small_home_warning.py:34: in test_warning_identifies_each_small_quarter_and_boundary
    text = views.small_home_warning(row)
           ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
_______ test_real_county_warning_reaches_charts_without_changing_scores ________
tests/test_small_home_warning.py:57: in test_real_county_warning_reaches_charts_without_changing_scores
    warning = views.small_home_warning(candidate)
              ^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'src.views' has no attribute 'small_home_warning'
_________ test_real_app_warns_in_detail_ranking_and_retained_shortlist _________
tests/test_small_home_warning.py:88: in test_real_app_warns_in_detail_ranking_and_retained_shortlist
    assert len(warnings) == 1
E   assert 0 == 1
E    +  where 0 = len([])
----------------------------- Captured stderr call -----------------------------
2026-11-29 13:40:49.559 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
2026-11-29 13:40:51.788 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
------------------------------ Captured log call -------------------------------
WARNING  streamlit.runtime.scriptrunner_utils.script_run_context:script_run_context.py:508 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
WARNING  streamlit.runtime.scriptrunner_utils.script_run_context:script_run_context.py:508 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
=========================== short test summary info ============================
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[1-8-affected0]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[8-4-affected1]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[2-3-affected2]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[0-5-affected3]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[4-5-affected4]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[5-5-affected5]
FAILED tests/test_small_home_warning.py::test_warning_identifies_each_small_quarter_and_boundary[8-12-affected6]
FAILED tests/test_small_home_warning.py::test_real_county_warning_reaches_charts_without_changing_scores
FAILED tests/test_small_home_warning.py::test_real_app_warns_in_detail_ranking_and_retained_shortlist
9 failed in 30.92s
```

**Complete first post-fix output (including the test-harness failure):**

```text
.......F.                                                                [100%]
=================================== FAILURES ===================================
_______ test_real_county_warning_reaches_charts_without_changing_scores ________
tests/test_small_home_warning.py:64: in test_real_county_warning_reaches_charts_without_changing_scores
    assert "{evidence_warning}" in deck.tooltip["html"]
                                   ^^^^^^^^^^^^
E   AttributeError: 'LocalDeck' object has no attribute 'tooltip'. Did you mean: '_tooltip'?
=========================== short test summary info ============================
FAILED tests/test_small_home_warning.py::test_real_county_warning_reaches_charts_without_changing_scores
1 failed, 8 passed in 9.38s
```

The test inspected a nonexistent public Pydeck `tooltip` attribute. It was corrected to inspect `to_html(as_string=True)`; the requirement to find the warning placeholder was preserved. No product outcome was relaxed.

**Complete output after correcting that harness inspection:**

```text
.........                                                                [100%]
9 passed in 10.65s
```

**Runtime publication and integrity checks:**

```text
Republished UI-only bundle: d5b19d7249e7fa2de8ca232ffb8ed08ef1c00b07a921103abe7547fb778c3ce9
Changed runtime files: app.py, src/views.py
Every data, metadata, source and quality artifact is byte-for-byte unchanged.
Verified counties: 3223 ; reference: 2792
```

Command:

```text
.venv/bin/python -m src.deployment --config config.yaml --verify
```

Complete output:

```text
Verified 3,223 counties; reference 2,792
```

`git diff --check` returned no output and exit 0.

**Broader check, including its limitations:**

```text
.venv/bin/python -m pytest -q --tb=short
```

The complete changed-checkout output follows. The suite is not fully passing: its private-preparation checks require data that this fresh portable checkout does not contain. Those failures were not removed or marked as passing.

<details>
<summary>Complete full-suite output</summary>

```text
EEEEEEEEEE.EE........................................FF................. [ 52%]
.....................................F.F..F.......FFF.............       [100%]
==================================== ERRORS ====================================
__________ ERROR at setup of test_only_public_runtime_files_required ___________
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
_____ ERROR at setup of test_rejects_corrupt_or_stale_publications[table] ______
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
____ ERROR at setup of test_rejects_corrupt_or_stale_publications[geometry] ____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
____ ERROR at setup of test_rejects_corrupt_or_stale_publications[quality] _____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
____ ERROR at setup of test_rejects_corrupt_or_stale_publications[manifest] ____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
_____ ERROR at setup of test_rejects_corrupt_or_stale_publications[config] _____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
______ ERROR at setup of test_rejects_corrupt_or_stale_publications[code] ______
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
__ ERROR at setup of test_rejects_corrupt_or_stale_publications[dependencies] __
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
____ ERROR at setup of test_rejects_corrupt_or_stale_publications[missing] _____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
____ ERROR at setup of test_rejects_corrupt_or_stale_publications[pointer] _____
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
__________________ ERROR at setup of test_clean_copy_apptest ___________________
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
_________ ERROR at setup of test_manifest_checked_before_json_parsing __________
tests/test_deployment.py:21: in shipped
    build(ROOT/'config.yaml', tmp_path/'deployment')
src/deployment.py:100: in build
    bundle = load_prepared_bundle(config_path)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
=================================== FAILURES ===================================
__________________ test_real_shortlist_and_full_csv_roundtrip __________________
tests/test_piece10.py:17: in test_real_shortlist_and_full_csv_roundtrip
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/screening/current.json'
____________________ test_runtime_compatible_and_stale_code ____________________
tests/test_piece11.py:10: in test_runtime_compatible_and_stale_code
    bundle=load_prepared_bundle(Path('config.yaml'))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/runtime.py:49: in load_prepared_bundle
    runs={stage:current(config,config_path,stage) for stage in ('pbj','normalized','measures','screening')}
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/pbj/current.json'
_______________________________ test_real_piece4 _______________________________
tests/test_piece4.py:27: in test_real_piece4
    run=current(cfg,Path('config.yaml'),'normalized')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/normalized/current.json'
______________________________ test_real_measures ______________________________
tests/test_piece5.py:40: in test_real_measures
    run=current(load_config('config.yaml'),Path('config.yaml'),'measures')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/measures/current.json'
____________________________ test_real_fixed_scores ____________________________
tests/test_piece6.py:31: in test_real_fixed_scores
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/screening/current.json'
____________________ test_real_filtering_keeps_scores_fixed ____________________
tests/test_piece7.py:47: in test_real_filtering_keeps_scores_fixed
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/screening/current.json'
_____________ test_real_linked_ids_styles_events_and_multipolygons _____________
tests/test_piece8.py:11: in test_real_linked_ids_styles_events_and_multipolygons
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/screening/current.json'
__________________ test_real_detail_reconciles_saved_evidence __________________
tests/test_piece9.py:12: in test_real_detail_reconciles_saved_evidence
    run=current(load_config('config.yaml'),Path('config.yaml'),'screening')
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
src/artifacts.py:20: in current
    return root/json.loads((root/'current.json').read_text())['run']
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1027: in read_text
    with self.open(mode='r', encoding=encoding, errors=errors) as f:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
../../.local/share/uv/python/cpython-3.12.14-macos-aarch64-none/lib/python3.12/pathlib.py:1013: in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   FileNotFoundError: [Errno 2] No such file or directory: '/Users/lorraine/dso576/dso576-pbj-staffing-project-lorraine-warning/data/processed/full/screening/current.json'
=========================== short test summary info ============================
FAILED tests/test_piece10.py::test_real_shortlist_and_full_csv_roundtrip - Fi...
FAILED tests/test_piece11.py::test_runtime_compatible_and_stale_code - FileNo...
FAILED tests/test_piece4.py::test_real_piece4 - FileNotFoundError: [Errno 2] ...
FAILED tests/test_piece5.py::test_real_measures - FileNotFoundError: [Errno 2...
FAILED tests/test_piece6.py::test_real_fixed_scores - FileNotFoundError: [Err...
FAILED tests/test_piece7.py::test_real_filtering_keeps_scores_fixed - FileNot...
FAILED tests/test_piece8.py::test_real_linked_ids_styles_events_and_multipolygons
FAILED tests/test_piece9.py::test_real_detail_reconciles_saved_evidence - Fil...
ERROR tests/test_deployment.py::test_only_public_runtime_files_required - Fil...
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[table]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[geometry]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[quality]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[manifest]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[config]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[code]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[dependencies]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[missing]
ERROR tests/test_deployment.py::test_rejects_corrupt_or_stale_publications[pointer]
ERROR tests/test_deployment.py::test_clean_copy_apptest - FileNotFoundError: ...
ERROR tests/test_deployment.py::test_manifest_checked_before_json_parsing - F...
8 failed, 118 passed, 12 errors in 21.33s
```

</details>

For comparison, the unchanged implementation was run with the same locked environment in a temporary extracted checkout. The comparison output below is complete; it reports the summaries of both suites and a comparison of their failed/error test IDs. The baseline's extra Git-ignore failure is caused by that temporary environment's symlink, as recorded in entry 7.

```text
Baseline: 9 failed, 108 passed, 12 errors in 12.58s
Changed: 8 failed, 118 passed, 12 errors in 21.33s
Every failed/error test ID in the changed checkout also fails/errors on unchanged baseline.
Baseline has one additional harness failure: Git check-ignore rejects the temporary .venv symlink.
```

**How to try the changed behavior:** Open the local app from the implementation checkout with `.venv/bin/python -m streamlit run app.py`. Set minimum reporting homes to one, select Greene County, MS (28041), and inspect the warning next to its score, its ranked row and its chart tooltips. Add it to the shortlist, then raise the minimum to five: the retained shortlist should still identify its limited reporting-home evidence. These are reproduction steps, not a claim that Lorraine performed them.

**Not checked:** Live deployment, actual browser clicks/layout, Lorraine's own manual review, teammate ownership of this feedback point, full raw-data preparation, and the other final-product requirements. No claim of a new contract-hours-sum test is made; that is a separate feedback requirement. No commit or push was made.

## Part B: judgments and reasons

**Agent-authored, at Lorraine's explicit request (A2, entry 4).** Lorraine supplied the feedback and authorized the agent to make the implementation judgments and draft this explanation. The agent selected the problem, wrote the tests and code, and assembled the evidence. The record does not establish an independent student choice, correction or rejection beyond that authorization.

The agent selected the small-home warning because it affects how an account manager interprets a county's score when deciding where to spend research and outreach time. Greene County's displayed score of 97.4 alongside two reporting homes in each quarter demonstrates the issue: a strong relative rank does not tell the user how broadly the underlying staffing activity is distributed. The appropriate next step is to inspect the contributing facilities before prioritizing outreach, rather than interpreting the score as representative evidence of a large market (entry 5; A1).

The implementation keeps the score and its evidence visible and adds a warning. Hiding the score would prevent the same comparison for a small county; making the filter impossible to lower would prevent the user from investigating that county at all. A warning preserves that investigation while explaining what limits the result. It does not claim the calculation is wrong or that a small county cannot be worth contacting. This is the approach the agent announced before implementation (entry 4), shown in A3 by the added `st.warning` beside the existing score rather than a replacement score or a new exclusion rule.

The warning checks both quarters separately. The score's persistent-demand input uses the lower quarterly HPRD, so a small reporter count in either quarter can matter. Checking only the current quarter, or averaging the two counts, could conceal limited evidence in the other quarter. Five was retained as a caution boundary because it is already the app's default minimum, not because this work established a statistical reliability cutoff. The wording explicitly says so; the boundary tests check that four warns and five does not (entries 4 and 6; A3, `small_home_warning`; A4). Passing that boundary does not establish complete or representative county coverage.

The warning follows the county's evidence rather than the active filter. Lowering the filter makes a county available for inspection; it does not increase the number of reporting facilities. Raising the filter after shortlisting also does not improve that evidence. That is why the same rule supplies the detail panel, ranking, chart tooltips and retained shortlist. A sidebar-only warning can disappear while the shortlisted score remains. The real-data AppTest exercises precisely that retained-shortlist sequence and verifies that the score stays equal to its original value (entry 6; A3; A4).

The agent used a failing app test and a real prepared county as evidence rather than relying only on a helper returning a string. The original app produced no county-specific warning; the corrected regression passes. The intermediate Pydeck test-harness error is retained so the record does not present the work as an uninterrupted successful run. The deployment publication was explicitly refreshed because the app checks its code hashes, with all prepared artifact bytes preserved. Finally, the broader suite's missing-private-data failures remain visible. This supports a limited conclusion: the local warning behavior is implemented and checked, while full preparation checks, live browser acceptance and deployment are still unverified (entries 5–7; A4).
