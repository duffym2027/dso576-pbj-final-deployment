"""Small-group warnings must follow county evidence, not the active filter."""
import json
from pathlib import Path

import pyarrow.parquet as pq
import pytest
from streamlit.testing.v1 import AppTest

from src import views
from src.contracts import Action
from src.controls import defaults, resolve
from src.deployment import publication

ROOT = Path(__file__).resolve().parents[1]


def shipped_rows():
    run, _ = publication(ROOT / "config.yaml")
    return pq.read_table(run / "screening.parquet").to_pylist()


@pytest.mark.parametrize("prior,current,affected", [
    (1, 8, ["CY2025Q1: 1"]),
    (8, 4, ["CY2026Q1: 4"]),
    (2, 3, ["CY2025Q1: 2", "CY2026Q1: 3"]),
    (0, 5, ["CY2025Q1: 0"]),
    (4, 5, ["CY2025Q1: 4"]),
    (5, 5, []),
    (8, 12, []),
])
def test_warning_identifies_each_small_quarter_and_boundary(prior, current, affected):
    row = dict(reporting_homes_CY2025Q1=prior, reporting_homes_CY2026Q1=current)
    before = row.copy()
    text = views.small_home_warning(row)
    assert row == before
    if not affected:
        assert text == ""
        return
    assert "Few reporting homes" in text
    assert "not a statistical confidence threshold" in text
    for fragment in affected:
        assert fragment in text
    for quarter, count in [("CY2025Q1", prior), ("CY2026Q1", current)]:
        if count >= 5:
            assert quarter not in text


def test_real_county_warning_reaches_charts_without_changing_scores():
    rows = shipped_rows()
    candidate = next(row for row in rows if row["score"] is not None
                     and 0 < row["reporting_homes_CY2025Q1"] < 5
                     and 0 < row["reporting_homes_CY2026Q1"] < 5)
    fips = candidate["county_fips"]
    controls = resolve(rows, defaults(rows), Action(kind="set_filters", min_homes=1))
    assert fips in controls.eligible_ids
    before = dict(candidate)
    warning = views.small_home_warning(candidate)
    run, _ = publication(ROOT / "config.yaml")
    counties = pq.read_table(run / "counties.parquet")
    deck = views.map_chart(rows, counties, controls.eligible_ids)
    features = [f for trace in deck.data for f in trace.geojson['features']]
    props = next(feature["properties"] for feature in features if feature["id"] == fips)
    assert props["evidence_warning"] == warning
    assert any(warning in text for trace in deck.data for text in trace.text)
    scatter = views.scatter_chart(rows, controls.eligible_ids)
    point = next(point for point in scatter.data[0].customdata if point[0] == fips)
    assert point[5] == warning
    assert "%{customdata[5]}" in scatter.data[0].hovertemplate
    assert candidate == before


def test_real_app_warns_in_detail_ranking_and_retained_shortlist():
    rows = shipped_rows()
    # Actual released evidence; no fabricated county or altered home count.
    candidate = next(row for row in rows if row["score"] is not None
                     and 0 < row["reporting_homes_CY2025Q1"] < 5
                     and 0 < row["reporting_homes_CY2026Q1"] < 5)
    fips = candidate["county_fips"]
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    assert not app.exception
    app.number_input(key="filter_homes").set_value(1).run()
    assert not app.exception
    state = resolve(rows, app.session_state["business"], Action(kind="select", county_fips=fips)).state
    app.session_state["business"] = state
    app.run()
    assert not app.exception
    warnings = [item.value for item in app.warning if "Few reporting homes" in item.value]
    assert len(warnings) == 1
    for quarter in ("CY2025Q1", "CY2026Q1"):
        assert f"{quarter}: {candidate['reporting_homes_' + quarter]}" in warnings[0]
    ranking = next(item.value for item in app.dataframe if "evidence_warning" in item.value.columns)
    ranked_row = ranking.set_index("county_fips").loc[fips]
    assert "Few reporting homes" in ranked_row.evidence_warning
    assert ranked_row.score == candidate["score"]
    assert any(f"Score {candidate['score']:.1f}" in item.value for item in app.markdown)
    next(button for button in app.button if button.label == "Add to shortlist").click().run()
    assert not app.exception
    # Raising the filter clears detail selection, but a retained shortlist must still warn.
    app.number_input(key="filter_homes").set_value(5).run()
    assert not app.exception
    assert app.session_state["business"].selected_county is None
    assert fips in app.session_state["business"].shortlist
    assert any("Few reporting homes" in item.value and fips in item.value for item in app.warning)
    app.number_input(key="filter_homes").set_value(1).run()
    large = next(row for row in rows if row["score"] is not None
                 and row["reporting_homes_CY2025Q1"] >= 5
                 and row["reporting_homes_CY2026Q1"] >= 5)
    app.session_state["business"] = resolve(rows, app.session_state["business"],
        Action(kind="select", county_fips=large["county_fips"])).state.model_copy(update={"shortlist": frozenset()})
    app.run()
    assert not app.exception
    assert not any("Few reporting homes" in item.value for item in app.warning)
