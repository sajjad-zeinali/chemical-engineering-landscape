# 01 — Implementation report

## A. I95B-01 — Discovery-graph asymmetry (P2)

### Investigation: why 194/350 `related_to` edges lacked reverse traversal

Recomputation over the release register (893 relations; `related_to` 350, all
sourced from FLD records; 331 target FLD, 10 TEC, 5 TOP, 2 PRC, 2 MTH) showed
194 directed FLD→FLD edges without a reciprocal register record. The discovery
builder (`Scripts/build_website_data.py`, field loop) added edges only in the
recorded direction, while field pages already merge both directions into their
related-records rails — hence identical neighbour sets on field pages but
missing Related groups in the trails of FLD-PS-03/05/06 (out-degree 0,
in-degree ≥1).

### Semantics decision (where symmetrisation is justified)

`STATUS_SEMANTICS.md` (release 1.12) defines `related_to` as "the generic
documented-relevance relation". A field-to-field edge records that one field's
cross-reference table documents relevance to the other; that relevance is
meaningful read from either end, and the site's own field pages already treat
it so. Symmetrisation is therefore justified **only for FLD↔FLD `related_to`**:

- `related_to` → MTH/TEC is explicitly *not* usage (Iteration 96/I95-F06;
  validation-data provision cases) — excluded, so no usage implication can
  re-enter discovery.
- `related_to` → PRC already has a builder reverse (Iteration 79); → TOP
  fields already link topics via the topics pass. Both untouched.

### Implementation (builder only; register never mutated)

- Precomputed `_related_fld_pairs` from the register; in the existing
  relation-edge loop, where `(to_id, fid)` has no reciprocal record, a reverse
  discovery edge is added with label "Related fields" and note *"Recorded in
  the other field's cross-references as a related field."* — provenance is
  named accurately (the other field's document is the recorded source), never
  attributed to the starting field's cross-references.
- Result: discovery edges 14,952 → **15,127** (+175 reversed edges exactly
  where reciprocal records were absent); existing reciprocal pairs (incl.
  I97's PS-01↔PS-02) keep their original notes via the builder's dedupe.
- Canonical register verified unchanged (893 records; `relations.json` not in
  the diff). Remaining PS cross-reference census items (PS-01↔PS-06,
  PS-01↔PS-03, PS-02↔PS-03 reverses, PS-04 type adjudication) still require
  per-row governed evidence assessment in a future release amendment — this
  iteration adds no register edges and claims none.

## B. I95B-02 — PUB-0166 orphan publication link

### Provenance trace (primary evidence)

- Release 1.12 `publications/publications.json` (219 records) contains
  PUB-0166 with `superseded_by: PUB-0165` and supersession note:
  *"Duplicate of PUB-0165 (same work; Phase-1 sample record). Superseded
  under AUTH-DEDUP-A (Iteration 71); retained in the release for provenance
  and excluded from derived website outputs by the builder."* Identical
  authors for both records; PUB-0165 carries the verified (REAL_DOI,
  AUTHORSHIP_VERIFIED) record; PUB-0166 is PLACEHOLDER_DOI_CONFIRMED /
  AUTHORSHIP_PARTIALLY_VERIFIED.
- The builder already implements that intent (`builder_derived.
  exclude_superseded_publications`, Iteration 71/81): superseded records are
  removed from derived `pubs` (218 site records) and from faculty evidence
  lists. **One leak remained:** the release publink
  `{PUB-0166 → AUT-009, Primary}` carries no `exclude_from_active_statistics`
  flag, and the discovery builder's `active_publinks` filter did not consult
  the superseded set — so PUB-0166 entered `pubs_by_faculty`, produced 9
  discovery edges to a non-existent node (all recorded as skipped), and
  dangled in the search faculty shard's `rels.publications`.
- Project rulings already on record agree: Iteration 69 faculty-topic
  register ("PUB-0165 and PUB-0166 are the same publication recorded twice…
  counted once for AUT-009"), Stage-1 inventory ("218 active; PUB-0166
  superseded by PUB-0165"). Evidence is therefore **sufficient** — this is a
  confirmed duplicate, not an attribution question. Nothing was invented and
  no attribution was inferred.

### Action taken (derived layer only)

`active_publinks` in `build_website_data.py` now also excludes
`publication_id ∈ _SUPERSEDED_PUB_IDS` (the set the builder already derives —
no new machinery). Effects, all in derived outputs: discovery
`skipped_edges` 9 → **0**; AUT-009 trail/search link the survivor PUB-0165
only; no other faculty/publication is affected (PUB-0166 is the sole
superseded record).

### Explicitly deferred (governance)

Canonical release files are immutable and were **not** edited: the release
publink row and PUB-0166's provenance record remain exactly as published
(asserted by regression check). Permanent cleanup — flagging/removing the
superseded publink in `publication_links.json` and restating the
`publication_count` basis (which by the documented semantics still counts
publinks rows excluding UNVERIFIED_ATTRIBUTION, superseded row included;
deliberately unchanged here) — belongs to the next governed content
amendment with a correction-history entry. The derived site data dump
`publinks.json` still carries the row for provenance; no template renders it
as a followable publication (faculty page lists only records present in
`pubs`).

## C. Presentation and interaction fixes

- **I95B-03** (`Site/src/pages/institutions/index.astro:32`): array
  interpolated directly rendered IDs back-to-back; now `.join(', ')`,
  matching line 60's existing pattern.
- **I95B-04** (`Site/src/pages/explore/index.astro`): step-group headings now
  carry `tabindex="-1"`; the Show-all handler moves focus to the group
  heading (`preventScroll`) before disabling the control. Button, expansion
  and `aria-expanded` behaviour otherwise unchanged.
- **I95B-05** (same file): new `scrollTrailIntoView()` (reduced-motion aware,
  mirroring the step-click handler) called after render on `?path=` deep-link
  load, on popstate with a path, and after Start. Plain `/explore/` (no path)
  still lands at scrollY 0 on the picker — verified live.
- **I95B-06** (`Scripts/builder_text.py` `short()` + builder discovery nodes
  + explore card): `short()` now cuts at the last word boundary inside the
  budget (identifiers such as FLD-EN-02 are included whole or dropped whole,
  never severed; trailing `,;:` stripped before the ellipsis). This is the
  shared display-truncation helper, so search subs/titles, field-guide
  details and question statements gain the same property — the regenerated
  diffs in those files are exclusively these boundary cuts. Discovery field
  nodes additionally carry `sub_full` (full scope text) only where truncated;
  the trail current-node card exposes it as the paragraph's `title`, with the
  canonical-page link remaining the full-text access path.

## Exact files changed

Hand-edited (5):

- `Scripts/build_website_data.py` — superseded-link exclusion; FLD↔FLD
  reverse discovery edges; `sub_full` node field
- `Scripts/builder_text.py` — `short()` word-boundary truncation
- `Site/src/pages/explore/index.astro` — focus preservation, heading
  tabindex, deep-link scroll, `sub_full` title
- `Site/src/pages/institutions/index.astro` — ID list join
- `Scripts/regression_iteration_99.py` — **new** focused regression suite

Regenerated by `build_website_data.py` (derived outputs only; no
`content/fields/*.md` churn, no `relations.json`/`publinks.json`/`pubs.json`
change):

- `Site/public/discovery-index.json` (edges 15,127; skipped 0)
- `Site/public/search-index/{claim,faculty,field,question,topic}.json`
  (word-boundary truncations; faculty shard loses PUB-0166)
- `Site/src/data/field_guides.json`, `Site/src/data/website-data-manifest.json`
  (hashes updated by the builder)

`Site/dist/` was rebuilt locally for validation (git-ignored build output).
`Reports/WEBSITE_VALIDATION_REPORT.md` regenerated byte-identical by the
validator (no diff). No other tracked file was modified; all pre-existing
untracked report folders and `Scripts/transfer_educational_layer_1_1.py` are
preserved untouched.
