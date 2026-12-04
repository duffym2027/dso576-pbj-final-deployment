"""Hand-calculated checks of persistent demand and county screening scores."""
from math import sqrt

import pytest

from src.scoring import screening_rows


def screening_input(cases):
    """Build county, quarter, area, and labor rows from explicit small cases."""
    counties, quarters, areas, labor = [], [], [], []
    for index, (fips, prior, current, densities) in enumerate(cases):
        area_id = str(12341 + index)
        counties.append(dict(
            county_fips=fips, county_name=f"County {fips}",
            state="AL", geometry_status="mapped",
        ))
        areas.append(dict(
            county_fips=fips, area_id=area_id, mapping_status="mapped",
        ))
        for period, rate in (("CY2025Q1", prior), ("CY2026Q1", current)):
            quarters.append(dict(
                county_fips=fips, quarter=period, hprd=rate,
                contract_hours=rate * 100, resident_days=100.,
                reporting_homes=1, observed_providers=1,
                zero_valid_providers=0, observed_days=1, valid_days=1,
                excluded_days=0, coverage=1., quality_flags=[],
            ))
        for soc, density in zip(("29-1141", "29-2061", "31-1131"), densities):
            labor.append(dict(
                area_id=area_id, soc=soc, area_name=f"Area {area_id}",
                employment=10., jobs_per_1000=density,
                median_hourly_wage=25., status="available",
                employment_status="available", jobs_per_1000_status="available",
                median_hourly_wage_status="available",
            ))
    return counties, quarters, areas, labor


def test_persistent_demand_uses_lower_unequal_quarter():
    for prior, current in ((0.25, 0.75), (0.75, 0.25)):
        inputs = screening_input([("01001", prior, current, (1., 1., 1.))])
        rows = screening_rows(*inputs)
        by_fips = {row["county_fips"]: row for row in rows}
        assert by_fips["01001"]["persistent_demand"] == pytest.approx(
            0.25, rel=1e-12, abs=1e-12
        )


def test_four_county_supply_percentiles_and_scores():
    inputs = screening_input([
        ("01001", 0.10, 0.10, (1., 1., 1.)),
        ("01003", 0.20, 0.20, (2., 5., 5.)),
        ("01005", 0.30, 0.30, (3., 1., 2.)),
        ("01007", 0.40, 0.40, (4., 2., 3.)),
    ])
    # Expected values are the independent four-county hand calculation.
    # FIPS: (supply total, demand percentile, supply percentile, score).
    expected = {
        "01001": (3., 0., 0., 0.),
        "01003": (12., 100 / 3, 100., 100 / sqrt(3)),
        "01005": (6., 200 / 3, 100 / 3, 100 * sqrt(2) / 3),
        "01007": (9., 100., 200 / 3, 100 * sqrt(2 / 3)),
    }
    rows = screening_rows(*inputs)
    by_fips = {row["county_fips"]: row for row in rows}
    assert len(rows) == 4
    assert set(by_fips) == set(expected)
    for fips, (supply, demand_pct, supply_pct, score) in expected.items():
        row = by_fips[fips]
        assert row["supply_density"] == pytest.approx(supply, rel=1e-12, abs=1e-12)
        assert row["area_employment"] == pytest.approx(30., rel=1e-12, abs=1e-12)
        assert row["reference_n"] == 4
        assert row["score_status"] == "available"
        assert row["demand_percentile"] == pytest.approx(demand_pct, rel=1e-12, abs=1e-12)
        assert row["supply_percentile"] == pytest.approx(supply_pct, rel=1e-12, abs=1e-12)
        assert row["score"] == pytest.approx(score, rel=1e-12, abs=1e-12)


def test_rank_order_uses_score_then_current_rate_then_fips():
    from src.scoring import ranked
    rows=[dict(county_fips=f,score=s,hprd_CY2026Q1=h) for f,s,h in
          [('01007',50.,.3),('01005',90.,.1),('01003',50.,.4),('01001',50.,.4)]]
    assert [r['county_fips'] for r in ranked(rows)]==['01005','01001','01003','01007']


def test_displayed_scores_are_not_recomputed_for_filtered_subset():
    from src.views import eligible_rows
    rows=[dict(county_fips=f,score=s,hprd_CY2026Q1=h) for f,s,h in
          [('01001',11.,.3),('01003',78.,.4),('06055',49.,.5)]]
    shown=eligible_rows(rows,frozenset({'01001','01003'}))
    assert [(r['county_fips'],r['score']) for r in shown]==[('01003',78.),('01001',11.)]


def test_buyers_exclude_zero_and_unavailable_and_share_uses_county_hours():
    from src.views import buyer_summary
    facilities=[{'quarter':'CY2026Q1','contract_hours':v} for v in (30.,10.,0.,None)]
    facilities.append({'quarter':'CY2025Q1','contract_hours':100.})
    assert buyer_summary(facilities,'CY2026Q1',40.)=={'Quarter':'CY2026Q1','Homes buying contract hours':2,'Largest buyer share (%)':75.}
    assert buyer_summary(facilities,'CY2027Q1',None)=={'Quarter':'CY2027Q1','Homes buying contract hours':0,'Largest buyer share (%)':None}
