# Piece 3 — bounded PBJ normalization and quality

Implemented and checked on the actual full CMS CY2025Q1 and CY2026Q1 files,
2026-10-26. `00-vision.md` remains authoritative. Piece 4, BLS normalization,
facility measures, scores and UI remain unbuilt. No commit or push.

## Reproduce

Run each command separately in PowerShell 5.1 or bash/zsh:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.prepare --config config.yaml
uv run python -m src.check_pbj --config config.yaml
uv run python -m pytest -q
uv run python -m src.prepare --config config.yaml
```

Preparation now reuses the existing complete `data/source_manifest.json`, including
its recorded BLS local paths, and verifies every source checksum. No downloads or
BLS transformations occur. A config/mode mismatch or changed/missing source stops
preparation visibly. To explicitly refresh Piece 2 inventory, pass `--inventory-only`
and the local overrides documented in `PIECE2.md`; omitting that switch continues
through Piece 3. Inventory timestamps change the manifest hash and deliberately
invalidate the artifact key. Ordinary repeat runs need no `--local` overrides.

## Actual counts

| Quantity | CY2025Q1 | CY2026Q1 |
|---|---:|---:|
| Raw rows / observed days U | 1,309,590 | 1,303,830 |
| Raw / observed distinct providers | 14,551 | 14,487 |
| Exact duplicate rows collapsed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Identity / date / geography rejections | 0 / 0 / 0 | 0 / 0 / 0 |
| Census exclusions | 782 | 191 |
| Required-contract-hour exclusions | 0 | 0 |
| Valid daily Parquet rows V | 1,308,808 | 1,303,639 |
| Valid providers | 14,551 | 14,487 |
| Observed providers with no valid day | 0 | 0 |
| Observed counties | 2,837 | 2,832 |
| Valid days with all three contract hours zero | 808,203 | 843,827 |
| Quality/exclusion ledger rows | 872 | 281 |
| Provider/county observation rows | 14,551 | 14,487 |

All excluded census values were **zero**: no missing, negative or nonfinite census
values were found. No noninteger census flags occurred. The stage reconciliation
is raw rows = duplicate copies + identity + date + geography + census + hours + V;
U = census + hours + V. Invalid measurements remain represented in U.

Eleven providers have different recorded county codes across the two quarters;
none changes within a quarter. Saved observation evidence carries both flags and
each day remains in its recorded county. These are county-code changes, not an
assertion of a physical relocation. Combined provider/county/quarter evidence has
**29,038 rows**, independently reconciled without summing distinct-provider counts.

County **15010** remains `source_geography_unresolved`: one provider and 90 observed
(and valid) days in each quarter. It is absent from the inventoried 2025 geography
identities; absence does not establish historical invalidity. Its days are retained,
flagged and never mapped to a substitute county. Geography/area availability and
source-identity resolution remain Piece 4 work. No Piece 3 execution blocker remains.

## Rules and source evidence

[CMS July 2023 technical specifications](https://data.cms.gov/sites/default/files/2023-06/PBJ_PUF_Documentation_July_2023.pdf),
Table 1, specifies six-character provider IDs, date text `yyyymmdd`, quarter text
`yyyyQq`, and three-digit county components. Provider IDs stay strings; alphanumeric
IDs and leading zeros are supported. The implementation does not guess a digits-only
CCN pattern, pad providers or infer certification from syntax. State postal codes
map through the manifest's Census crosswalk within the configured 52-code scope;
county text is padded to three digits. Unknown states, malformed/overlong county
components and the all-zero county component are rejected. Other unmatched nonzero
codes remain unresolved rather than being declared invalid from a failed join.

Full input is strictly transcoded from cp1252 to a temporary UTF-8 stream in 1 MiB
blocks; samples explicitly use UTF-8. Decoding/schema failures stop preparation.
DuckDB reads every field as text before typed conversion, uses the configured 2 GB
memory limit, two threads and configured spill directory, and processes one quarter
at a time in a disk-backed temporary database. No national daily frame is loaded
into pandas. Canonical daily Parquet is written in 65,536-row Arrow batches with
the existing exact schema and nonnullable fields.

Exact duplicates compare every source field before collapsing. Different source
records sharing a provider/date stop the run, including county or name differences.
Both WorkDate and CY_Qtr must match the declared quarter. Census must be finite and
positive; all three direct-care contract-hour columns must be finite and nonnegative.
Zeros remain zeros. Rejections have all applicable reason flags and a mutually
exclusive first stage. Fractional positive census is retained with a noninteger flag.

CMS sections 3b/4 discuss quarterly bounds over a broader nursing scope and warn
that extreme daily values can remain. Those bounds are not daily cutoffs for these
three contract columns. No authoritative daily upper cutoff is specified here:
`quality_report.json` explicitly records that undefined advisory range. No daily
upper threshold, winsorization, removal of large valid values, or allocation was
invented. Fixtures verify retention of large finite hours and flagging of fractional
census. No facility-quarter rates were computed for an outlier screen.

## Outputs and safe repeat runs

`data/processed/full/pbj/current.json` points to the complete run directory:

```text
895e5d2e0ee269298c9f9048a7437268ceec0159af43068ea348ca4a4c8f0e41
```

Each `quarter=CY2025Q1` / `quarter=CY2026Q1` directory contains:

- `pbj_daily.parquet`: accepted days, canonical daily schema/key.
- `quality_rows.parquet`: exclusions and advisory/unresolved flags with source keys,
  parsed measurements, first stage and all reasons.
- `observations.parquet`: provider/county/quarter U, V, exclusion counts and flags,
  including providers whose measures are entirely excluded.

The run also contains `provider_county_observations.parquet` with cross/within-quarter
move flags, `quality_report.json`, and a complete `run_manifest.json` with input,
config, schema/metric/normalization/code hashes and every artifact checksum.
`data/quality_report.json` is a convenience copy; the report inside the published
run is authoritative. `data/processed/full/pbj/acceptance.json` records the independent
check against the current run. All these generated files are ignored by Git.

Publication occurs only after both quarters finish and sources are rehashed. A
single atomic pointer selects the immutable completed set; failed runs leave the
previous pointer intact and write a failure report. Convenience reports are not
publication markers. Sample/full paths are distinct. Readers should resolve
`current.json`, not glob all historical runs. To read a single partition file with
PyArrow use `pq.ParquetFile(path).read()`; its quarter column is already stored as
text, and automatic Hive inference can otherwise request a different Arrow type.
DuckDB readers should use `hive_partitioning=false`.

Ordinary repeats verify all source hashes and artifact hashes before reusing a run.
Source/config/code/schema changes invalidate reuse; corrupt artifacts stop with an
actionable error. Failed fixture runs confirm that no partial set replaces the
prior run. Historical successful local runs are retained, never mixed or selected
by a broad glob.

## Checks actually run

- `uv sync --locked` passed in the team repo; Python 3.12.14 and its own `.venv`.
- **84 tests passed**: 57 existing tests and 27 Piece 3 cases. Fixtures include
  leading zeros, alphanumeric providers, both encodings, malformed headers,
  exact/conflicting duplicates (including county differences), invalid IDs/dates/
  quarters/codes, census/hour exclusions, nonfinite hours, zero hours, unresolved
  geography, untrimmed extremes, wholly excluded providers, moves with county totals,
  scope rejection, config invalidation, corruption and failed-publication safety.
- Independent Python `csv` + disk-backed SQLite duplicate check reads both original
  files without reusing normalization SQL. It reconciles raw distinct providers,
  duplicates, rejection stages, U/V, zero-valid providers and zero-hour days to the
  quality report; compares all 29,038 observation allocations/move flags and every
  county's valid-day count; verifies daily schema, unique keys and artifact hashes.
- Final repeat preparation returned **verified reuse** for the same run key with
  checked artifact checksums. Fixture repeat checks also assert unchanged bytes.
- All six original source checksums remained unchanged; source manifest unchanged.
- Fresh final full build: **8.57 seconds**, **1,174,634,496 bytes maximum resident
  set size** (about 1.17 GB / 1.09 GiB), measured with macOS `/usr/bin/time -l`.
  This measures Piece 3 preparation, not future labor/geometry or UI performance.

Changed/new source and documentation: `src/data.py`, `src/check_pbj.py`,
`src/prepare.py`, `tests/test_piece3.py`, `README.md`, `PIECE3.md`.
Original vision/build/review/one-shot/Piece 2 documents, config, dependency pins and
raw sources remain unchanged. No Piece 4, commit or push.
