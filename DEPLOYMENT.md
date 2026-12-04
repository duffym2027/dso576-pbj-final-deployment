# Portable runtime publication, version 1

The MVP ships a small directory of prepared full-data outputs with the code.
This is simpler than adding object storage, credentials or a network bootstrap.
The app performs no downloads or raw-data preparation during visitor interaction.
No public deployment has been performed by this phase.

## Files to ship

Copy these files to the root of a separate directory (retain relative paths):

- `app.py`, `config.yaml`, `.python-version`
- `pyproject.toml`, `uv.lock`, `requirements.txt`
- `src/*.py` (all modules; exclude `__pycache__`)
- `deployment/current.json`
- The one `deployment/<bundle_id>/` directory selected by that pointer:
  `manifest.json`, `screening.parquet`, `counties.parquet`,
  `facility_quarter.parquet`, `metadata.json`, `source_manifest.json`,
  `quality_report.json`.

Nothing from `data/`, Downloads, a sibling repository, `.venv`, caches, Git history,
raw downloads or the private source inventory is required. The three tables retain
3,223 county rows, 3,222 geometries and 29,038 facility/county/quarter rows. The
fixed scorable reference is 2,792; default filters admit 716. No data sample or
period substitution was introduced. Historical bundle directories need not ship.

`requirements.txt` is retained for hosts using pip. Local clean-copy verification
uses the locked uv environment. Python 3.12 is the tested choice; a different OS
and hosting environment still need their own dependency installation check.

## Run a shipped copy

Use the path where you placed the shipped copy. Each line is a separate command
in PowerShell 5.1 or bash/zsh:

```text
cd ~/nurse-market-runtime
uv sync --locked --no-dev
uv run --no-sync python -m src.deployment --config config.yaml --verify
uv run --no-sync streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false
```

Open `http://127.0.0.1:8501`. A host must select its own listening address/port and
anonymous access settings. A successful health response verifies server startup;
it does not prove the app executed or browser controls work. Run the verification
command and server-side AppTest as additional checks; browser acceptance is separate.

The same startup automatically chooses the deployment publication whenever
`deployment/current.json` exists. Missing/corrupt/incompatible deployments stop
with an error; they never silently use private files or run preparation.

## Integrity and publication

`deployment/current.json` records the release’s expected `manifest_sha256`. The
loader hashes the exact on-disk manifest bytes and compares that digest before
parsing its JSON; even formatting-only tampering is rejected. `bundle_id` also
checks the parsed versioned manifest content. The manifest lists
exactly six runtime artifacts and their SHA-256 values, the exact config checksum,
and checksums of every Python source plus the dependency declarations. The loader
checks these, metadata/schema/period/mode consistency, screening and geometry
hashes, and the matching county universes. Cache keys include current file hashes,
so corruption or code changes after a warm load do not retain stale cached data.

The builder first runs the original private loader and verifies all four complete
upstream artifact sets, including their stage dependency links and code freshness.
The portable manifest retains every upstream run ID and manifest checksum. Its
runtime tables and metadata are copied byte for byte. Runtime does not need the
private pointers/manifests because their checked publication has been reduced to
this explicit, independently verified runtime contract. Hashes protect accidental
corruption and stale combinations; deployment transport/repository access remains
the trust boundary, rather than a cryptographic publisher signature.

Public provenance is a projection, not an edited private inventory. It retains
source IDs, original filenames, periods/vintages, official URLs, source checksums,
sizes and known timestamps. Local paths, inventories and acquisition diagnostics
are omitted. `metadata.source_manifest_hash` continues to identify the original
private source inventory; `manifest.artifacts.source_manifest.json` identifies the
public projection. The private inventory and prepared outputs remain unchanged.
Public JSON downloads apply the same privacy projection in either runtime mode.

## Final public hosting

The final app is hosted from `duffym2027/dso576-pbj-final-deployment`, branch `main`, entry point `app.py`, using Python 3.12. Its public URL is https://dso576-nurse-market-final.streamlit.app/ . The team source of record remains `yanfei7777/dso576-pbj-staffing-project`, branch `final/team-integration-20261203`. Both repositories receive the same final committed revision; a separate hosting repository does not change the app's code or data.

Final anonymous browser acceptance and downloaded release hashes are recorded in `evidence/final-integration/browser-live/results.json` and `nurse-market-sources.json`. The earlier local clean-copy checks below are historical evidence with their original scope.

## Rebuild explicitly, before hosting

From the private team checkout with compatible preparation artifacts:

```text
cd ~/dso576/dso576-pbj-staffing-project
uv sync --locked
uv run python -m src.deployment --config config.yaml
uv run python -m src.deployment --config config.yaml --verify
```

Preparation is a separate operation: if sources or processing rules changed,
follow the private preparation instructions in README before building. The builder
does not download or normalize raw inputs. It publishes into a new content-addressed
directory and updates the pointer only after files finish writing. Repeating with
the same inputs/code produces the same publication; corrupt existing publications
are rejected and must be preserved for inspection before replacement.

Older pointers without `manifest_sha256` must be explicitly migrated by the
preparer using a known-good manifest, or replaced by a newly built publication.
The loader never learns an expected digest from an unchecked manifest.

Changes to Python code, config, or dependency declarations require rebuilding the
deployment bundle. Do not update manifest checksums by hand or disable freshness
checks. Review and eventually commit code and the selected runtime publication
together; no implementation commit or push is implied by running the builder.

## Acceptance scope

The regression suite checks missing/corrupt artifacts, stale config/code/dependency
files, invalid pointers, privacy projection, repeated builds and AppTest execution
from a copy containing only the files listed above. The phase report records the
actual clean-copy environment install, data-access isolation, AppTest and localhost
health results. None of these represents live or browser interaction acceptance.
