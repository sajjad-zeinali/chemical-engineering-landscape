# 13 — Validation Results (Stage J)

**Validated artifact:** isolated scratch copy `Reports/CORRECTION_INTEGRATION_1_2/_scratch_12/` of `CONTENT-RELEASE-1.2`.
**No validator was allowed to write to the authoritative release.** Production validators were copied into the audit directory with report output redirected; the old release validator's rewrite behaviour was observed on a scratch copy only (see §4).

---

## 1. Existing validators (isolated execution)

| Validator | Result |
|---|---|
| `validate_phase1.py` | 0 errors, 0 warnings; 67 field docs, 516 sources, 1,000 claims |
| `validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links |
| `validate_phase3.py` | 0 errors, 0 warnings, 7 accepted exceptions |
| `validate_website.py` | 0 errors, 0 warnings; 1,658 pages, 26,384 links (reporting only; website not modified) |
| `verify_freeze_checksums.py` | `freeze_id: PHASE3-FREEZE-2026-12-12`, 109 verified, 0 problems |

`validate_phase1/2/3` and `validate_website` are baseline-scoped (they read `Data/`) and were re-run to confirm the frozen baseline remains sound. `validate_phase2`'s hard-coded `association_type` distribution (`Primary:219`, `Co-author:15`) reflects the frozen baseline; release 1.2 intentionally has 218 Primary / 15 Co-author / 1 `UNVERIFIED_ATTRIBUTION`, which is why release-aware checks below are required.

## 2. Focused release-aware regression tests

| Test | 1.1 negative control | 1.2 scratch |
|---|---|---|
| `_test_pc0009.py` | **FAIL** (10 violations) | **PASS** |
| `_test_authorship.py` | **FAIL** (all derived records lack status) | **PASS** — 219/219 |
| `_test_doi.py` | **FAIL** (no structured statuses) | **PASS** — 516 sources + 219 publications |
| `_test_manifest.py` | **FAIL** (self-listed, stale hash) | **PASS** — 133/133 checksums, self-hash external |

Tests assert: canonical and derived PUB-0113 link status/exclusion, no active `faculty_id` for PUB-0113, no PUB-0113 in faculty arrays or mapping links, all 219 derived authorship statuses equal canonical and author strings preserved, no placeholder treated as a DOI, no manifest self-reference, and all listed checksums/sizes verified.

## 3. Independent structural validator (read-only, 29 checks)

`_j_structural.py` → **29 / 29 PASS, 0 failures**. Covers: entity counts (1,000 claims, 516 sources, 101 faculty, 219 publications, 488 links, 22 trends, 30 issues); unique canonical IDs; 1,301 claim–source links; claim targets (fields/subfields/topics); claim sources; source fields; faculty-field link endpoints; duplicate links; publication link endpoints; trend refs; faculty array ↔ link synchronisation (0 mismatches, 0 missing entries); authorship status on all publications and derived publications; DOI structured statuses; 76 visible audit notes (68 retained + 7 downgraded + PUB-0113); 79 visible attribution statuses; issue references including retired alias `SRC-RE0020`; relation endpoints against all canonical vocabularies/topics/subfields/questions/parent source IDs; complete history preserving 86 original entries plus `INTEGRATED_STAGE_5_3` entries; and manifest policy/checksums.

## 4. Manifest validator note

Running the **old** `_validate_release.py` on scratch reported 42/42 checks PASS but, by design, rewrote the scratch manifest with the old self-listing policy; a subsequent manifest test on that mutated scratch copy correctly failed. This demonstrates exactly the Stage 5.2 defect. The authoritative release 1.2 was never exposed to that validator; a fresh clean scratch was used for all final tests, and `_test_manifest.py` is the release-aware policy validator.

## 5. Baseline integrity (Stage A recheck)

- Phase 3 freeze: 90/90 content + 19/19 script checksums — unchanged.
- `CONTENT-RELEASE-1.1`: 129/130 checksums match; sole mismatch is its known stale manifest self-entry — unchanged.
- Parent project: 5/5 files match the Stage 5.2 SHA-256 snapshot — unchanged.

## 6. Counts and changes (full table in `14_RELEASE_COMPARISON.csv`)

Changed: PRIMARY 161→150; SECONDARY 203→214; fields with PRIMARY 48→47; partially-supported claims 255→291; qualified claims 729→693; derived publications with authorship status 0→219; sources with DOI status 0→516; links with attribution status 0→79; history entries 86→620; files 130→135.
Unchanged: sources 516; claims 1,000; claim–source links 1,301; faculty 101; publications 219; publication links 234; mappings 488; OCCASIONAL 124; fields with any mapping 63; fields with PRIMARY/SECONDARY 60; trend signals 22; issues 30; active Primary publication links 218; unverified attribution links 1; DOI placeholders 136 sources / 123 publications; authorship distribution (144/40/20/7/5/3).

File-level: 5 added, 0 removed, 29 modified, 101 byte-identical.

## 7. Limits of this validation

A structural PASS does **not** prove scientific completeness. No new full-text source was opened in Stage 5.3; 45 numeric/mAb claims still lack page/table anchors, 53 bibliographic discrepancies still need publisher confirmation, and the genuine scientific contradictions remain unresolved by design. HTTP access failures were not treated as disproof.

**Evidence:** `_J_raw_outputs.txt`, `_j_structural_results.json`, `_j_compare.json`, `14_RELEASE_COMPARISON.csv`, `15_UNRESOLVED_ISSUES_REGISTER.csv`.
