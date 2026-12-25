# Data Dictionary — Integrated Phase 1–3 Knowledge Base

**Version:** 3.0 · **Date:** 2026-12-12 · **Taxonomy:** v1.0 (frozen) · **Vocabulary:** v1.1

This dictionary documents canonical entities, identifiers, relationships, status labels, evidence classifications and dataset formats. It is the schema reference for Phase 4; the site is a view of these files and never overrides them.

## 1. Canonical entities and ID prefixes

| Entity | Prefix / example | Authoritative file | Notes |
|---|---|---|---|
| Domain | `DOM-TF` | `Data/taxonomy/domains.json` | 9 top-level areas |
| Field | `FLD-TF-01` | `Data/taxonomy/fields.json` | 67 main content units; content in `Global_Research_Taxonomy/fields/` |
| Subfield | `SUB-TF-01-01` | `fields.json[].indicative_subfields` | 301 indicative subfields; internally structured under fields |
| Research topic | `TOP-TF-01` | `Data/taxonomy/topics.json` | May span fields via `field_ids` |
| Research question | `QST-TF-01` | `Data/taxonomy/questions.json` | `OPEN` / `PARTLY_ADDRESSED` |
| Method | `MTH-001` … `MTH-056` | `Data/config/vocabularies.json` | Kind: experimental / computational / analytical / theoretical / data-driven |
| Technology | `TEC-001` | `Data/config/vocabularies.json` | Engineered artefact; not a field |
| Industrial process | `PRC-001` | `Data/config/vocabularies.json` | Plant-scale operation |
| Application | `APP-001` | `Data/config/vocabularies.json` | Use case / value creation |
| Phase 1 source | `SRC-TF0001` | `Data/registry/sources.json` | 516 unique sources; metadata + verification status |
| Claim | `CLM-TF00001` | `Data/registry/claims.jsonl` | 1,000 atomic claim records; JSONL append-only |
| Relation | edge | `Data/registry/relations.jsonl` | Typed edges; no synthetic primary key |
| Faculty | `UT-001`, `SUT-001`, `AUT-001`, `W-AUT-016` | `Data/faculty/faculty.json` | 101 canonical IDs from parent; unchanged |
| Publication | `PUB-0001` | `Data/publications/publications.json` | 219 records; parent IDs preserved |
| Publication link | `PUB-####` ↔ faculty | `Data/publications/publication_links.json` | 234 links: 219 Primary + 15 Co-author |
| Faculty-field link | faculty ↔ field | `Data/faculty/faculty_field_links.json` | 488 edges with tier/confidence/evidence |
| Parent source (canonical) | `PSRC-0001` | `Data/registry/source_crosswalk.json` | Separate space from `SRC-####`; parent IDs retained as aliases |
| Trend signal | `TRD-0001` | `Data/trends/trend_signals.json` | 22 qualitative signals |
| Contradiction/gap | `ISS-0001` | `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` | 30 records |

## 2. Relationship types

`subset_of`, `related_to`, `uses_method`, `employs_technology`, `implemented_as`, `serves_application`, `cross_link`, `maps_to`, `evidenced_by`, `supports`, `contradicts`, `studied_by`. Edges store `from_id`, `relation`, `to_id`, `evidence[]`, `confidence`, `notes`. Relation endpoints must resolve to a registered entity or a documented retired alias.

## 3. Status labels

| Label | Applies to | Meaning |
|---|---|---|
| `COMPLETE` / `PARTIAL` | Field document front matter | Ten Phase 1 quality gates met / explicit evidence limitation remains |
| `OPEN` | Research question | Phase-1 synthesis recorded the question as unresolved on the evidence available and documented in this collection at that time; no answer to the specific question is documented in its linked sources/field synthesis. Not a statement of current scientific unresolvedness, a validated research gap, or absence of sources |
| `PARTLY_ADDRESSED` | Research question | Phase-1 synthesis recorded part of an answer documented in this collection, with no complete resolution recorded there; the remainder remained open as documented at synthesis time. Not a quantified proportion, not more sources than `OPEN`, and not a validated gap. Distinct from `PARTIAL` (field-document completeness, above) |
| `PRIMARY` | Faculty-field link | Publication-backed and coherent declared activity |
| `SECONDARY` | Faculty-field link | Credible distinct line but not central |
| `OCCASIONAL` | Faculty-field link | Declared-only, limited or single-signal |
| `UNVERIFIED` | Faculty-field link | Identity conflict or no citable evidence; no default assignment |
| `MAPPED` / `LIMITED` / `UNRESOLVED` | Faculty record | Has primary/secondary links / occasional only / none |
| `NO_PUBLICATION_RECORD` | Faculty record | No publication row in parent dataset; not inactivity |
| `DOCUMENTED` | Trend signal | Evidence-anchored qualitative synthesis |
| `UNRESOLVED`, `OPEN_QUESTION`, `ACCEPTED_EXCEPTION`, `RESOLVED`, `RESOLVED_WITH_PROVENANCE`, `OPEN_FOR_FUTURE_RESOLUTION` | Issue register | See authority policy §4 |

## 4. Claim and evidence classifications

Claim types: `VERIFIED_FACT`, `QUANTITATIVE_EXTRACTED`, `DERIVED`, `INTERPRETATION`, `ASSUMPTION`, `UNCERTAIN`.

Faculty evidence strength: `DIRECT_PRIMARY`, `DIRECT_OFFICIAL`, `CORROBORATED_SECONDARY`, `SINGLE_SECONDARY`, `INFERRED`, `INSUFFICIENT`. `DIRECT_PRIMARY` denotes a primary link derived from a publication-title match in the recorded publication sample with a canonical source reference, usually with declared/core-area corroboration recorded in the link's `signals` (see release `STATUS_SEMANTICS.md`, Stages 8 and 10); it does not by itself verify a sustained research programme in the field.

Confidence: `High`, `Medium`, `Low` — describes evidence quality for the mapping, **not** research or professor quality. In the derived website view, displayed confidence (`display_confidence`) caps thin publication-title-match primaries at `Medium` (Iteration 73 rule in `STATUS_SEMANTICS.md` Stage 10); the recorded `confidence` value is unchanged in release records and downloads.

Source tiers: `S1` primary peer-reviewed, `S2` review, `S3` textbook/reference, `S4` official institution/standards, `S5` government/inter-governmental, `S6` industrial/vendor/patent, `S7` scientific database/index, `S8` restricted science communication. Parent tiers `T1`/`T2` exist only in the source crosswalk.

Special sentinels: `DOI_NOT_AVAILABLE`, `NO_CITABLE_DATA_FOUND`, `INDUSTRY_CLAIMED`, `PREPRINT`.

## 5. File formats and conventions

- **Markdown + YAML front matter:** field documents, synthesis reports. Inline evidence markers are exactly `[CLM-XX#####]`; claim lists and parenthetical references use the same IDs without brackets.
- **JSON:** entities, registries, summaries, manifests. UTF-8, 2-space indentation.
- **JSONL:** `claims.jsonl`, `relations.jsonl` — one JSON object per line, append-only.
- **CSV:** none used.
- Parent source IDs are preserved as aliases; canonical `PSRC-####` IDs never collide with Phase 1 `SRC-####` IDs.
- Freeze manifest at `Data/PHASE3_DATA_FREEZE_MANIFEST.json` records SHA-256 checksums of authoritative files.

## 6. Definition of coverage (reconciled in Phase 3)

| Metric | Definition | Value |
|---|---|---:|
| Total taxonomy fields | `fields.json` length | 67 |
| Fields with any valid mapping | ≥1 faculty-field link of any tier | 63 |
| Fields with primary mapping | ≥1 `PRIMARY` link | 49 |
| Fields with secondary but no primary | `SECONDARY` present, `PRIMARY` absent | 11 |
| Fields occasional-only | `OCCASIONAL` present, no `PRIMARY`/`SECONDARY` | 3 |
| Fields with no valid mapping | no link of any tier | 4 |
| PRIMARY+SECONDARY-only view | stricter representation basis | 60 represented / 7 unrepresented |

Counts describe the three-university parent evidence set. They are not measures of field importance, university quality or global scientific coverage.

## 7. Authority hierarchy

See `Data/EVIDENCE_AUTHORITY_POLICY.md`. In brief: JSON registries are authoritative for IDs and numbers; source registry for metadata; field Markdown for interpretation; contradiction register for unresolved items; the website is a read-only view of the frozen release.
