# 04 — Faculty Reconciliation Report (Stage C)

**Correction:** `PC-0008` (`CATEGORY_B_IMPORTANT`)
**Canonical authority:** `faculty/faculty_field_links.json` — the canonical relationship matrix. Stage 5.1 (`CORR-0018`, `CORR-0019`) explicitly synced `faculty.json` tier arrays from that table; `DATA_AND_WEBSITE_ARCHITECTURE.md` and `06_DEPENDENCY_IMPACT_REPORT.md` confirm this architecture. The link table is authoritative for tier, confidence, evidence and provenance; array-only `signals` metadata was preserved.

---

## 1. Independently adjudicated cases — all 75

| Category | Count | Authoritative resolution |
|---|---:|---|
| Incorrect confidence + missing `audit_note` | 52 | Array confidence set to link value (Medium); audit note copied from canonical link |
| Missing `audit_note` only | 16 | Audit note copied from canonical link |
| Incorrect array membership (entry in `primary_fields` while canonical tier = SECONDARY) | 7 | Entry moved to `secondary_fields`; no tier value invented |
| Stale array entry / missing array entry / duplicate | 0 | None found |
| **Total** | **75** | All adjudicated; none left unresolved |

Full per-case detail: `03_FACULTY_RELATIONSHIP_RECONCILIATION.csv`. **81 array-level changes** were applied (75 cases plus additional field-level synchronisations), plus one recomputed `publication_count`. All changes are in `_c_changes.jsonl`.

The seven array-membership cases are the `downgraded` mappings from Stage 5.1: the link table had already moved them to SECONDARY while the profile arrays still placed them in `primary_fields`. No new evidence was required — the Stage 5.1 adjudication is the documented basis. `SUT-019/FLD-PI-01` was additionally stripped of `PUB:PUB-0113` evidence under `PC-0009`.

No case required deleting a relationship or promoting a tier. No uncertain case remained unresolved.

## 2. Recalculated counts from canonical records

| Measure | 1.1 baseline | 1.2 recomputed | Change |
|---|---:|---:|---|
| Faculty | 101 | 101 | none |
| Faculty–field mappings | 488 | 488 | none |
| PRIMARY | 161 | 161 | none |
| SECONDARY | 203 | 203 | none |
| OCCASIONAL | 124 | 124 | none |
| Fields with any / PRIMARY / PRIMARY+SECONDARY mapping | 63 / 48 / 60 | 63 / 48 / 60 | none |
| Active publication links (Primary) | 219 | 218 | −1 (`PUB-0113` excluded) |
| SUT-019 `publication_count` | 3 | 2 | −1 |
| Institution publication counts (UT/SUT/AUT) | 79 / 55 / 85 | 79 / 54 / 85 | SUT −1 |
| Faculty with no publication record | 4 | 4 | none |

The expected mapping baseline (488 / 161 / 203 / 124) was **not forced** — it emerged from the canonical records and is unchanged because no mapping tier was altered by Stages B–C.

## 3. Deterministic regeneration

Rather than hand-patching individual arrays, all faculty arrays were rebuilt from the canonical link table with the link's `tier`, `confidence`, `evidence_strength`, `evidence`, `source_ids`, `rationale`, `unresolved` and `audit_note`; array-only `signals` were retained. Post-sync check: **0** tier/array-membership mismatches remain.

Regenerated from canonical links: `faculty/field_coverage.json`, `faculty/institution_coverage.json`, `faculty/mapping_summary.json`. `faculty/cross_institution_comparison.json` (field-level representation) required no change. No new mapping was created and no canonical ID changed.

## 4. Limitations

- The canonical link table itself was not modified in Stage C except for the already-adjudicated PUB-0113 evidence withdrawal in Stage B; its correctness rests on Stage 5.1 adjudication and Stage 5.2 audit, not on new external verification.
- 68 retained Medium-confidence PRIMARY mappings still rest on weak publication anchors; that evidence limitation is addressed separately in Stage E and remains visible via `audit_note`.
- Structural synchronisation is not proof of scientific sufficiency.

**Evidence:** `_c1_sync.py`, `_c_changes.jsonl`, `03_FACULTY_RELATIONSHIP_RECONCILIATION.csv`, `_c_summary.json`, `_c2_coverage.py`, `_c_coverage.json`, `_c2_changes.jsonl`.
