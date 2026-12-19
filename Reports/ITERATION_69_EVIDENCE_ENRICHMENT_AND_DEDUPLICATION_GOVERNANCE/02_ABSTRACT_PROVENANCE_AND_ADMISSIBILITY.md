# Abstract Availability and Provenance Audit (Workstream 2)

## Availability search (executed I69)

| Location searched | Abstracts for project publications? |
|---|---|
| Canonical `Data/publications/publications.json` (219 records) | **None** — schema has no abstract field (title/authors/journal/year/doi/type/label/status/notes only) |
| Internal repo `Data/publications/` | Same schema, no abstracts |
| Derived `Site/src/data/pubs.json` | None (identity notes only: Crossref/title-search verification text) |
| Source registry (`sources.json`, 519 records) | No publication abstracts — these are field-document sources disjoint from publication parents (I66); long text fields are verification notes (e.g. SRC-EM0003), not abstracts |
| Faculty records | Profile descriptions exist as mapping signals/labels, not publication abstracts |

**Admissible abstracts available: 0.** No external fetching was performed
(not authorized). Ambiguous queue cases therefore remain unresolved on
abstract evidence, exactly as the brief requires reporting.

## Admissibility policy (adopted for future enrichment)

Evidence tiers for proposition E1 ("publication discusses topic"):

| Tier | Evidence | Admissibility |
|---|---|---|
| T1 | Full text with traceable provenance (publisher/repository copy in project records, source ID + retrieval date) | Can support activation (with E2 attribution + independence) |
| T2 | Publisher/repository abstract with source URL/ID, retrieval date, exact DOI/title identity match, completeness noted (complete vs truncated) | Can support activation when combined per rules below; supports provisional alone |
| T3 | DOI-verified bibliographic metadata (Crossref title/authors) | Identity/attribution evidence; subject evidence limited to title |
| T4 | Publication title (recorded) | Discovery + supporting evidence as in I67–I69 rules |
| T5 | Faculty-profile research-area descriptions/labels | Discovery signal only; never per-publication topic evidence |
| T6 | Secondary summaries, search snippets, untraceable notes | **Inadmissible** for any status |

Rules: an abstract's existence never auto-promotes a mapping; T2 requires
recorded provenance fields (source, publisher/repository, retrieval date,
identity match basis, completeness, the specific topic claim supported,
ambiguity notes) stored alongside the mapping. Combinations: activation
requires (T1 or T2 subject evidence) + verified attribution + independence
≥2, **or** the existing title-based path (≥2 independent verified titles
discriminating scope) used in I68/I69. Discovery-only: any tier ≥T4 signal.
Provisional: single T1/T2-supported publication, or title-supported single.

## Consequence for I69 queue

With zero T1/T2 evidence in hand, the 6 returned-to-review cases stay
returned. Each register rationale already states what would resolve it
(e.g. PUB-0005 abstract/full text discriminating EM-18 synchronisation
scope from PS-05 coupling scope). No case was promoted on absence.
