# 07 — Cross-Dataset Consistency Audit

**Scope:** the complete relationship graph between fields/subfields, claims/sources, topics/questions, methods/technologies/processes/applications, field documents, faculty/publications, faculty–field links, trend signals and contradiction records.
**Method:** independent referential-integrity computation over all entities, plus reconciliation of all published coverage statistics and frontmatter counts.

## 1. Referential integrity — summary

| Relationship | Records | Dangling references | Status |
|---|---:|---:|---|
| Relations (all predicates) | 585 | **0** | `PASS` |
| Claim → target entity | 1000 | **0** | `PASS` |
| Claim → source | 1301 links | **0** | `PASS` |
| Source → field | 516 records | **0** | `PASS` |
| Trend → source | 60 links | **0** | `PASS` |
| Trend → field | 43 links | **0** | `PASS` |
| Faculty–field links | 488 | **0** | `PASS` |
| Publication links | 234 | **0** | `PASS` |
| Issue → claim/source/entity | 30 | 1 retired alias (see §4) | `PASS_WITH_QUALIFICATIONS` |

No duplicate entity IDs exist in fields, sources, claims, faculty, publications or trend signals.

## 2. Relation predicates

| Predicate | Count | Endpoint integrity |
|---|---:|---|
| `related_to` | 279 | all endpoints resolve |
| `uses_method` | 143 | all → `MTH-*` resolve in vocabulary |
| `employs_technology` | 68 | all → `TEC-*` resolve |
| `serves_application` | 68 | all → `APP-*` resolve |
| `implemented_as` | 15 | all endpoints resolve |
| `subset_of` | 12 | all → `SUB-*` resolve; no parent mismatch |

All 585 relations carry an empty `evidence` array and uniform `confidence: DOCUMENTED`. This is internally consistent but means the relations are **assertions without item-level citation** — they should not be read as independently evidenced links. `PASS_WITH_QUALIFICATIONS`.

## 3. Claim graph

- 1000 claims, 1301 claim→source links, 16 claims with no source.
- Target kinds: 839 field, 143 subfield, 18 topic. All resolve. The 161 non-field targets are legitimate taxonomy entities, **not** misclassification — but a reader expecting every claim to target a field should be told this explicitly.
- The freeze manifest records `claim_source_links: 1093`, while direct enumeration of both the master file and all nine per-domain files yields **1301** (identical source_ids in both). This is a confirmed count error in `Data/PHASE3_DATA_FREEZE_MANIFEST.json` and the derived `Site/src/data/meta.json`. Because manifest files are frozen and the website is out of scope, this is recorded as a proposed correction only. **Category A (metadata).**

## 4. Contradiction / evidence-gap register

- 30 records; statuses: UNRESOLVED 6, OPEN_QUESTION 2, RESOLVED_WITH_PROVENANCE 3, ACCEPTED_EXCEPTION 11, RESOLVED 7, OPEN_FOR_FUTURE_RESOLUTION 1.
- 15 `affected_entity` values are descriptive scopes (e.g. "16 claim records", "Faculty coverage", "Phase 1 registries") rather than entity IDs. These are intentional aggregate scopes, not broken references. `PASS_WITH_QUALIFICATIONS` — they are not machine-resolvable.
- `ISS-0014` cites `SRC-RE0020`, which no longer exists in `sources.json`. The issue itself explains that this is a **retired alias** canonicalized to `SRC-BI0056`. This is documented provenance, not a defect. `PASS`.
- Several issues attach to fields with `PARTIAL` status (`FLD-BI-07`, `FLD-EN-08`, `FLD-RE-05`, `FLD-SE-07`); the register is consistent with those status labels.

## 5. Field-document frontmatter vs registry

**30 of 67 field documents** have a `claim_count` or `source_count` frontmatter value that does not match the registry under the strict definitions (`target_id = field`; `source.fields[] contains field`):

| Definition compared | Mismatches |
|---|---:|
| `claim_count` vs claims with `target_id = field` | 16 |
| `source_count` vs sources listing the field | 14 |

Examples: `FLD-BI-07` doc claim_count 18 vs 26 registry-targeted claims; `FLD-TF-06` 11 vs 1; `FLD-TF-04` 12 vs 4; `FLD-MA-04` 13 vs 2; `FLD-SE-03` source_count 6 vs 10; `FLD-PI-07` 13 vs 17.

No single alternative definition (claims cited in the document, claims targeting the field's subfields, or their union) reproduces all 67 values. For example `FLD-MA-01` frontmatter 4 equals cited-and-field-targeted claims, while `FLD-MA-02` frontmatter 12 exceeds the 3 field-targeted claims and appears to include subfield-targeted claims.

**Finding:** the frontmatter counts are not reliably reproducible from the registry and their definition is undocumented. `NEEDS_CORRECTION` (metadata). This does not affect the scientific content, but a reader cannot trust these numbers. Proposed action: declare the definition explicitly (recommended: "claims cited in this document" and "sources cited in this document") and recompute all 67; or align to `target_id = field` and correct the 30 values.

## 6. Numerical cross-field conflicts

| Quantity | Field A | Field B | Assessment |
|---|---|---|---|
| Modern seawater RO specific energy | `FLD-SE-05`: ≈1.8 kWh m⁻³ | `FLD-EN-07`: 2.5–4.0 kWh m⁻³ membrane step; 3.5–4.5 kWh m⁻³ real plants | **Unreconciled.** Both sourced; no shared salinity/recovery/system-boundary definition stated. Category B. |
| Haber–Bosch conditions | `FLD-PI-08`: ~450 °C / 10 MPa | `FLD-PI-08` (same doc, preserved contradiction): 350–550 °C / 100–450 bar | Correctly preserved as `ISS-0002`; `PASS`. |
| Waste treatment shares | `FLD-EN-08`: Eurostat 25.2% incinerated / 43.3% prepare-for-reuse-recycle | `FLD-EN-08`: UNEP/ISWA ~15% collected / different denominator | Correctly preserved as `ISS-0001`; `PASS`. |
| Scale-up impeller exponent | `FLD-SE-08` reports published disagreement | `ISS-0005` preserves it | `PASS`. |
| Solution–diffusion model validity | `FLD-SE-05` preserves debate | `ISS-0006` preserves it | `PASS`. |

The project's contradiction-preservation practice is a genuine strength and is confirmed by independent inspection. The RO energy conflict is the only numeric conflict found that is **not** registered in the contradiction register.

## 7. Coverage statistics recalculation

| Statistic | Recalculated | Stated | Verdict |
|---|---:|---:|---|
| 63 fields with any-tier mapping | 63 | 63 | `PASS` |
| 60 fields with PRIMARY or SECONDARY | 60 | 60 | `PASS` |
| 49 fields with PRIMARY | 49 | 49 | `PASS` |
| 4 fields with no mapping | 4 | 4 | `PASS` |
| 7 fields without PRIMARY/SECONDARY | 7 | 7 | `PASS` |

These were recomputed twice independently (auditor and faculty subagent) directly from the 488 links and 67 field IDs. The definitions are distinct and correctly reported; no interchange of definitions was found in the source files.

## 8. Status-label consistency

- 63 field documents `status: COMPLETE`, 4 `PARTIAL` (`FLD-BI-07`, `FLD-EN-08`, `FLD-RE-05`, `FLD-SE-07`). Each `PARTIAL` has an evidence-gap record; confirmed.
- Several `COMPLETE` documents acknowledge unresolved gaps in `coverage_notes`; this is consistent with the project's stated "ten quality gates met" definition but not with a lay reading of "complete". Category B qualification recommended.
- 22/22 trend signals `status: DOCUMENTED`. After audit, 1 is UNSUPPORTED and 4 WEAKLY_SUPPORTED — the `DOCUMENTED` label conflates "a record exists" with "the record is supported". Category B.
- Claim `claim_type: VERIFIED_FACT` is used 736 times; 255 claims receive `PARTIALLY_SUPPORTED` in this audit. The registry type is a **self-description**, not an audit outcome — confirmed. Category B.

## 9. Disposition

| Finding | Category | Action |
|---|---|---|
| Claim-source-link count 1093 → actual 1301 in freeze manifest and site meta | A | Correct manifest count; do not alter frozen file directly — use correction package |
| 30 field-document frontmatter count mismatches | A/B | Publish definition and recompute; preserve originals |
| `FLD-SE-05` ↔ `FLD-EN-07` RO energy conflict | B | Add boundary note or register as a new contradiction |
| 585 relations with empty evidence arrays | B | Describe as assertions, not evidence-backed links |
| 161 claims targeting subfields/topics | B | Document target-kind distribution in user-facing material |
| 15 aggregate issue scopes not machine-resolvable; `ISS-0014` retired alias | — | `PASS_WITH_QUALIFICATIONS`; no change required |
| All other referential integrity checks | — | `PASS` |

**Overall cross-dataset integrity: `PASS_WITH_QUALIFICATIONS`.** The graph is structurally sound; the defects are in published counts, count definitions, and one unregistered numeric conflict.
