# Piece 2 — source inventory and acquisition

**Piece 2 now passes its source-inventory/acquisition acceptance checks.** Updated
2026-10-26 after the user supplied both BLS downloads. All six required inputs
are available. The final local-override preparation run exited **0**, and the
manifest records `complete: true` and `piece2_acceptance.passed: true`.

`00-vision.md` remains authoritative. Original project documents, configuration,
dependency pins and Piece 1 files remain unchanged. No Piece 3 normalization,
canonical tables, metrics or UI were built. No commit or push.

## Reproduce with the supplied local files

Run each command separately in PowerShell 5.1 or bash/zsh. `$HOME` expands in
both shells; change the paths if these exact downloads move:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.prepare --config config.yaml --local "labor=$HOME/Downloads/oesm25ma.zip" --local "county_area=$HOME/Downloads/area_definitions_m2025.xlsx"
uv run python -m pytest
```

Both BLS files are read directly from `~/Downloads` through `--local`, never copied
into Git or modified. The final command used the equivalent absolute paths under
`/Users/grantallanwoolf/Downloads`. The source manifest stores those resolved paths.
Keep passing the overrides on subsequent runs: config.yaml intentionally retains
its original raw-path defaults, and overriding a path is not a config-file edit.

Without `--download`, preparation is offline. `--download` acquires absent default
inputs from frozen official URLs; it never replaces existing raw files or downloads
to a supplied override. Earlier direct BLS requests returned HTTP 403; these attempts
remain in manifest history but no longer block the supplied local inputs.
Missing/invalid sources or conflicting state crosswalks produce exit **2** and a
partial manifest. No period fallback is permitted. Other accepted override keys
are `pbj_CY2025Q1`, `pbj_CY2026Q1`, `counties`, and `states`. Relative paths resolve
against the config file. Sample mode requires an explicit local config selection
and is labeled as a derived home sample, never national coverage.

## Actual source inventory

| Source | Result |
| --- | --- |
| PBJ CY2025Q1 | Reused sibling cp1252 CSV unchanged; 234,703,869 bytes, 1,309,590 rows, 14,551 distinct provider strings, all 52 scope postal codes. |
| PBJ CY2026Q1 | Reused sibling cp1252 CSV unchanged; 234,273,667 bytes, 1,303,830 rows, 14,487 distinct provider strings, all 52 scope postal codes. |
| May 2025 BLS estimates | User-supplied `~/Downloads/oesm25ma.zip`, 39,932,338 bytes. Valid ZIP; both metro and nonmetro workbooks and bundled documentation validated. |
| May 2025 BLS definitions | User-supplied `~/Downloads/area_definitions_m2025.xlsx`, 127,583 bytes. Valid XLSX/ZIP; 3,222 county-to-area rows, unique county keys, no duplicate mappings. |
| 2025 TIGER counties | Reused acquired ZIP unchanged; 83,989,800 bytes, 3,235 raw county/equivalent identities; 3,222 within 50 states + DC + PR. |
| 2025 TIGER states | Reused acquired ZIP unchanged; 9,956,072 bytes, 56 raw state/territory identities; postal/FIPS crosswalk covers all 52 required scope codes. |

SHA-256 values (BLS values were recorded before inspection and independently
rechecked after the final run; all source inventories also compare before/after hashes):

| Source | SHA-256 |
| --- | --- |
| PBJ CY2025Q1 | `2c3df765aeb672de1db178a2594dd79f0d0297e8268eaebfaff8c4f519c4bf96` |
| PBJ CY2026Q1 | `32873501edc3383edc2177f4ada29e5f055b0d1459bea4cd0c0190e581236e1e` |
| BLS estimates | `cc3e6fa80edf64ab8fd0e8a6472ef1b513a6bcaef2f5018e9649c485793b0b99` |
| BLS definitions | `6a0013fb0005c5492de8d13737193dc142806ca560147cd42f2bbae041c3c615` |
| TIGER counties | `9c6e9d9076abce2670d1de255de3710c35ecca00a7005d88e012dec52d95f763` |
| TIGER states | `59a220888a8d9be8117c4fcd38f542bd02d81abf0d198c78113595ad540dd957` |

The ignored `data/source_manifest.json` records all six paths, exact official URLs,
inspection UTC times, versions, encodings, byte counts, hashes, column mappings,
source-key/code inventories, geographic differences and acquisition history.
TIGER retrieval UTC times are retained. Original retrieval timestamps for existing
PBJ and user-downloaded BLS files are unknown and explicitly null, rather than
inferred from filesystem modification times. The inspection date is 2026-10-26.

## BLS format, vintage and field validation

The initial defensive adapter rejected the real multi-workbook archive and actual
definitions headers. It was corrected from these files and their bundled source
documentation, rather than weakening the period gate or substituting another year.

The archive contains:

- `oesm25ma/MSA_M2025_dl.xlsx`: Metropolitan Statistical Area estimates,
  `AREA_TYPE=4`; 150,023 source rows, 1,166 rows for the three required occupations.
- `oesm25ma/BOS_M2025_dl.xlsx`: Nonmetropolitan area estimates,
  `AREA_TYPE=6`; 48,689 source rows, 409 required-occupation rows.
- `oesm25ma/file_descriptions.xlsx`: explicitly describes both as cross-industry,
  cross-ownership estimates and declares **May 2025 OEWS Estimates**.

Both estimate workbooks independently declare **May 2025 OEWS Estimates** on their
`Field Descriptions` sheets. Their actual estimate sheet names match their member
filenames. The unrelated inherited `UpdateTime` sheet was not treated as the
statistical reference period. Required columns match the bundled field definitions:
`AREA`, `AREA_TITLE`, `OCC_CODE`, `TOT_EMP`, `JOBS_1000`, `H_MEDIAN`, plus the
area/industry/ownership/occupation-level selectors. Metro AREA codes are five text
digits; nonmetro codes are seven text digits, retaining leading zeros. They remain
unchanged; no invented padding or name joins.

Actual SOC titles are Registered Nurses (`29-1141`), Licensed Practical and Licensed
Vocational Nurses (`29-2061`), and Nursing Assistants (`31-1131`). Every selected row
has `NAICS=000000`, `I_GROUP=cross-industry`, `OWN_CODE=1235`, and
`O_GROUP=detailed`. The BLS field documentation defines 1235 as federal, state,
local government and private-sector ownership. No duplicate area/SOC keys or
metro/nonmetro area overlaps were found. Across both workbooks: **530 area IDs and
1,575 required-occupation rows**.

Among those rows, employment and jobs-per-thousand each contain eight `**` markers;
median hourly wage contains nine `*` markers. Their field-specific counts and BLS
marker documentation are preserved in the inventory. No suppression was converted
to zero. Parsing/null/status conversion remains Piece 4. Other documented markers
include `#` for a top-coded wage and `~` for a reporting percentage below 0.5%.

The definitions workbook has one sheet, `area_definitions_m2025`, with exact headers:
`FIPS Code`, `State`, `State Abbreviation`, `May 2025 Area Code`,
`May 2025 Area Title`, `County Code`, `County Name`. Its May 2025 column labels supply
independent vintage evidence. `FIPS Code` is the two-character state component;
`County Code` is the three-character county component. All IDs were validated as
text; ambiguous county mappings stop preparation, exact repeats are counted.
BLS XLSX text is OOXML Unicode, decoded by openpyxl; raw names are preserved.

## Geographic compatibility: actual code comparisons

These checks compare source identities and keys only; they do not produce joined
canonical tables or allocate labor estimates to counties.

- All **3,222** in-scope 2025 TIGER county IDs match BLS definition county IDs
  exactly, with no extra or missing codes in either direction.
- All 52 BLS state abbreviation/FIPS pairs match the Census state crosswalk.
- Every defined labor area has an estimate-area identity in the archive. The two
  extra estimate areas, `6600001` and `7800001`, are outside the specified scope;
  they are recorded rather than added to the PBJ market universe.
- All nine Connecticut planning regions `09110`–`09190` match between BLS and
  Census and occur in both PBJ quarters.
- All **30** Alaska county/equivalent codes match between BLS and Census,
  including `02063` and `02066`; all observed PBJ Alaska codes match those sets.
- All **78** Puerto Rico municipios match between BLS and Census. PBJ observes
  5 distinct PR county codes in CY2025Q1 and 6 in CY2026Q1, all matched.
- **43** labor areas cross state boundaries. Their complete state memberships and
  unchanged shared area IDs are recorded. No county/state workforce allocation.

PBJ has 2,837 distinct county IDs in CY2025Q1 and 2,832 in CY2026Q1. Its only
unmatched code is **15010**, absent from both BLS definitions and 2025 TIGER in
both quarters. The manifest records **one provider and 90 raw rows per quarter**
affected by this code. No malformed components were found. `15010` is not silently
corrected, dropped, allocated, or declared nonexistent solely from missing joins.
Its validity/source identity remains a review item for Pieces 3/4. Compatibility
status is consequently `checked_with_unavailable_codes`, not universal match.

Thirteen in-scope labor areas lack at least one required SOC row (14 area/SOC
pairs). The exact area/SOC lists are in `compatibility.area_missing_soc_rows`.
These absent source rows are distinct from suppression markers and must stay
unavailable in Piece 4. No employment, density or wage was invented.

**No Piece 2 acquisition or schema/vintage blocker remains.** The inventory
acceptance permits explicitly documented unmatched/unavailable records, as the
prebuild review requires; it does not claim those records have become eligible
markets. The `15010` review and unavailable/suppressed estimates are downstream
handling requirements. Canonical geography/labor tables, code-validity decisions,
geometry preparation and all measure calculations remain unbuilt.

Official source URLs remain frozen to the May 2025/2025 inputs linked by the
[BLS tables page](https://www.bls.gov/oes/tables.htm),
[May 2025 BLS area page](https://www.bls.gov/oes/2025/may/oessrcma.htm),
[2025 Census county directory](https://www2.census.gov/geo/tiger/TIGER2025/COUNTY/),
and [2025 Census state directory](https://www2.census.gov/geo/tiger/TIGER2025/STATE/).
Local workbook validation uses BLS's own bundled file and field descriptions.

## Checks and files changed

Actual final checks in the team repo's `.venv` (Python 3.12.14):

- `uv sync --locked`: passed.
- `uv run python -m pytest`: **57 passed** (40 Piece 1; 17 Piece 2).
- Full local-override preparation: **exit 0**, all six sources available.
- Separate real-source acceptance assertions: passed; confirmed exact local paths,
  unchanged BLS hashes, six before/after source hashes, complete manifest, all
  county/state/area comparisons above, documented exceptions and no processed data.
- Fixtures cover missing/wrong-period/malformed/decoding inputs, interrupted and
  immutable downloads, actual MSA/BOS archive structure, embedded-vintage rejection,
  required SOCs, duplicate labor keys, conflicting county mappings, numeric IDs
  losing zeros, shared cross-state IDs and retained unmatched records.
- `git diff --exit-code HEAD` confirms original tracked files unchanged. Raw ZIPs
  and source manifest remain ignored; no datasets are tracked or staged.

Updated during this follow-up: `src/sources.py`, `src/prepare.py`,
`tests/test_piece2.py`, `PIECE2.md`, and ignored `data/source_manifest.json`.
The BLS originals remain in Downloads unchanged. No raw files were added to Git;
no Piece 3 output, commit or push was made.
