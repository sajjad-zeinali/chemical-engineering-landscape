# 02 — PC-0009 Resolution: PUB-0113 / SUT-019

**Correction ID:** `PC-0009` (`CATEGORY_A_CRITICAL`, blocking publication)
**Applied to:** isolated working copy → `CONTENT-RELEASE-1.2`
**Audit evidence:** `Reports/POST_CORRECTION_AUDIT_5_2/17_STAGE_5_2_FINAL_REPORT.md` §2.10; `08_FACULTY_AND_MAPPING_FINDINGS.md`; `_d_analysis.json → derived_links_mismatched`

---

## 1. Authoritative relationship record

The **canonical** relationship is `publications/publication_links.json`:
`{publication_id: PUB-0113, faculty_id: SUT-019, association_type: UNVERIFIED_ATTRIBUTION, audit_note: "Crossref author list ... contains neither 'Hassan' nor 'Mahani'; attribution excluded from active tier statistics."}`.

This record is correct and was preserved. The defect was that other representations still presented the same relationship as active/verified:

| Representation | State in 1.1 | State in 1.2 |
|---|---|---|
| Canonical `publication_links.json` | `UNVERIFIED_ATTRIBUTION`, but no explicit exclusion flag | unchanged type + `verified_attribution:false`, `exclude_from_active_statistics:true`, legacy provenance |
| Canonical `publications.json` PUB-0113 | `faculty_id: "SUT-019"` (active-looking), `authors: ""`, `authorship_status: AUTHORSHIP_UNVERIFIABLE` | `faculty_id: null`, `legacy_faculty_id: "SUT-019"`, `attribution_status: UNVERIFIED_ATTRIBUTION`, `active_attribution:false` |
| **Derived `publication_links.json`** | `association_type: "Primary"` — **contradicted canonical** | `UNVERIFIED_ATTRIBUTION` + explicit exclusion |
| Derived `publications.json` PUB-0113 | `faculty_id: "SUT-019"` | `faculty_id: null` + attribution status + note |
| `faculty.json` SUT-019 `primary_fields` (FLD-PI-01) | `evidence: ["PUB:PUB-0113"]` although tier already SECONDARY | publication evidence withdrawn; declared/core corroboration retained |
| `faculty_field_links.json` SUT-019/FLD-PI-01 | `evidence: ["PUB:PUB-0113"]` | publication evidence withdrawn; audit note added |
| `derived/profile_metadata.json` SUT-019 | `representative_publication_ids: ["PUB-0113; PUB-0114"]` | `["PUB-0114 (verified representative)"]` + `unverified_publication_ids: ["PUB-0113 …"]` |
| `derived/research_profiles.json` SUT-019 | `Research Activity Evidence Status: "CONFIRMED / UNCERTAIN"` | `"CONFIRMED (PUB-0114) / UNVERIFIED_ATTRIBUTION (PUB-0113) / UNCERTAIN"` |
| `derived/evidence_links.json` SUT-019 Research Activity rows | Phase 2 text calls PUB-0113 `[Confirmed]` | source text preserved verbatim; explicit `attribution_audit_note` added |
| Provenance/history files (`CORRECTION_HISTORY.jsonl`, `README.md`, `RELEASE_MANIFEST.json`, `AUDIT_OVERLAY.json`, `derived/faculty_identity.json`, `derived/profile_source_register.json`) | historical mentions | **unchanged** — retained as history, not active relationships |

**Total changes: 9 records** (see `_b_changes.jsonl`). No publication was deleted; no replacement faculty was guessed.

## 2. Rules satisfied

1. Authoritative record identified: canonical `publication_links.json` (Stage 5.1 decision).
2. Unsupported active attribution removed: `publications.json.faculty_id` and `derived/publications.json.faculty_id` set to `null` with structured status.
3. Historical record/provenance preserved: `legacy_faculty_id`, `attribution_note`, unchanged correction history and manifest entries.
4. Canonical status represented explicitly: `UNVERIFIED_ATTRIBUTION`.
5. Excluded from active statistics: `exclude_from_active_statistics:true` in both canonical and derived link tables; removed from field-mapping evidence arrays.
6. No derived array still presents it as confirmed: profile metadata, research profiles and evidence links annotated; link table corrected.
7. No guessed attribution: no other faculty was assigned.
8. Other affected entities checked: only SUT-019 / `FLD-PI-01` / PUB-0114 and PUB-0115 (both remain untouched and active); no other faculty or field cites PUB-0113.

## 3. Regression test

`_test_pc0009.py <release_dir>` checks canonical link status and exclusion, derived link status and exclusion, both publication records' active `faculty_id`/status, absence of `PUB:PUB-0113` in faculty arrays and mapping links, and exclusion from active publication counts.

- **Negative control:** run against `CONTENT-RELEASE-1.1` → **FAIL** (10 failures) — confirms the test detects the defect.
- **Working copy / 1.2:** → **PASS**.

The test is re-run in Stage J against a separate scratch copy of release 1.2.

**Evidence:** `_b1_dump.py` (15-file occurrence inventory), `_b2_apply.py`, `_b_changes.jsonl`, `_test_pc0009.py`.
