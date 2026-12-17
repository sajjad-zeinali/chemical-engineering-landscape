# Evidence and Source Review — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` (immutable) / successor `CONTENT-RELEASE-1.3`
**Review date:** 2026-12-16

---

## 1. Method

This review assesses the evidence and provenance layer: the distinction between scientific statements, audit assessments, evidence statuses, and source records; claim statuses, confidence, attribution, and provenance; and the integrity of source records. No claim status, confidence, attribution, or provenance was altered merely to make the site appear more complete.

**Counts verified against the actual data (not assumed):**

| Metric | Verified value | Source |
|--------|----------------|--------|
| Domains | 9 | `Data/taxonomy/domains.json` |
| Fields | 67 | `Data/taxonomy/fields.json` |
| Indicative subfields | 301 | summed from `fields.json[].indicative_subfields` |
| Topics | 248 | `Data/taxonomy/topics.json` |
| Research questions | 406 | `Data/taxonomy/questions.json` |
| Methods | 56 | `Data/config/vocabularies.json` |
| Technologies | 14 | `Data/config/vocabularies.json` |
| Processes | 10 | `Data/config/vocabularies.json` |
| Applications | 9 | `Data/config/vocabularies.json` |
| Trends / trend signals | 22 | `Data/trends/trend_signals.json` |
| Claims | 1,000 | `Data/registry/claims.jsonl` |
| Sources | 516 | `Data/registry/sources.json` |
| Relations | 585 | `Data/registry/relations.jsonl` |
| Faculty | 101 | `Data/faculty/faculty.json` |
| Publications | 219 | `Data/publications/publications.json` |

All counts match the release documentation and the site's `meta.json` (tracking `CONTENT-RELEASE-1.3` after the IS-003 fix).

## 2. Claim and source classifications preserved

The exact distinction is maintained between:

- **Scientific statements** — field-page prose and claim records.
- **Audit assessments** — claim evidence-status overlay (`VERIFIED_WITH_QUALIFICATIONS`, `PARTIALLY_SUPPORTED`, `UNSUPPORTED`, etc.) and `NO_CITABLE_DATA_FOUND` sentinels.
- **Evidence statuses** — `DIRECT_PRIMARY`, `DIRECT_OFFICIAL`, `CORROBORATED_SECONDARY`, `SINGLE_SECONDARY`, `INFERRED`, `INSUFFICIENT` for faculty; claim types `VERIFIED_FACT`, `QUANTITATIVE_EXTRACTED`, `DERIVED`, `INTERPRETATION`, `ASSUMPTION`, `UNCERTAIN`.
- **Source records** — `sources.json` with tier (S1–S8), year, DOI status.

No claim status, confidence, attribution, or provenance was altered to improve apparent completeness. Partially supported, qualified, and gap records are shown as such, never upgraded to fully verified.

## 3. Source integrity finding: IS-003 (corrected in release 1.3)

**Defect:** 21 topic→source and question→source references pointed to six source IDs with no record in `sources.json` (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020). These IDs appeared nowhere else (no claims, no field pages, no crosswalk).

**Correction:** Successor release `CONTENT-RELEASE-1.3` removed all 21 dangling references (9 topics, 12 questions). No source records were fabricated (no evidence exists to reinstate them). Correction recorded as `CORR-0021` in `CORRECTION_HISTORY.jsonl`.

**Post-correction verification:** 0 dangling topic→source references, 0 dangling question→source references. Topic pages that lose all sources gracefully render "No source is registered for this topic in the current release."

## 4. Relationship integrity

A full relationship-integrity scan of all 585 relation edges, using the complete entity set (fields, subfields, topics, questions, sources, methods, technologies, processes, applications, domains), found **zero** relation endpoints that fail to resolve. All `from_id`/`to_id` values resolve to a registered entity.

Relation types used: `related_to`, `implemented_as`, `serves_application`, `uses_method`, `employs_technology`, `subset_of`. (Note: `relations.jsonl` contains no topic→source edges; topic→source linkage is carried by `topics[].source_ids` / `questions[].source_ids`.)

## 5. Faculty and publication attribution preserved

- 101 faculty profiles; 219 publications; 234 publication–faculty links (219 Primary + 15 Co-author); 488 faculty–field links.
- Attribution discipline maintained: no research ownership or publication attribution inferred without sufficient evidence. Uncertain attribution (e.g., PUB-0113/SUT-019) is explicitly marked `UNVERIFIED` and excluded from active statistics, as established in CONTENT-RELEASE-1.2 corrections PC-0009/PC-0010.
- Publication links preserve authorship status on all 219 derived publications (PC-0010).

## 6. Contradictions and gaps preserved (not silently resolved)

The following genuine contradictions and dated records are explicitly preserved in field pages and the contradiction register (30 records):

- FLD-EN-08: waste-to-energy denominator contradiction (UNEP/ISWA collected-waste basis vs. Eurostat total-generated basis); no single global WtE rate asserted.
- FLD-PI-08: Haber–Bosch condition disagreement (~450 °C/10 MPa vs. 350–550 °C/100–450 bar); dated 1995 US sulfuric-acid snapshot not merged with 2024 sulfur figure.
- FLD-MA-01: Flory–Huggins $\chi$ treated as composition/temperature/method-dependent; no single numeric $\chi$ asserted.
- FLD-PI-08 / FLD-PS: solvometallurgy TRL 3–4 explicitly marked source-assigned, not an intuition.

## 7. Evidence and provenance verdict

**Evidence and provenance integrity: `PASS`**

The distinction between scientific statements, audit assessments, evidence statuses, and source records is exact and preserved. Claim statuses, confidence, attribution, and provenance were not altered to improve apparent completeness. The IS-003 dangling-reference defect was corrected through a documented successor release (1.3) without fabricating sources. Relationship integrity is clean (zero dangling endpoints).
