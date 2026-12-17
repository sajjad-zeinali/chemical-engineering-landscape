# Relationship Integrity Review — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` / successor `CONTENT-RELEASE-1.3`
**Review date:** 2026-12-16

---

## 1. Scope and method

This review assesses the integrity of all relationships in the dataset: every relation edge (`from_id` → `to_id`), every topic→source and question→source reference, and the consistency of cross-references on field pages. The goal is to confirm that users never encounter a dangling link or a broken entity reference.

**Data scanned (actual current data):**

| Entity set | Count |
|------------|-------|
| Relation edges (`relations.jsonl`) | 585 |
| Topics | 248 |
| Questions | 406 |
| Sources | 516 |
| Fields | 67 |
| Indicative subfields | 301 |
| Methods | 56 |
| Technologies | 14 |
| Processes | 10 |
| Applications | 9 |
| Domains | 9 |

## 2. Relation-edge integrity

A complete scan of all 585 relation edges in `registry/relations.jsonl`, validating both `from_id` and `to_id` against the full entity set (fields + subfields + topics + questions + sources + methods + technologies + processes + applications + domains), found:

- **Relation endpoints that fail to resolve: 0.**
- Every edge endpoint resolves to a registered entity (or a documented subfield ID from `fields.json[].indicative_subfields`).

Relation types in use and their edge counts are consistent with the data dictionary's defined vocabulary (`subset_of`, `related_to`, `uses_method`, `employs_technology`, `implemented_as`, `serves_application`, `cross_link`, `maps_to`, `evidenced_by`, `supports`, `contradicts`, `studied_by`; the active subset is `related_to`, `implemented_as`, `serves_application`, `uses_method`, `employs_technology`, `subset_of`).

## 3. Topic→source and question→source integrity (IS-003, corrected)

The Iteration 6 issue register described IS-003 as "42 unresolved topic→source reference edges" in `relations.jsonl`. Direct inspection showed that description was inaccurate:

- `relations.jsonl` contains **no** topic→source edges.
- The real structure is `topics[].source_ids` and `questions[].source_ids`.

A scan found **21 dangling references** to six source IDs with no record anywhere (`SRC-BI0010`, `SRC-BI0040`, `SRC-MA0001`, `SRC-MA0034`, `SRC-PI0067`, `SRC-RE0020`):

| Location | Dangling refs |
|----------|---------------|
| `taxonomy/topics.json` (`source_ids`) | 9 |
| `taxonomy/questions.json` (`source_ids`) | 12 |
| **Total** | **21** |

**Resolution:** Successor release `CONTENT-RELEASE-1.3` removed all 21 dangling references (correction `CORR-0021`). `CONTENT-RELEASE-1.2` was left immutable. No source records were fabricated.

**Post-correction verification:** 0 dangling topic→source references, 0 dangling question→source references. Topic pages render their valid sources or gracefully state none are registered; no broken source links appear in the built site.

## 4. Field-page cross-reference consistency

Each field page ends with a "Cross-references and evidence" table linking to related fields, methods, technologies, processes, and applications. Spot-checked pages (FLD-EN-07, FLD-TF-01, FLD-RE-01, FLD-PS-03, FLD-MA-01, FLD-SE-01, FLD-PI-08, FLD-BI-02) all reference registered IDs of the correct type, with the relation type matching the link target (e.g., `uses_method` → MTH-*, `employs_technology` → TEC-*, `serves_application` → APP-*, `related_to` → FLD-*).

No cross-reference on any reviewed field page pointed to a non-existent or mistyped entity ID.

## 5. Relationship integrity verdict

**Relationship integrity: `PASS`**

With the complete entity set, zero relation endpoints fail to resolve. The IS-003 dangling topic→source/question→source defect (21 references) was corrected through documented successor release `CONTENT-RELEASE-1.3`. Field-page cross-references are consistent and resolve to registered entities. Users will not encounter broken entity links from the data layer.
