"""Read configuration only: no downloads, raw-data reads or directory creation."""
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

QUARTERS = ("CY2025Q1", "CY2026Q1")
STATES = frozenset("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR".split())
Quarter = Literal["CY2025Q1", "CY2026Q1"]
Mode = Literal["full", "sample"]


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, allow_inf_nan=False)


class PBJInput(Model):
    quarter: Quarter
    path: Path
    encoding: Literal["cp1252", "utf-8"]


class PBJInputs(Model):
    full: tuple[PBJInput, ...]
    sample: tuple[PBJInput, ...]

    @model_validator(mode="after")
    def exact_sources(self):
        for mode, encoding in (("full", "cp1252"), ("sample", "utf-8")):
            sources = getattr(self, mode)
            if tuple(s.quarter for s in sources) != QUARTERS:
                raise ValueError(f"{mode}: require each exact quarter once, in order")
            if any(s.encoding != encoding for s in sources):
                raise ValueError(f"{mode}: encoding must be {encoding}")
        return self


class AuxiliaryInput(Model):
    path: Path
    url: str = Field(pattern=r"^https://")


class AuxiliaryInputs(Model):
    labor: AuxiliaryInput
    county_area: AuxiliaryInput
    counties: AuxiliaryInput
    states: AuxiliaryInput


class Storage(Model):
    raw: Path
    processed: Path
    spill: Path
    duckdb_memory_gb: float = Field(gt=0, strict=True)


class ScreeningDefaults(Model):
    demand_min: float = Field(ge=0, strict=True)
    min_homes: int = Field(ge=1, strict=True)


class AppConfig(Model):
    mode: Mode
    quarters: tuple[Quarter, Quarter]
    labor_year: Literal[2025]
    geometry_year: Literal[2025]
    scope: tuple[str, ...]
    pbj: PBJInputs
    auxiliary: AuxiliaryInputs
    storage: Storage
    screening: ScreeningDefaults

    @model_validator(mode="after")
    def fixed_scope_and_periods(self):
        if self.quarters != QUARTERS:
            raise ValueError("Exact comparison quarters must be preserved in order")
        if len(self.scope) != len(STATES) or set(self.scope) != STATES:
            raise ValueError("Preparation scope is all 50 states, DC and PR; UI filters are separate")
        return self

    def resolve_path(self, path: Path, config_path: Path) -> Path:
        return (config_path.resolve().parent / path).resolve()


def load_config(path: Path | str) -> AppConfig:
    """Validate declarations; input existence/content is a Piece 2 gate."""
    with Path(path).open(encoding="utf-8") as f:
        return AppConfig.model_validate(yaml.safe_load(f))
