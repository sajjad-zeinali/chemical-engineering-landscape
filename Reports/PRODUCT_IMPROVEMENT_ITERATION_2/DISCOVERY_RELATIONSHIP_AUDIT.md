# Discovery Relationship Audit — Iteration 2

Only relationships present in the authoritative `CONTENT-RELEASE-1.2` are used for discovery links. No similarity-based inference was added.

## 1. Direct authoritative relationships

| Relationship | Source field(s) | Used in Explorer as | Caveat |
|---|---|---|---|
| Field → related field / method / technology / topic | `relations.json` (585 edges from `FLD-*`) | `rels.fields` | Only targets with canonical routes (`FLD`, `MTH`, `TEC`, `TOP`) are linked. `APP`, `PRC`, `SUB` targets are not offered as links |
| Faculty → field | `faculty_field_links.json` (488 tiered links) | `rels.fields`, domain/institution facets | All tiers retained; tier/confidence remain on the canonical pages |
| Publication → faculty | `publication_links.json` (234 links) | `rels.faculty`, institution facet | Only non-excluded links; the single unverified link is excluded |
| Claim → source | `claims.source_ids` (1,301 links) | `rels.sources` | 16 claims deliberately have no source and are labelled evidence-gap records |
| Topic → field / questions / sources | `topics.json` | `rels.fields/questions/sources` | All 248 topics carry `field_id`; 247 carry sources |
| Trend → domain / fields / sources | `trends.json` | `domains`, `rels.fields/sources` | All signals are qualitative; no growth claim is inferred |
| Source → fields / claims | `sources.fields`; reverse of claim `source_ids` | `fields`, `rels.fields/claims` | Source claims are capped at 8 links per index record |
| Question → topic / sources | `questions.json` | `rels.topics/sources` | Status verbatim from release |

## 2. Derived, explicitly labelled relationships

| Relationship | Derivation | How it is presented |
|---|---|---|
| Field → publications | `field → faculty` (links.json) then `faculty → publication` (active publinks.json) | Capped at 6 publication IDs in `rels.publications`; result cards label these as ordinary publication links, and the field detail page uses the existing faculty-explorer filter "Researchers mapped to this field" so the two-hop nature is visible |
| Domain → faculty / publications | Via field domains of validated links | Used only as facet values, never as an asserted direct relationship |
| Method / technology → fields | Reverse of `relations.json` field-origin edges | Used as facet context, not as a new research claim |
| Claim targeting `SUB-*` → parent field | `SUB-SE-01-01` → `FLD-SE-01` by canonical ID structure | Domain facet and field context; no subfield route is invented |

## 3. Relationships deliberately not shown

- A field-to-field link based on shared words or co-occurring text.
- The PUB-0113 ↔ SUT-019 attribution: it remains on the publication and faculty pages as `UNVERIFIED_ATTRIBUTION` with its exclusion note, but contributes **no** active researcher link, institution facet or publication count.
- Clickable DOI links from search results. DOI status is shown as a badge only; the canonical detail page decides whether a DOI is linkable (`REAL_DOI` + value).
- Any claim that a trend is supported when its classification is `UNSUPPORTED` (TRD-0009) or weakly supported.

## 4. Evidence integration behaviour

- Claim result cards show the claim audit status badge with its canonical code, plus links to up to two cited sources. Their destination is the Evidence Explorer filtered to that claim, where all sources and qualifications remain visible.
- Source result cards show tier and DOI status; "Claims:" links lead to the canonical claim view in the Evidence Explorer.
- Publication result cards show authorship and DOI status; the no-source/unverified note is rendered only where the data supports it.
- The Evidence Explorer was not made dependent on the new index; it still renders every section from the derived release data and offers a reciprocal link to the Research Explorer.

## 5. Negative verification executed

Browser checks confirmed that PUB-0113 displays "Attribution unverified — no active researcher link is shown" and `AUTHORSHIP_UNVERIFIABLE`; TRD-0009 displays `UNSUPPORTED`; CLM-SE00004 displays `PARTIALLY_SUPPORTED`; an evidence-gap claim displays "no source is cited"; and no result card contains a `doi.org` link.
