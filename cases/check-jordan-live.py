"""Check saved live exports, then compare with the original local county data."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--local-screening", type=Path, help="Optional original screening.parquet for comparison")
args = parser.parse_args()
csv_path = HERE / "evidence/jordan-live-shortlist.csv"
metadata = json.loads((HERE / "evidence/jordan-live-metadata.json").read_text(encoding="utf-8"))
with csv_path.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
assert len(rows) == 2
assert {row["county_fips"] for row in rows} == {"27053", "27123"}
assert metadata["settings"] == {"active_states": ["MN"], "demand_min": 0.0, "min_homes": 5}
assert metadata["run"]["mode"] == "full"
original = None
if args.local_screening:
    import pandas as pd
    original = pd.read_parquet(args.local_screening).set_index("county_fips")
occupations = ("rn", "lpn", "cna")
print("Live export: " + metadata["exported_at_utc"])
for row in rows:
    fips = row["county_fips"]
    assert row["current_filter_eligible"].lower() == "true"
    assert row["area_id"] == "33460"
    assert row["labor_year"] == "2025"
    assert row["source_manifest_hash"] == metadata["run"]["source_manifest_hash"]
    for quarter in ("2025Q1", "2026Q1"):
        rate = float(row[f"contract_hours_CY{quarter}"]) / float(row[f"resident_days_CY{quarter}"])
        assert math.isclose(rate, float(row[f"hprd_CY{quarter}"]), abs_tol=1e-12)
        if original is not None:
            assert math.isclose(rate, original.loc[fips, f"hprd_{quarter}"], abs_tol=1e-12)
            for live_name, local_name in (("contract_hours", "hours"), ("resident_days", "resident_days"), ("reporting_homes", "reporting_homes")):
                assert math.isclose(float(row[f"{live_name}_CY{quarter}"]), original.loc[fips, f"{local_name}_{quarter}"], abs_tol=1e-8)
        coverage = float(row[f"valid_days_CY{quarter}"]) / float(row[f"observed_days_CY{quarter}"])
        assert coverage == float(row[f"coverage_CY{quarter}"]) == 1.0
    assert math.isclose(float(row["score"]), math.sqrt(float(row["demand_percentile"]) * float(row["supply_percentile"])), abs_tol=1e-10)
    if original is not None:
        for occupation in occupations:
            for field in ("employment", "jobs_per_1000", "median_hourly_wage"):
                assert math.isclose(float(row[f"{occupation}_{field}"]), original.loc[fips, f"{occupation}_{field}"], abs_tol=1e-10)
    print(f'{row["county_name"]}: both HPRD calculations match; score {float(row["score"]):.2f}; eligible')
    print(f'  Valid / observed days: {row["valid_days_CY2025Q1"]}/{row["observed_days_CY2025Q1"]}, {row["valid_days_CY2026Q1"]}/{row["observed_days_CY2026Q1"]}')
assert all(rows[0][f"{occupation}_employment"] == rows[1][f"{occupation}_employment"] for occupation in occupations)
once = sum(float(rows[0][f"{occupation}_employment"]) for occupation in occupations)
naive = sum(float(row["area_employment"]) for row in rows)
assert once == 64490 and naive == 128980
assert all(float(row["area_employment"]) == once for row in rows)
print("Two county rows; one distinct area/year: 33460 / 2025")
print(f"County-row employment sum: {naive:,.0f}; area counted once: {once:,.0f}")
if original is not None:
    print("Live values match the local hours, resident-days, home counts, HPRD and workforce components.")
print("Coverage definition corrected: valid / observed days, not calendar-day completeness.")
print("CSV SHA-256: " + hashlib.sha256(csv_path.read_bytes()).hexdigest())
