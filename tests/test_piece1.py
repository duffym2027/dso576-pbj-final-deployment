from datetime import date, datetime, timezone
import importlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys

import pyarrow as pa
import pydeck as pdk
import pytest
import streamlit as st
import yaml
from pydantic import ValidationError

from src.config import AppConfig, load_config
from src.contracts import (Action, EXPORT_COLUMNS, RunMetadata, TABLES, UIState, validate_table)

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def daily_row():
    return dict(provider_id="015009", work_date=date(2025, 1, 1), county_fips="01001", state="AL", quarter="CY2025Q1", census=10.0, rn_ctr=0.0, lpn_ctr=2.0, cna_ctr=1.0)


def make_table(name, rows):
    return pa.Table.from_pylist(rows, schema=TABLES[name].schema)


def fixture_row(name):
    row = {}
    for f in TABLES[name].schema:
        if f.nullable:
            row[f.name] = None
        elif pa.types.is_string(f.type):
            row[f.name] = "available"
        elif pa.types.is_integer(f.type):
            row[f.name] = 0
        elif pa.types.is_floating(f.type):
            row[f.name] = 0.0
        elif pa.types.is_boolean(f.type):
            row[f.name] = False
        elif pa.types.is_date(f.type):
            row[f.name] = date(2025, 1, 1)
        else:
            row[f.name] = []
    for k,v in dict(provider_id="015009", county_fips="01001", state="AL", quarter="CY2025Q1", soc="29-1141", labor_year=2025, geometry_year=2025, census=10.0).items():
        if k in row: row[k] = v
    if name == "screening":
        row["score_status"] = "no_reference_population"
        row["geography_status"] = "mapped"
    if name == "counties": row["geometry_status"] = "geometry_unmatched"
    if name == "county_area": row["mapping_status"] = "area_unmatched"
    return row


@pytest.mark.parametrize("name", TABLES)
def test_each_table_accepts_typed_fixture_and_empty_table(name):
    table = make_table(name, [fixture_row(name)])
    validate_table(name, table)
    validate_table(name, make_table(name, []))
    if "provider_id" in table.column_names:
        assert table["provider_id"][0].as_py() == "015009"
    if "county_fips" in table.column_names:
        assert table["county_fips"][0].as_py() == "01001"


@pytest.mark.parametrize("name", TABLES)
def test_every_table_rejects_duplicate_key(name):
    row = fixture_row(name)
    with pytest.raises(ValueError, match="duplicate key"):
        validate_table(name, make_table(name, [row, row]))


@pytest.mark.parametrize("column,value", [("county_fips", "1001"), ("provider_id", "15009"), ("state", "ZZ"), ("quarter", "CY2024Q1"), ("rn_ctr", float("inf")), ("census", 0.0), ("rn_ctr", -1.0), ("work_date", date(2025,4,1))])
def test_bad_daily_values_fail(daily_row, column, value):
    daily_row[column] = value
    with pytest.raises(ValueError):
        validate_table("pbj_daily", make_table("pbj_daily", [daily_row]))


def test_wrong_identifier_type_and_null_fail(daily_row):
    good = make_table("pbj_daily", [daily_row])
    index = good.schema.get_field_index("county_fips")
    wrong = good.set_column(index, pa.field("county_fips", pa.int64(), nullable=False), pa.array([1001]))
    with pytest.raises(ValueError, match="schema"):
        validate_table("pbj_daily", wrong)
    daily_row["provider_id"] = None
    with pytest.raises(ValueError, match="null"):
        validate_table("pbj_daily", make_table("pbj_daily", [daily_row]))


def test_suppressed_and_unmapped_values_are_null_not_zero():
    labor = fixture_row("labor")
    labor.update(employment=None, employment_status="**", median_hourly_wage=None, median_hourly_wage_status="*", status="partial")
    validate_table("labor", make_table("labor", [labor]))
    assert make_table("labor", [labor])["employment"][0].as_py() is None
    county = fixture_row("county_area")
    county.update(area_id=None, mapping_status="area_unmatched")
    validate_table("county_area", make_table("county_area", [county]))


def test_coverage_boundary_reconciliation():
    row = fixture_row("facility_quarter")
    row.update(observed_days=10, valid_days=8, excluded_days=2, coverage=.8)
    validate_table("facility_quarter", make_table("facility_quarter", [row]))
    row["coverage"] = 1.0
    with pytest.raises(ValueError, match="coverage"):
        validate_table("facility_quarter", make_table("facility_quarter", [row]))
    row.update(observed_days=0,valid_days=0,excluded_days=0,coverage=None)
    validate_table("facility_quarter", make_table("facility_quarter", [row]))


def test_fixed_config_and_relative_paths():
    cfg = load_config(ROOT / "config.yaml")
    assert cfg.quarters == ("CY2025Q1", "CY2026Q1")
    assert cfg.storage.duckdb_memory_gb == 2
    assert cfg.screening.min_homes == 5 and cfg.screening.demand_min == 0
    assert cfg.pbj.full[0].encoding == "cp1252" and cfg.pbj.sample[0].encoding == "utf-8"
    assert len(cfg.scope) == 52
    assert cfg.resolve_path(cfg.storage.raw, ROOT/"config.yaml") == ROOT/"data/raw"


@pytest.mark.parametrize("change", ["year", "quarter", "encoding", "memory", "threshold", "scope", "unknown"])
def test_invalid_config_is_rejected(change):
    d = yaml.safe_load((ROOT/"config.yaml").read_text())
    if change == "year": d["labor_year"] = 2024
    elif change == "quarter": d["pbj"]["full"][0]["quarter"] = "CY2026Q1"
    elif change == "encoding": d["pbj"]["full"][0]["encoding"] = "utf-8"
    elif change == "memory": d["storage"]["duckdb_memory_gb"] = float("inf")
    elif change == "threshold": d["screening"]["min_homes"] = 2.5
    elif change == "scope": d["scope"].remove("PR")
    else: d["supabase"] = "unexpected"
    with pytest.raises(ValidationError): AppConfig.model_validate(d)


def test_state_action_and_metadata_boundaries():
    state = UIState(states={"AL"}, shortlist={"01001"})
    assert state.min_homes == 5 and state.selected_county is None
    with pytest.raises(ValidationError): UIState(states={"AL"}, min_homes=1.2)
    with pytest.raises(ValidationError): UIState(states={"AL"}, demand_min=float("nan"))
    with pytest.raises(ValidationError): Action(kind="add")
    meta = RunMetadata(code_version="fixture", mode="sample", quarters=("CY2025Q1","CY2026Q1"), labor_year=2025, geometry_year=2025, source_manifest_hash="a"*64, config_hash="b"*64, artifact_hash="c"*64, geometry_hash="d"*64, reference_n=0, completed_at_utc=datetime.now(timezone.utc))
    assert meta.reference_n == 0
    with pytest.raises(ValidationError): RunMetadata.model_validate({**meta.model_dump(), "completed_at_utc":datetime(2025,1,1)})


def test_export_contract_contains_periods_statuses_and_provenance():
    assert len(EXPORT_COLUMNS) == len(set(EXPORT_COLUMNS))
    required = {"county_fips", "score", "demand_percentile", "supply_percentile", "current_filter_eligible", "exclusion_reasons", "active_states", "demand_min", "min_homes", "mode", "source_manifest_hash", "reference_n", "exported_at_utc"}
    for q in ("CY2025Q1", "CY2026Q1"):
        required |= {f"{x}_{q}" for x in ("hprd", "contract_hours", "resident_days", "reporting_homes", "valid_days", "observed_days", "coverage")}
    for soc in ("rn", "lpn", "cna"):
        required |= {f"{soc}_{x}" for x in ("employment", "jobs_per_1000", "median_hourly_wage", "status", "employment_status", "median_hourly_wage_status")}
    assert required <= set(EXPORT_COLUMNS)


def test_local_environment_and_all_declared_dependencies_import():
    expected=Path(os.environ.get('UV_PROJECT_ENVIRONMENT',str(ROOT/'.venv')))
    if not expected.is_absolute():
        expected=ROOT/expected
    assert Path(sys.prefix).resolve()==expected.resolve()
    assert Path(sys.prefix).resolve()!=(ROOT.parent/'.venv').resolve()
    for module in ("duckdb","pyarrow","pandas","streamlit","plotly","pydeck","openpyxl","geopandas","pyogrio","shapely","pyproj","yaml","pydantic"):
        importlib.import_module(module)


def test_map_api_and_geojson_serialization_without_browser():
    signature = inspect.signature(st.pydeck_chart)
    assert {"on_select", "selection_mode", "key"} <= set(signature.parameters)
    geometry = {"type":"Polygon", "coordinates":[[[0,0],[1,0],[1,1],[0,0]]]}
    geojson = {"type":"FeatureCollection", "features":[{"type":"Feature","geometry":geometry,"properties":{"county_fips":"01001"}}]}
    layer = pdk.Layer("GeoJsonLayer", geojson, id="eligible-counties", pickable=True)
    deck = pdk.Deck(layers=[layer], map_provider=None)
    payload = json.loads(deck.to_json())
    assert payload["layers"][0]["pickable"] is True
    assert payload["layers"][0]["id"] == "eligible-counties"
    assert payload["layers"][0]["data"]["features"][0]["properties"]["county_fips"] == "01001"
    assert payload.get("mapProvider") is None


def test_generated_data_secrets_and_environment_are_ignored():
    paths = [".venv/probe", "data/raw/probe.csv", "data/processed/probe.parquet", "data/spill/probe", ".env", ".streamlit/secrets.toml", ".pytest_cache/probe", "data/source_manifest.json", "data/quality_report.json"]
    # A source ZIP has no Git metadata. Check the committed declarations directly,
    # so this packaging check remains meaningful on the professor's clean unzip.
    declarations=set((ROOT/'.gitignore').read_text(encoding='utf-8').splitlines())
    required={'.venv/','data/raw/','data/processed/','data/spill/','.env','.streamlit/secrets.toml',
              '.pytest_cache/','data/source_manifest.json','data/quality_report.json'}
    assert required<=declarations


def test_empty_reference_rejects_invented_score():
    row = fixture_row("screening")
    validate_table("screening", make_table("screening", [row]))
    row["score"] = 0.0
    with pytest.raises(ValueError, match="empty reference"):
        validate_table("screening", make_table("screening", [row]))


def test_invalid_code_status_cannot_masquerade_as_valid_unmatched():
    row = fixture_row("county_area")
    row["mapping_status"] = "invalid_source_code"
    with pytest.raises(ValueError, match="mapping status"):
        validate_table("county_area", make_table("county_area", [row]))
