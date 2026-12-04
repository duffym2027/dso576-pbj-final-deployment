"""Versioned public interfaces. No ingestion, aggregation, ranking or UI implementation.

Arrow strings preserve identifiers. Geometry is a JSON-encoded GeoJSON Geometry
in Parquet, nullable for valid counties without geometry. Actual geographic and
CMS provider-code membership is checked by future source adapters, not guessed
from identifier syntax here. Empty tables remain typed and valid.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
from typing import Literal, Mapping, Protocol

import pyarrow as pa
from pydantic import Field, model_validator

from .config import AppConfig, Mode, Model, QUARTERS, STATES, Quarter

SCHEMA_VERSION = "2"
METRIC_VERSION = "1"
SOCs = {"rn": "29-1141", "lpn": "29-2061", "cna": "31-1131"}
GEOGRAPHY_STATUSES = frozenset({"mapped", "geometry_unmatched", "area_unmatched", "labor_unavailable", "source_geography_unresolved"})
# Invalid codes belong in the rejection ledger, not normalized county rows.
REJECTION_STAGES = ("identity", "date", "geography", "census", "contract_hours")
COVERAGE_DEFINITION = "valid_days / observed_days; null when observed_days=0; not calendar/population completeness"
COUNTY_UNIVERSE = "union of valid recorded PBJ county IDs and in-scope geometry IDs; left joins retain missingness"
REFERENCE_POPULATION = "valid geography/mapping, both quarterly rates and all six employment/density estimates; before user filters"
EMPTY_REFERENCE = "reference_n=0; percentiles/score=null; status=no_reference_population"
S = pa.string()
F = pa.float64()
I = pa.int64()
B = pa.bool_()
L = pa.list_(S)


def field(name, dtype, nullable=False):
    return pa.field(name, dtype, nullable=nullable)


COVERAGE_FIELDS = [field(n, I) for n in ("observed_days", "valid_days", "excluded_days")] + [field("coverage", F, True)]
PROVIDER_COUNTS = [field(n, I) for n in ("reporting_homes", "observed_providers", "zero_valid_providers")]
MOVE_FIELDS = [field("moved_within_quarter", B), field("moved_across_quarters", B)]


@dataclass(frozen=True)
class TableContract:
    schema: pa.Schema
    key: tuple[str, ...]


TABLES = {
    "pbj_daily": TableContract(pa.schema([
        field("provider_id", S), field("work_date", pa.date32()), field("county_fips", S),
        field("state", S), field("quarter", S), *[field(n, F) for n in ("census", "rn_ctr", "lpn_ctr", "cna_ctr")],
    ]), ("provider_id", "work_date")),
    "facility_quarter": TableContract(pa.schema([
        field("provider_id", S), field("county_fips", S), field("quarter", S),
        field("resident_days", F, True), field("contract_hours", F, True),
        *COVERAGE_FIELDS, *MOVE_FIELDS, field("quality_flags", L),
        field("facility_name", S, True), field("facility_city", S, True), field("identity_status", S, True),
    ]), ("provider_id", "county_fips", "quarter")),
    "labor": TableContract(pa.schema([
        field("area_id", S), field("soc", S), field("labor_year", I), field("area_name", S),
        *[field(n, F, True) for n in ("employment", "jobs_per_1000", "median_hourly_wage")],
        field("status", S), *[field(n+"_status", S) for n in ("employment", "jobs_per_1000", "median_hourly_wage")],
    ]), ("area_id", "soc", "labor_year")),
    "county_area": TableContract(pa.schema([
        field("county_fips", S), field("labor_year", I), field("area_id", S, True), field("mapping_status", S),
    ]), ("county_fips", "labor_year")),
    "counties": TableContract(pa.schema([
        field("county_fips", S), field("county_name", S, True), field("state", S),
        field("geometry", S, True), field("geometry_status", S), field("geometry_year", I),
    ]), ("county_fips",)),
    "county_quarter": TableContract(pa.schema([
        field("county_fips", S), field("quarter", S), field("contract_hours", F, True),
        field("resident_days", F, True), field("hprd", F, True), *PROVIDER_COUNTS,
        *COVERAGE_FIELDS, field("quality_flags", L),
    ]), ("county_fips", "quarter")),
}

screening_fields = [field("county_fips", S), field("county_name", S, True), field("state", S)]
for q in QUARTERS:
    screening_fields += [field(f"{f.name}_{q}", f.type, f.nullable) for f in [
        field("hprd", F, True), field("contract_hours", F, True), field("resident_days", F, True),
        *PROVIDER_COUNTS, *COVERAGE_FIELDS,
    ]]
screening_fields += [field(n, F, True) for n in ("delta", "persistent_demand", "supply_density", "area_employment", "demand_percentile", "supply_percentile", "score")]
for occupation in SOCs:
    for measure in ("employment", "jobs_per_1000", "median_hourly_wage"):
        screening_fields += [field(f"{occupation}_{measure}", F, True), field(f"{occupation}_{measure}_status", S)]
    screening_fields += [field(f"{occupation}_status", S)]
screening_fields += [field("area_id", S, True), field("area_name", S, True), field("labor_year", I),
                     field("reference_n", I), field("score_status", S), field("geography_status", S), field("quality_flags", L)]
TABLES["screening"] = TableContract(pa.schema(screening_fields), ("county_fips",))

# Stable export contract: intentionally includes extra audit counters/flags, not just headline metrics.
EXPORT_SCHEMA = pa.schema(screening_fields + [field('contract_status_'+q,S) for q in QUARTERS] + [field("current_filter_eligible", B), field("exclusion_reasons", L),
    field("active_states", L), field("demand_min", F), field("min_homes", I), field("mode", S),
    field("source_manifest_hash", S), field("exported_at_utc", pa.timestamp("us", tz="UTC"))])
EXPORT_COLUMNS = tuple(EXPORT_SCHEMA.names)
CSV_LIST_ENCODING = "JSON array in UTF-8 CSV cell; nulls empty; IDs imported explicitly as text"


def validate_table(name: str, table: pa.Table) -> None:
    """Check normalized boundary schema/keys, not raw source membership or business calculations.

    Small aggregate/fixture validator; full daily ingestion must perform equivalent
    checks in DuckDB rather than materializing national data as Python rows.
    """
    contract = TABLES[name]
    if not table.schema.equals(contract.schema, check_metadata=False):
        raise ValueError(f"{name}: schema/types/nullability must match the versioned contract")
    for f in contract.schema:
        if not f.nullable and table[f.name].null_count:
            raise ValueError(f"{name}.{f.name}: null is not permitted")
    seen = set()
    for row in table.to_pylist():
        key = tuple(row[k] for k in contract.key)
        if any(isinstance(v, str) and not v.strip() for v in key):
            raise ValueError(f"{name}: blank key")
        if key in seen:
            raise ValueError(f"{name}: duplicate key {key}")
        seen.add(key)
        for column, value in row.items():
            if value is None:
                continue
            if column == "county_fips" and not re.fullmatch(r"[0-9]{5}", value):
                raise ValueError("county_fips must be five-digit text; source membership is a separate check")
            if column == "provider_id" and (len(value) != 6 or value.strip() != value):
                raise ValueError("provider_id must preserve the six-character CMS identifier")
            if column == "state" and value not in STATES:
                raise ValueError("state outside source scope")
            if column == "quarter" and value not in QUARTERS:
                raise ValueError("unsupported quarter")
            if column in ("labor_year", "geometry_year") and value != 2025:
                raise ValueError("wrong source vintage")
            if column == "soc" and value not in SOCs.values():
                raise ValueError("unsupported SOC")
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError(f"{column}: use null/status for unavailable values, never NaN/inf")
            if isinstance(value, (int, float)) and not isinstance(value, bool) and not column.startswith("delta") and value < 0:
                raise ValueError(f"{column}: negative normalized value")
            if ("percentile" in column or column == "score") and not 0 <= value <= 100:
                raise ValueError(f"{column}: outside 0–100")
            if column == "geometry":
                geometry = json.loads(value)
                if geometry.get("type") not in ("Polygon", "MultiPolygon") or not geometry.get("coordinates"):
                    raise ValueError("geometry must be a nonempty GeoJSON Polygon/MultiPolygon")
        if name == "screening" and row["reference_n"] == 0:
            if any(row[k] is not None for k in ("demand_percentile", "supply_percentile", "score")) or row["score_status"] != "no_reference_population":
                raise ValueError("empty reference requires null percentiles/score and no_reference_population status")
        if name == "counties" and row["geometry_status"] not in {"mapped", "geometry_unmatched", "source_geography_unresolved"}:
            raise ValueError("unknown geometry status")
        if name == "county_area" and row["mapping_status"] not in {"mapped", "area_unmatched", "source_geography_unresolved"}:
            raise ValueError("unknown area mapping status")
        if name == "screening" and row["geography_status"] not in GEOGRAPHY_STATUSES:
            raise ValueError("unknown geography status")
        if name == "pbj_daily":
            if row["census"] <= 0:
                raise ValueError("normalized daily census must be positive")
            if row["work_date"].year != int(row["quarter"][2:6]) or row["work_date"].month not in (1, 2, 3):
                raise ValueError("work_date outside declared quarter")
        if "observed_days" in row:
            u, v = row["observed_days"], row["valid_days"]
            if v > u or row["excluded_days"] != u-v:
                raise ValueError("coverage counters do not reconcile")
            expected = v/u if u else None
            if (expected is None and row["coverage"] is not None) or (expected is not None and (row["coverage"] is None or not math.isclose(row["coverage"], expected))):
                raise ValueError("coverage must be V/U or null for U=0")


class UIState(Model):
    states: frozenset[str]
    demand_min: float = Field(default=0.0, ge=0, strict=True)
    min_homes: int = Field(default=5, ge=1, strict=True)
    selected_county: str | None = Field(default=None, pattern=r"^[0-9]{5}$")
    shortlist: frozenset[str] = frozenset()

    @model_validator(mode="after")
    def identifiers(self):
        if not self.states <= STATES or any(not re.fullmatch(r"[0-9]{5}", x) for x in self.shortlist):
            raise ValueError("invalid state or shortlist identifier")
        return self


class Action(Model):
    kind: Literal["select", "set_filters", "reset", "add", "remove", "clear"]
    county_fips: str | None = Field(default=None, pattern=r"^[0-9]{5}$")
    states: frozenset[str] | None = None
    demand_min: float | None = Field(default=None, ge=0, strict=True)
    min_homes: int | None = Field(default=None, ge=1, strict=True)

    @model_validator(mode="after")
    def required_payload(self):
        if self.kind in {"add", "remove"} and self.county_fips is None:
            raise ValueError("add/remove requires county_fips")
        if self.states is not None and not self.states <= STATES:
            raise ValueError("unknown filter state")
        return self


class RunMetadata(Model):
    schema_version: Literal["2"] = SCHEMA_VERSION
    metric_version: Literal["1"] = METRIC_VERSION
    code_version: str = Field(min_length=1)
    mode: Mode
    quarters: tuple[Quarter, Quarter]
    labor_year: Literal[2025]
    geometry_year: Literal[2025]
    source_manifest_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    config_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    artifact_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    geometry_hash: str = Field(pattern=r"^[0-9a-f]{64}$")
    reference_n: int = Field(ge=0, strict=True)
    completed_at_utc: datetime
    complete: Literal[True] = True

    @model_validator(mode="after")
    def complete_run(self):
        if self.quarters != QUARTERS or self.completed_at_utc.utcoffset() != timezone.utc.utcoffset(None):
            raise ValueError("run must have exact quarters and UTC completion timestamp")
        return self


class SourceRecord(Model):
    source_id: str = Field(min_length=1)
    path: Path
    url: str
    retrieved_at_utc: datetime
    version: str
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    encoding: str | None
    column_mapping: dict[str, str]


@dataclass(frozen=True)
class PreparedArtifacts:
    tables: Mapping[str, Path]
    source_manifest: Path
    quality_report: Path
    run_manifest: Path


@dataclass(frozen=True)
class MetricResult:
    screening: pa.Table
    facility_evidence: pa.Table
    metadata: RunMetadata


@dataclass(frozen=True)
class ControlResult:
    state: UIState
    eligible_ids: frozenset[str]
    exclusion_reasons: Mapping[str, tuple[str, ...]]


@dataclass(frozen=True)
class ExportResult:
    shortlist: pa.Table
    csv_bytes: bytes | None
    metadata_json_bytes: bytes | None


# These Protocols describe future modules; they do not implement their behavior.
class DataPreparer(Protocol):
    def __call__(self, config: AppConfig, sources: tuple[SourceRecord, ...]) -> PreparedArtifacts: ...


class MetricsBuilder(Protocol):
    def __call__(self, artifacts: PreparedArtifacts, config: AppConfig) -> MetricResult: ...


class ControlResolver(Protocol):
    def __call__(self, screening: pa.Table, state: UIState, action: Action) -> ControlResult: ...


class ViewRenderer(Protocol):
    def __call__(self, screening: pa.Table, counties: pa.Table, controls: ControlResult, facility_evidence: pa.Table, metadata: RunMetadata) -> tuple[Action, ...]: ...


class ShortlistExporter(Protocol):
    def __call__(self, state: UIState, action: Action, screening: pa.Table, controls: ControlResult, metadata: RunMetadata, exported_at_utc: datetime) -> ExportResult: ...
