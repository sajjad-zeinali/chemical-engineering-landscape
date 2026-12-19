# 04 — Process index and search integration (I78-F02)

## Surface: `/processes/` (one anchored index, no detail pages)

New template `Site/src/pages/processes/index.astro`, mirroring
`/applications/` architecture and styling (card grid, ID chip + type badge,
definition, labelled field lists, recorded sources, “Search related
content →”). Screenshot: `evidence/screenshots/01-processes-desktop-1280.png`.

**Lede** defines a process against field/method/technology/application and
links Methodology and Application areas (navigation between processes and
applications is provided at collection level; no PRC↔APP relation exists in
the register, so none is invented per-card).

**Each of the 10 cards** (`#PRC-001`…`#PRC-010`, sorted by name):

- Verbatim vocabulary definition (40–54 words, I76) — rendered for
  **10/10** processes (static dist check + browser: 10 `article.card`s,
  correct anchor IDs, no page overflow).
- *Fields recorded with this process (relation table)* — implemented_as /
  related_to edges only (e.g. PRC-003 → FLD-SE-01, FLD-PI-05).
- *Also named in the documents of (mentions, not registered relations)* —
  fields whose release documents name the PRC ID but with no relation edge
  (e.g. PRC-001 → EN-02/PS-01 mentions beyond its PI-08 relation; PRC-006 →
  BI-01). The two bases are labelled separately, per house honesty pattern.
- *Sources recorded for this entry* — `source_ids` linked to source pages;
  PRC-006 has none recorded and its card says so explicitly (no source
  invented).
- “Search related content →” by process name.

Builder derivation (`build_website_data.py`, derived payload keys
`relation_fields` / `mention_fields` on vocab processes): relations are
read from the release relation register; mentions are scanned from release
field-document markdown (`\bPRC-\d{3}\b`). Deterministic (sorted lists;
rerun hashes identical).

## Linkification from field documents

`Site/src/plugins/linkify-ids.mjs`: PRC added to the validated ID families
with route `../../processes/#<id>` (correct relative depth from field
pages). Verified in built HTML: FLD-SE-01 → `#PRC-003`, FLD-EN-05 → `#PRC-004`,
FLD-SE-04 → `#PRC-004`; all 10 anchors exist on the index. No field-doc
prose was changed — IDs are wrapped in links presentation-only, as with
all other ID families.

## Search integration

- Builder: `process` records appended to the search index (title = name,
  sub = “Industrial process”, text = name + definition + mention-field
  names, domains/rels from relation-table fields, sources from
  `source_ids`); `process` added to `SEARCH_TYPE_ORDER`; `href_for`
  anchored route; discovery nodes gain the 10 processes with 28 recorded
  edges (field→process labelled by relation type, process→field reverse
  edges labelled “Field recorded with this process”).
- Search page (`search/index.astro`): TYPE_LABELS/ORDER, `hrefForRecord`
  anchor, `processes` rel label/order/anchor `relHref`, Processes link in
  the empty-state browse list. (Shard loading is driven by TYPE_ORDER ∩
  manifest, so unfiltered searches load the process shard.)
- Explore (`explore/index.astro`): “Industrial processes (10)” starting-point
  type added; verified live — starting at PRC-003 shows its two recorded
  fields with `Relation: implemented_as` notes.
- Navigation: footer gains “Industrial processes” (after Applications);
  primary-nav Fields item active-state matches `processes/`; the page
  itself uses Fields breadcrumbs like Applications.

## Live acceptance results

| Check | Result |
|---|---|
| Search `PRC-003` | 2 results; **Industrial process PRC-003 distillation first**, linking `/processes/#PRC-003` (previously: 1 unrelated guide) |
| Search `steam reforming` | Industrial process group present (1); PRC-001 card links `/processes/#PRC-001` |
| Search `distillation` | FLD-SE-01 first (unchanged) + Industrial process 1 in counts |
| `/processes/` render | 10 anchored cards; definitions verbatim; PRC-006 no-source honesty line present |
| Field-doc navigation | SE-01/EN-05/SE-04 PRC hrefs resolve to correct anchors in built HTML |
| Applications/field navigation intact | Applications page unchanged (9 cards); validator link check 164,011 links 0 broken |

## Deliberately not done

No per-process detail pages; no new definitions, sources, relations, or
applications; EN-05 §E parenthetical (I78-F10) untouched (governed content
fix, deferred); PRC-006 `source_ids` still absent in the release vocabulary
(surfaced honestly, not backfilled).
