# 01 — Independent Audit Inventory and Coverage

**Audit:** STAGE 5 Independent Comprehensive Content Audit
**Baseline:** `PHASE3-FREEZE-2026-12-12` (frozen at 2026-12-12T20:11:06)
**Inventory computed:** 2026-12-12 (this audit), directly from files — not copied from prior reports
**Method:** Python 3.11 enumeration of every JSON/JSONL/Markdown record in the project; SHA-256 verification of all 90 freeze-manifest files.

---

## 1. Baseline integrity (safeguard 1)

| Check | Result |
|---|---|
| Freeze manifest found | `Data/PHASE3_DATA_FREEZE_MANIFEST.json` |
| Files listed in manifest | 90 |
| Files hashed in this audit | 90 |
| SHA-256 matches | **90 / 90** |
| Mismatches | **0** |
| Missing files | **0** |
| Parent project `D:\ChE_MSc_Selection` | **not written to**; only read for context |
| Website `Site\` | **not written to**; website out of scope |
| Frozen project files | **not written to**; all audit output confined to `Reports/INDEPENDENT_CONTENT_AUDIT/` |

**Verdict:** the frozen baseline is intact. All audit products are additive and independently reviewable.

---

## 2. Actual inventory (recomputed from source files)

### 2.1 Taxonomy and vocabulary

| Entity | File | Actual count | Freeze-manifest count | Agreement |
|---|---|---:|---:|---|
| Domains | `Data/taxonomy/domains.json` | 9 | 9 | yes |
| Fields | `Data/taxonomy/fields.json` | 67 | 67 | yes |
| Indicative subfields (nested in fields) | `Data/taxonomy/fields.json` | 301 | 301 | yes |
| Topics | `Data/taxonomy/topics.json` | 248 | 248 | yes |
| Questions | `Data/taxonomy/questions.json` | 406 | 406 | yes |
| Methods (`MTH-`) | `Data/config/vocabularies.json` | 56 | 56 | yes |
| Technologies (`TEC-`) | `Data/config/vocabularies.json` | 14 | 14 | yes |
| Processes (`PRC-`) | `Data/config/vocabularies.json` | 10 | 10 | yes |
| Applications (`APP-`) | `Data/config/vocabularies.json` | 9 | 9 | yes |
| Scales | `Data/config/vocabularies.json` | 7 | — | reported |
| Field documents | `Global_Research_Taxonomy/fields/*.md` | 67 | 67 | yes |

Domains: `DOM-TF` Foundations and Transport Phenomena (6 fields), `DOM-RE` Reaction Engineering and Catalysis (7), `DOM-SE` Separation Processes and Unit Operations (9), `DOM-PS` Process Systems, Design and Control (7), `DOM-MA` Materials, Polymers and Product Engineering (8), `DOM-BI` Biotechnology, Pharmaceutical and Biomedical Engineering (7), `DOM-EN` Energy, Environment and Sustainability (9), `DOM-PI` Petroleum, Minerals and Heavy Process Industries (8), `DOM-EM` Emerging and Interdisciplinary Frontiers (6). `FLD-PI-09` is reserved and inactive, as recorded in `Data/taxonomy/version.json`.

### 2.2 Evidence registries

| Entity | File | Actual count | Manifest | Agreement |
|---|---|---:|---:|---|
| Sources | `Data/registry/sources.json` | 516 | 516 | yes |
| Claims | `Data/registry/claims.jsonl` | 1000 | 1000 | yes |
| Claim–source links | embedded in `claims.jsonl` | 1093 | 1093 | yes |
| Topics (per-domain files) | `topics_<DOM>.json` | 9 files | — | present |
| Relations | `Data/registry/relations.jsonl` | 585 | 585 | yes |
| Source crosswalk | `Data/registry/source_crosswalk.json` | present | — | present |

Claim type distribution (computed): `VERIFIED_FACT` 736, `QUANTITATIVE_EXTRACTED` 144, `INTERPRETATION` 99, `UNCERTAIN` 17, `ASSUMPTION` 3, `DERIVED` 1.
Claim confidence: HIGH 759, MEDIUM 228, LOW 11, N/A 2. **Claims with no source: 16** (audited individually).

Relation predicates (computed): `related_to` 279, `uses_method` 143, `employs_technology` 68, `serves_application` 68, `implemented_as` 15, `subset_of` 12. Every relation carries an empty `evidence` array (audited in deliverable 07).

Source tiers (computed): S1 107, S2 263, S3 71, S4 22, S5 47, S6 4, S7 1, S8 1. All 516 sources contain a DOI field (some carry the literal placeholder `DOI_NOT_AVAILABLE`).

### 2.3 Faculty, publications, coverage

| Entity | File | Actual count | Manifest | Agreement |
|---|---|---:|---:|---|
| Canonical faculty | `Data/faculty/faculty.json` | 101 | 101 | yes |
| Faculty–field links | `Data/faculty/faculty_field_links.json` | 488 | 488 | yes |
| Publications | `Data/publications/publications.json` | 219 | 219 | yes |
| Publication links | `Data/publications/publication_links.json` | 234 | 234 | yes |
| Derived evidence links | `Data/derived/evidence_links.json` | present | — | present |
| Derived research profiles | `Data/derived/research_profiles.json` | present | — | present |

Faculty–field tier distribution (computed): PRIMARY 168, SECONDARY 196, OCCASIONAL 124.
Evidence-strength distribution: `DIRECT_PRIMARY` 168, `CORROBORATED_SECONDARY` 119, `SINGLE_SECONDARY` 77, `INFERRED` 84, `INSUFFICIENT` 40.

**Coverage statistics independently recomputed from the 488 underlying links** (not copied from prior reports):

| Definition | Recomputed | Previously stated | Verdict |
|---|---:|---:|---|
| Fields with any-tier mapping | 63 | 63 | confirmed |
| Fields with PRIMARY or SECONDARY | 60 | 60 | confirmed |
| Fields with PRIMARY | 49 | 49 | confirmed |
| Fields with no mapping | 4 | 4 | confirmed |
| Fields without PRIMARY/SECONDARY | 7 | 7 | confirmed |

The four unmapped fields are `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`.
The seven fields without PRIMARY/SECONDARY are `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07`, `FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`.
These are *different definitions*, not interchangeable statistics; both sets are confirmed as stated.

### 2.4 Trends and issues

| Entity | File | Actual count | Manifest | Agreement |
|---|---|---:|---:|---|
| Trend signals | `Data/trends/trend_signals.json` | 22 | 22 | yes |
| Contradiction / evidence-gap issues | `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` | 30 | 30 | yes |

Trend signal dimensions: scientific activity 5, technological development 6, industrial relevance 6, unresolved challenge 2, enabling method 3. All 22 are `status: DOCUMENTED`, `analysis_type: QUALITATIVE_SYNTHESIS`, `quantitative_claim: false`.

---

## 3. Data relationships (dataset graph)

```
domains (9) ──< fields (67) ──< indicative subfields (301)
                    │
      ┌─────────────┼──────────────┬───────────────┐
      │             │              │               │
   claims        topics         questions      relations (585)
 (1000) ──source_ids──> sources (516)      │
      │                    │               ├─ uses_method        -> MTH (56)
      └─target_id-> field   └─fields[]      ├─ employs_technology -> TEC (14)
                                            ├─ serves_application -> APP (9)
   faculty (101) ──faculty_field_links (488)──> fields            ├─ related_to          -> field/other
        └──publication_links (234)──> publications (219)          └─ subset_of           -> field/subfield
   trend signals (22) ──source_ids──> sources; ──field_ids──> fields
   issues (30) ──source_ids──> claims; ──affected_entity──> field
```

Counts above are computed. Link integrity and dangling references are audited in `07_CROSS_DATASET_CONSISTENCY_AUDIT.md`.

---

## 4. Known inconsistencies identified before research began

1. **Field-document vs website divergence.** Byte-level SHA-256 comparison shows **27 of 67** canonical field documents differ from their website copies under `Site/src/content/fields/`: `FLD-EN-01/06/07/08/09`, `FLD-PI-01/02/04/05/06/07`, `FLD-RE-01/02/03/05/06/07`, `FLD-SE-01/03/05/07`, `FLD-TF-01/02/03/04/05/06`. Example: `FLD-EN-01.md` is 14,196 bytes canonically versus 14,327 on the site. Website is out of scope; this is recorded only to ensure the audit uses the **canonical taxonomy field documents**, not the website copies.
2. **Placeholder DOI values.** Sources `SRC-RE0023` and others carry `doi: "DOI_NOT_AVAILABLE"`; this is a placeholder, not a DOI. Audited in deliverable 04.
3. **Claim confidence vs evidence quality.** 16 claims have no registered source at all; several HIGH-confidence quantitative claims cite a single source whose locator says full text was not retrieved. Audited in deliverable 03.
4. **Source record `authors_or_org` placeholders.** At least `SRC-RE0023` has `NOT_STATED_IN_RETRIEVED_PAGE` although the publisher page supplies full authorship. Audited in deliverable 04.
5. **Status labels.** Field documents use `status: COMPLETE` while their own `coverage_notes` acknowledge unresolved evidence gaps. This is audited against the project's own definition of `COMPLETE` (ten Phase 1 quality gates), not treated as an automatic error.
6. **Trend maturity labels.** 11 distinct maturity strings are used across 22 signals; several mix categories (e.g. `laboratory/commercial mix`). Audited in deliverable 06.

---

## 5. Audit coverage and verification depth (reported separately)

| Category | Records | Examined | Coverage | Verification depth |
|---|---:|---:|---:|---|
| Field documents | 67 | 67 | 100% | Scientific-core review of every field: equations, definitions, assumptions, quantitative statements, scope and status frontmatter; targeted full-text checks for flagged items. **Not** a line-by-line proof of every sentence. |
| Claims | 1000 | 1000 | 100% | Registry-level evidence-quality review of every claim (source resolution, locator specificity, type/confidence coherence) plus external full-text verification of the highest-priority quantitative subset. **Not** full-text verification of all 1000. |
| Sources | 516 | 516 | 100% | CrossRef metadata verification via API for DOI-bearing sources; duplicate/placeholder/weak-status detection. Full-text verification only where a claim required it. |
| Faculty | 101 | 101 | 100% | Registry + structural + metadata verification; targeted external checks for ambiguous identities. |
| Publications | 219 | 219 | 100% | DOI/title/year duplicate and attribution checks; limited external verification. |
| Faculty–field mappings | 488 | 488 | 100% | Tier vs evidence-strength vs source-id coherence at registry level. |
| Trend signals | 22 | 22 | 100% | Source-resolution and maturity-defensibility review; targeted external checks. |
| Relations | 585 | 585 | 100% | Referential-integrity and predicate-consistency check. |
| Issues | 30 | 30 | 100% | Reconciliation against field docs and claim registry. |

**Honesty note:** "100% coverage" means every record in the category was examined. It does **not** mean each claim or source was verified against full text. Verification depth is stated per category above and again in the final report.

---

## 6. Deliverables produced

| # | File |
|---|---|
| 01 | `01_AUDIT_INVENTORY.md` |
| 02 | `02_SCIENTIFIC_CONTENT_AUDIT.md` |
| 03 | `03_CLAIM_LEVEL_AUDIT.csv` |
| 04 | `04_SOURCE_BIBLIOGRAPHIC_AUDIT.csv` |
| 05 | `05_FACULTY_AND_PUBLICATION_AUDIT.md` |
| 06 | `06_TREND_SIGNAL_AUDIT.md` |
| 07 | `07_CROSS_DATASET_CONSISTENCY_AUDIT.md` |
| 08 | `08_CORRECTION_PACKAGE.jsonl` |
| 09 | `09_UNRESOLVED_ISSUES_REGISTER.md` |
| 10 | `10_INDEPENDENT_AUDIT_FINAL_REPORT.md` |
| 11 | `AUDIT_MANIFEST.json` |

Supporting evidence (computed analysis artifacts, not deliverables): `_audit_inventory.py`, `_audit_struct.py`, `_audit_fields_extract.py`, `_audit_spotcheck.py`, `_inventory_analysis.json`, `_structure_analysis.json`, `_evidence/`.
