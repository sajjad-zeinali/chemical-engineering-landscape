# 01 — Baseline Verification (Stage 5.3)

**Stage:** STAGE 5.3 — Controlled Correction Integration and `CONTENT-RELEASE-1.2`
**Authoritative input:** `Data/Releases/CONTENT-RELEASE-1.1/` (never modified)
**Working copy:** `Reports/CORRECTION_INTEGRATION_1_2/_working_release/` (130 files, created by copy)
**Date:** 2026-12-12

---

## 1. Sources read

- `Reports/POST_CORRECTION_AUDIT_5_2/17_STAGE_5_2_FINAL_REPORT.md` — verdict `CONDITIONAL_PASS`, blocking item `PC-0009`.
- `15_PROPOSED_CORRECTION_PACKAGE.jsonl` — 21 proposals (1 `CATEGORY_A_CRITICAL`, 12 `CATEGORY_B_IMPORTANT`, 4 `CATEGORY_C_MINOR`, 3 `NO_CHANGE_REQUIRED`, 1 `NEEDS_HUMAN_DECISION`).
- `16_AUDIT_DECISION_MATRIX.csv` — 235 findings.
- `12_UPDATED_UNRESOLVED_ISSUES_REGISTER.csv` — 37 rows (30 prior + 7 new).
- `Reports/CORRECTION_INTEGRATION/` — Stage 5.1 adjudication, history (86 entries) and release manifest.
- `CONTENT-RELEASE-1.1/RELEASE_MANIFEST.json`, `PHASE3_DATA_FREEZE_MANIFEST.json`, `AUDIT_OVERLAY.json`, `CORRECTION_HISTORY.jsonl`, `STATUS_SEMANTICS.md`.
- Existing generation/validation scripts: `Scripts/verify_freeze_checksums.py`, `validate_phase1.py`, `validate_phase2.py`, `validate_phase3.py`, `validate_website.py`, `Reports/CORRECTION_INTEGRATION/_validate_release.py`, `_build_release.py`.

## 2. Integrity verification (recomputed, not copied)

| Check | Result |
|---|---|
| Phase 3 freeze content files | **90/90** SHA-256 match (0 bad) |
| Phase 3 freeze script checksums | **19/19** SHA-256 match (0 bad) |
| `CONTENT-RELEASE-1.1` manifest files | **129/130** match; sole mismatch = `RELEASE_MANIFEST.json` self-entry (already identified in Stage 5.2) |
| Release files on disk | 130; no unlisted files |
| Parent project (`D:\ChE_MSc_Selection`, 5 top-level files) | **0 changed** against the Stage 5.2 SHA-256 snapshot |

No unexpected corruption was found, so no operation was stopped. The stale manifest self-entry is a deterministic validator-order artifact and is addressed in Stage H.

## 3. Recalculated entity counts (from `CONTENT-RELEASE-1.1`)

| Entity | Recomputed |
|---|---:|
| Sources | 516 (136 with literal `DOI_NOT_AVAILABLE`) |
| Claims | 1,000 |
| Claim–source links (unique pairs) | **1,301** |
| Faculty | 101 |
| Publications | 219 (123 literal DOI placeholders) |
| Publication links | 234 |
| Faculty–field mappings | 488 |
| Tiers | PRIMARY 161 / SECONDARY 203 / OCCASIONAL 124 |
| Trend signals | 22 |
| Issues | 30 |
| Fields with PRIMARY / any / PRIMARY+SECONDARY | 48 / 63 / 60 |
| Authorship statuses | 144 verified, 40 partial, 20 placeholder, 7 ambiguous, 5 unverifiable, 3 identity-unverified |
| Publication DOI statuses | 96 `REAL_DOI`, 123 `PLACEHOLDER_DOI_CONFIRMED` |

## 4. Validation baseline

Stage 5.2 isolated runs recorded: `validate_phase1` 0/0, `validate_phase2` 0/0, `validate_phase3` 0/0 with 7 exceptions, `validate_website` 0/0 (reporting only), `verify_freeze_checksums` 109 verified/0 problems, `_validate_release` 42/42 PASS when prior deliverables are staged. These are re-run independently in Stage J (§10). Structural PASS is not scientific proof.

## 5. `PUB-0113` / `SUT-019` occurrence inventory

Fifteen release files contain either identifier:

| File | `PUB-0113` | `SUT-019` |
|---|---:|---:|
| `AUDIT_OVERLAY.json` | 1 | 0 |
| `CORRECTION_HISTORY.jsonl` | 2 | 2 |
| `README.md` | 1 | 1 |
| `RELEASE_MANIFEST.json` | 2 | 4 |
| `derived/evidence_links.json` | 0 | 11 |
| `derived/faculty_identity.json` | 0 | 1 |
| `derived/profile_metadata.json` | 2 | 3 |
| `derived/profile_source_register.json` | 0 | 2 |
| `derived/publications.json` | 1 | 3 |
| `derived/publication_links.json` | 1 | 3 |
| `derived/research_profiles.json` | 0 | 1 |
| `faculty/faculty.json` | 2 | 2 |
| `faculty/faculty_field_links.json` | 2 | 4 |
| `publications/publications.json` | 1 | 3 |
| `publications/publication_links.json` | 1 | 3 |

Full adjudication is in Stage B (`02_PC0009_RESOLUTION.md`). Provenance/history/manifest mentions are retained as history, not active relationships.

---

**Evidence:** `_a1_baseline.json`, `_a0_read.py`, `_a1_verify.py`. No authoritative file was modified.
