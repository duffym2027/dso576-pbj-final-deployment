# Piece 8 — linked views

One real-data acceptance test passed: map eligible features, scatter customdata and
ranked-table IDs are the same 716 FIPS; fixed 0–100 scales, units, hovers, empty
scatter, MultiPolygon feature identities, independently selected orange outline,
selection decoding from all three event shapes and stale/ineligible rejection.
Mockup used for hierarchy only; no mockup numbers/axes substituted.

Chrome localhost harness using real artifacts: county polygon click returned
06107 (Tulare), scatter click 06023 (Humboldt), table checkbox 27109 (Olmsted).
Local GeoJSON polygons render. Browser exposed a pinned-library incompatibility:
Streamlit 1.66.1 inserts Carto for null/omitted styles despite map_provider=None.
LocalDeck preserves provider=None and uses that installed frontend's explicit
`__MAP_STYLE__` no-basemap sentinel. Browser verified the map/labels/attribution
vanish while polygons/picking remain; regression asserts the serialized sentinel.
No external map URL is emitted. This adapter is tied to the pinned frontend and
must be browser-rechecked on dependency upgrades. No business/data rules changed.

Cross-view business-state highlight/reset integration will be checked in Piece 11,
which owns session/event consumption. This piece returns event data/actions only.
No blocker; diff reviewed for scope, explicit inputs and no session-state access.

```text
cd ~/dso576/dso576-pbj-staffing-project
uv run python -m pytest tests/test_piece8.py -q
```

Temporary /tmp harness was used for browser checks and is not committed. Final
product launch/reproduction is provided by Piece 11/12, not this test harness.
