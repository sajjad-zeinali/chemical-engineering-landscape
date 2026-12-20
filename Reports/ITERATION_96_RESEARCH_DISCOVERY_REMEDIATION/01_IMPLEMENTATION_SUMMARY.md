# 01 — Implementation summary (mapped to I95 findings)

All changes are presentation/builder-layer. Release data
(`Data/Releases/CONTENT-RELEASE-1.11/`) was read and checksum-verified by
the builder but never modified. `Site/package.json` / `package-lock.json`
unchanged.

## I95-F01 — Explore trail ordering, caps, EM-02 methods group

- **Order** (`Site/src/pages/explore/index.astro`): new `STEP_ORDER` —
  Subfields → Parent → Research topics → **Methods → Technologies →
  Processes → Related processes/fields** → Fields-in-domain/Fields →
  Questions/Topics → Trend → Faculty → Publications → Claims → Sources.
  Verified live on EN-01 (Methods now 3rd group, was 7th) and SE-05
  (Methods 3rd, Publications capped).
- **Caps:** per-group cap of 10 visible step buttons; heading always shows
  the true total; overflow renders a keyboard-operable
  "Show all N in this group (M more)" button (`aria-expanded`) that reveals
  the remainder in place (browser-verified: EN-01 publications 31 →
  expand reveals all 31; screenshot `01`, `07`). Nothing is silently
  hidden; `.step-option[hidden]{display:none!important}` guards the
  flex display (`global.css`).
- **EM-02 methods group** (`Scripts/build_website_data.py`, discovery
  builder): document-named methods/technologies (§D/§E ID mentions without
  a registered relation) now emit discovery edges labelled
  "Methods named in this field's document (not registered)" (and the
  reverse on method nodes). FLD-EM-02 now shows DEM (MTH-003) under
  Methods and TEC-011/013 under Technologies-named — the trail no longer
  omits them (screenshot `02`). Registered groups are unaffected.

## I95-F04 — No silent truncation in field relationship maps

- Guide rows are no longer capped (`capids(…, 6)` removed for
  method/tech rows in `build_website_data.py`); every registered method
  (max 11/field) and technology (max 4/field) renders, so the "N
  registered:" heading always equals the listed count. Verified on
  FLD-EN-01: 11 methods listed incl. TEA, surrogate models, active
  learning (screenshot `06`). Compare-index lists already carried
  totals + "full list on record page" lines and are unchanged in design.

## I95-F05 — CFD family discoverable under computational methods

- `Site/src/pages/methods/index.astro`: presentation grouping now places
  MTH-001…005 (CFD, CFD-DEM, DEM, LBM, DNS/LES) in the computational
  section (12 methods total, browser-verified), badged "computational
  simulation", with an explicit note that their release vocabulary kind
  is "other". The "other methods" section no longer exists (all five
  recorded-kind-`other` methods are the simulation family). Canonical
  kind on record pages is unchanged ("Not classified in the vocabulary"
  where applicable); no duplicate records created.

## I95-F06 — Typed registered-relation semantics everywhere

Root cause: field-guide derivation matched relations by **target prefix**
(`to_id.startswith('MTH-')`), counting `related_to` edges to method/
technology records (e.g. FLD-EM-02 → TEC-011/013, whose own notes state
validation-data provision is *not* employment) as registered usage.
11 fields were affected (EM-02, TF-02, TF-04, SE-02, MA-02, MA-03,
PI-01, PI-02, PI-06, PI-07, EM-06).

Fixes (all now require `relation === 'uses_method'` /
`'employs_technology'`):

- `Scripts/build_website_data.py`: field-guide `method_ids`/`tech_ids`
  from typed records; `fields_by_related` (search context + discovery
  reverse edges) restricted to typed relations.
- `Scripts/builder_compare.py`: registering-fields derivation typed.
- Templates: `methods/index.astro` + `technologies/index.astro`
  (field counts), `methods/[id].astro` + `technologies/[id].astro`
  (registering-field lists), `taxonomy/index.astro` (domain method
  counts), `domains/[id].astro` (registered method/tech lists),
  `questions/index.astro` (filter semantics its copy already claimed),
  `subfields/[id].astro` (parent-context rail).
- Tests: `Scripts/regression_iteration_15.py` expectation sets updated
  to typed semantics (with Iteration 96 comment); new
  `Scripts/regression_iteration_96.py` asserts typed-count equality for
  all 67 fields and EM-02 = 0 registered technologies (TEC-011/013 now
  correctly appear only as document-named mentions).

No valid relationship was removed: `related_to` edges remain in the
register and on Evidence/field cross-reference surfaces; they simply no
longer masquerade as method/technology usage.

## I95-F07 — Student-facing trail explanations

- Discovery builder now assigns neutral per-relation notes
  (`RELATION_NOTES`): e.g. uses_method → "A method recorded for research
  in this field.", employs_technology → "A technology recorded as
  employed in this field.", related_to → "Recorded as a related field in
  this field's cross-references.", implemented_as → "Recorded as an
  industrial process implemented in this field." Reverse process edges:
  "Recorded in the relation register for this process."
- Removed from trails: "Confidence: DOCUMENTED; / registered from… Row
  cites CLM-…" provenance strings, stale "Release 1.7" references, and
  leading-slash truncation artefacts (verified: 0 matching notes in the
  rebuilt `discovery-index.json`). Meaningful notes are retained
  (faculty tier/confidence, publication derivation disclaimer, claim
  evidence status). Provenance remains available on canonical
  record/evidence pages. No explanations were invented beyond the
  recorded relation type.

## I95-F02 — Mermaid diagrams render statically (no new dependency)

Failure point: field documents contain ```mermaid` flowcharts, but
`Site/astro.config.mjs` had no mermaid integration and the dependency
tree has no mermaid package — Astro/Shiki rendered them as code blocks.

Fix: new build-time rehype plugin `Site/src/plugins/mermaid-static.mjs`
(registered first in `astro.config.mjs`, no dependency added):

- Parses simple `flowchart LR` blocks with a sequential per-line
  tokenizer (node `[label]`/`{decision}`, edges `-->` , `-- label -->`,
  `-->|label|`). Edge-label words are never mistaken for nodes.
- Renders each connected component as stacked boxes in reading order:
  decision nodes get a distinct accent treatment + "Decision —" prefix;
  labelled branches and loop-backs are annotated under their source box
  (e.g. PI-01: "no → Parameter update…", "→ Dynamic reservoir simulator
  (loops back)").
- Preserves the original source verbatim in a collapsed
  "Flowchart source" `<details>` as fallback/provenance.
- Unparseable blocks fall back to the original `<pre>` unchanged.
- Styles in `global.css` (`.flow-*`); vertical layout is inherently
  mobile-readable (verified 390 px: no overflow, figure 313 px).
- All PI-01…08 verified rendering (PI-01: 7 nodes/1 decision; PI-03: 8
  nodes) — screenshots `03`, `05`. A first-pass parser bug (plain `-->`
  not matching, silently dropping unlabelled edges) was caught by the new
  regression check, fixed, and re-validated.

Scientific meaning is preserved: labels, branches and loops come from the
block text itself; the underlying release documents are untouched.

## Files changed (tracked)

Builders: `Scripts/build_website_data.py`, `Scripts/builder_compare.py`,
`Scripts/regression_iteration_15.py`; new `Scripts/regression_iteration_96.py`.
Site templates: `explore/`, `methods/index`, `methods/[id]`,
`technologies/index`, `technologies/[id]`, `taxonomy/`, `domains/[id]`,
`questions/`, `subfields/[id]` (all `Site/src/pages/…`).
Config/plugin/CSS: `Site/astro.config.mjs`, new
`Site/src/plugins/mermaid-static.mjs`, `Site/src/styles/global.css`.
Generated (builder output, expected): `Site/src/data/field_guides.json`,
`Site/src/data/website-data-manifest.json`, `Site/public/discovery-index.json`,
`Site/public/compare-index/*.json`, `Site/public/search-index/*.json`.
Nothing staged or committed.
