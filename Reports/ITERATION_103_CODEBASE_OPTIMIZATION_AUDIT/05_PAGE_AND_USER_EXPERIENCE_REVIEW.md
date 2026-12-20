# 05 — Page and user-experience review

Basis: 35 Astro page templates + built output (3,023 HTML pages),
template sizes, purpose statements from each page’s own title/
description, internal-link evidence from `validate_website`
(164,981 links checked, 0 broken), and the platform identity from
Iteration 102/99: a **research-landscape exploration platform** —
traversal (explore), comparison, evidence inspection and record pages —
not a textbook, encyclopedia, course or faculty directory. **No web
analytics exist in the repository**, so traffic-based judgements are
impossible and were not attempted; low built-page count is never used
below as evidence of low value. (One judgement uses measured template
and payload size only, as rendering-cost proxy.)

## Preserve (core exploration platform — no change proposed)

| Area | Templates | Built pages | Why preserve |
|---|---|---:|---|
| Home (`/`) | `index.astro` 138 lines | 1 | Entry point; domain/field counts derived from data |
| Explore (`/explore/`) | 316 lines | 1 | The signature traversal experience; I99 deep-link/focus fixes live here |
| Compare (`/compare/`) | 826 lines | 1 | Side-by-side record comparison + shortlist sink; unique purpose |
| Search (`/search/`) | 697 lines | 1 | Faceted discovery over 3,019 records — the alternate entry to explore |
| Evidence (`/evidence/`) | 386 lines | 1 | Claim/source inspection with verification-depth legend; trust surface |
| Fields (`/fields/<id>/`, `/taxonomy/`, `/domains/<id>/`) | 295 + 118 + 79 lines | 68 + 1 + 10 | Canonical field documents (67) — the collection’s core |
| Faculty (`/faculty/<id>/`, index, `/institutions/`) | 224 + 132 + 79 | 102 + 1 + 1 | Researcher pages with tiered, evidence-labelled mappings; institutions coverage is a transparency surface, not a directory |
| Publications/claims/sources/questions/topics/subfields/methods/technologies/trends (record + index templates) | 71–249 lines each | 218 / 1,005 / 521 / 407 / 249 / 302 / 67 / 15 / 23 | Record pages are the evidence substrate every journey ends at; indexes are their entry points |
| Guides (`/guides/<slug>/`) | 80 + 69 | 23 | Educational layer teaching method use — distinct from record pages |
| Methodology, About | 193 + 76 | 1 + 1 | Evidence semantics (tiers, verification depth, confidence caps) and limitations — the honesty contract of the platform |
| Datasets & exports (`/datasets/`) | 61 | 1 | Inventory of downloads with formats/licensing — the only page that explains the download payloads |

## Preserve but simplify (maintenance, not removal)

- **Compare (C-07):** preserve the page and its shard payload; extract
  its 43,199 B inline script to a `src/scripts/` module so the logic is
  type-checked and separately reviewable. The page’s cost driver is
  template size, not purpose overlap.
- **Search (C-07):** same treatment for its 37,687 B inline script.
  Search and Explore overlap in *intent* (both start discovery) but
  differ in interaction model — faceted text search over all record
  types vs graph traversal from a seed record — proven by their
  distinct data inputs (search shards vs discovery graph) and I95–I99
  journey evidence. Consolidating them would destroy one of the two
  documented entry modes. **Keep both.**
- **Evidence:** 12,580 B inline script is proportionate; no action
  beyond the optional C-07 extraction if compare/search extraction
  establishes the pattern cheaply.

## Consolidation candidates — assessed, none recommended

| Candidate | Assessment |
|---|---|
| Applications (52 lines) + Processes (57 lines) → into Taxonomy | Both are small vocabulary-facet indexes (application areas; industrial processes) linking each term to its fields. They are cheap, distinct axes, and linked from field pages. Merging would save two tiny templates at the cost of two vocabulary entry points. **Preserve as-is.** |
| Domains index + Taxonomy (fields browse) | Domain pages are the 9-domain grouping above the 67 fields; taxonomy is the flat field browse. Different grains, both linked. **Preserve.** |
| Datasets page vs Downloads files | The page is the *documentation* of the files (formats, record counts, licensing, DOI caveats); deleting it would orphan 14 download artifacts unexplained. **Preserve.** |
| Claims (no index template) | 1,005 claim pages are reached via fields/evidence/search by design; there is no orphan index to retire and none proposed. |

## Removal candidates

**None.** Every template maps to a distinct route with inbound internal
links (validator: 0 broken of 164,981), and every built section carries
record content derived from the canonical release. The thinnest
surfaces by template size (subfields index 25 lines, technologies
index 28, topics index 34) are thin because they are simple indexes
over rich record pages — content depth lives in the generated record
pages, not the index markup. No page is a textbook/encyclopedia/
course/directory impostor: faculty pages explicitly grade and qualify
mappings rather than listing people, and guides teach method use
rather than restating records. Any future removal would require
evidence this audit does not have (analytics, user research) plus
owner approval against the platform identity.

## Mobile / loading notes (measured proxies only)

- Shipped JS per top page is small (dist inline script residue
  250–1,224 B on home/compare/search/evidence/explore; chunked modules
  ≤26.5 KB) — rendering cost is JSON payload (C-06), not code weight.
- Explore page HTML is intentionally large (102,827 B built file) due
  to the embedded picker shell; its data arrives as the 2.47 MB
  discovery JSON — the C-06 split candidate targets exactly this.
- No horizontal-overflow or responsive regression evidence was sought
  in this read-only audit (I99 verified 390×844 live); the dead-CSS
  removal (D-01) touches no responsive rules except the already-dead
  `.header-meta` media variant, and needs a mobile spot-check anyway.
