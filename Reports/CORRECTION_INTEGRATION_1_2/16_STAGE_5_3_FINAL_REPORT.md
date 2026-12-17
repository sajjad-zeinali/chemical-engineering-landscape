# 16 — Stage 5.3 Final Report: Controlled Correction Integration

**Stage:** STAGE 5.3 — controlled correction integration, single-agent execution
**Input:** `Data/Releases/CONTENT-RELEASE-1.1/`
**New release:** `Data/Releases/CONTENT-RELEASE-1.2/`
**Baseline:** `PHASE3-FREEZE-2026-12-12` — unchanged
**Date:** 2026-12-12
**Verdict:** **`PASS_WITH_QUALIFICATIONS`**

**Verdict definition (evidence-based):** all blocking and critical corrections were integrated and independently re-tested; 29/29 structural checks, 133/133 manifest checksums and all four release-aware regression tests pass; the freeze, 1.1 and parent project are unchanged. Qualifications remain because unresolved *scientific evidence* limitations (45 claims without citation anchors, 53 bibliographic discrepancies, 17 qualified mappings, two PARTIAL fields) are documented uncertainty, not defects introduced by this integration. No website migration or deployment was performed.

---

## 1. The fourteen required answers

### 1. Was PC-0009 fully resolved across canonical and derived data?
**Yes.** Nine records were corrected: canonical and derived publication links now both use `UNVERIFIED_ATTRIBUTION` with `exclude_from_active_statistics: true`; canonical and derived publication records have `faculty_id: null`, `legacy_faculty_id: SUT-019`, `attribution_status: UNVERIFIED_ATTRIBUTION`; SUT-019's faculty array and the FLD-PI-01 mapping link no longer cite `PUB:PUB-0113`; profile metadata, research profiles and evidence links are annotated while original source text is preserved verbatim. `_test_pc0009.py` fails on 1.1 (10 violations) and passes on 1.2. No replacement faculty was guessed and the publication itself was not deleted.

### 2. Were all 75 faculty-array/link-table mismatches adjudicated?
**Yes — 75/75.** 52 incorrect-confidence + missing-note cases, 16 note-only cases and 7 incorrect-array-membership cases. The canonical link table was treated as authoritative (documented architecture). Arrays were deterministically synchronised (81 array-level changes), preserving array-only `signals`. Post-sync: **0** tier/membership/confidence mismatches and **0** missing entries.

### 3. Is authorship status now preserved across derived publication data?
**Yes — 219/219.** All eight canonical authorship fields were copied verbatim to `derived/publications.json`; author strings unchanged; a summary file was added. Recalculated counts: 144 verified, 40 partial, 20 placeholder, 7 ambiguous, 5 unverifiable, 3 identity-unverified — matching the Stage 5.1 baseline. `_test_authorship.py` fails on 1.1 and passes on 1.2.

### 4. How many of the 79 weak-evidence PRIMARY mappings were retained, downgraded, or marked unverified?
**68 retained, 11 downgraded, 0 deleted.** Of the retained: 51 `VERIFIED_ATTRIBUTION` (canonical author-token match) and 17 `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` (partial title-search match). Of the downgraded: 10 `UNVERIFIED_ATTRIBUTION` (no author-token match) and 1 `INSUFFICIENT_EVIDENCE_TO_ASSESS`. All 79 now carry `attribution_status` and `evidence_basis` in the canonical link and the synchronised faculty array. Tier totals: PRIMARY 161→150, SECONDARY 203→214, OCCASIONAL 124 unchanged.

### 5. How many DOI placeholders were converted into structured statuses?
**259 placeholder records**: 136 sources + 123 publications received structured `DOI_NOT_AVAILABLE` (legacy `doi` strings retained as `doi_legacy_value`; `doi_value: null`). Additionally **5** CrossRef-404 sources were marked `DOI_NOT_VERIFIED`, and all **516** sources now carry `doi_status`. Publications use `doi_status_normalized`. `_test_doi.py` fails on 1.1 and passes on 1.2.

### 6. Which CATEGORY_B issues were resolved?
10 of 12 were integrated: `PC-0001` (36 status downgrades with provenance), `0002` (16 schema exemptions preserving original labels), `0003` (9 anchor-needed flags), `0004` (3 boundary qualifiers), `0007` (DOI structure), `0008` (75 array cases), `0010` (derived authorship), `0011` (79 mapping review), `0013` (TRD-0016 completion), `0015` (manifest policy). `PC-0005` (53 bibliographic discrepancies) and `PC-0014` (field gaps) were verified and intentionally left unchanged for lack of external confirmation — recorded as open, not silently fixed.

### 7. Which remain open?
45 numeric/mAb claims without page/table/section anchors; 53 bibliographic discrepancies needing publisher confirmation; 17 qualified author matches whose candidate DOI was never assigned; 10 mappings whose correct faculty is unknown; 5 `DOI_NOT_VERIFIED` sources; `FLD-RE-05`/`FLD-SE-07` content gaps; 6 genuine contradictions (`ISS-0001/0002/0005/0006/0008/0009`); parent-project numeric checksum baseline (`PC-0021`, human decision).

### 8. Was TRD-0016 fully corrected?
**Yes.** The unsourced clause "waste-to-energy percentages disagree across sources with different denominators" was removed from `assessment`; `evidence_note` now truthfully states the sub-claim was removed and that the disagreement remains registered separately in `ISS-0001`. No source was invented. Stage 5.1's stated intent (CORR-0014) is now actually implemented.

### 9. Are FLD-RE-05 and FLD-SE-07 still PARTIAL?
**Yes.** Both remain `PARTIAL`; no evidence was manufactured to make them COMPLETE. Their gaps stay visible.

### 10. Is the manifest now fully reproducible?
**Yes.** All final files were hashed, the manifest was written last and excluded from its own `files[]`, and its SHA-256 is recorded externally in `MANIFEST_SELF_SHA256.txt`. 133/133 listed checksums and sizes verify; `file_count` is consistent; `_test_manifest.py` passes. No circular self-hash remains.

### 11. How does CONTENT-RELEASE-1.2 compare with CONTENT-RELEASE-1.1?
5 files added, 0 removed, 29 modified, 101 byte-identical. Changed counts: PRIMARY 161→150, SECONDARY 203→214, fields with PRIMARY 48→47, partially-supported claims 255→291, qualified claims 729→693, derived publications with authorship status 0→219, sources with DOI status 0→516, links with attribution status 0→79, history 86→620. Unchanged: 516 sources, 1,000 claims, 1,301 links, 101 faculty, 219 publications, 234 publication links, 488 mappings, OCCASIONAL 124, fields 63/60, 22 trends, 30 issues, authorship distribution, DOI-placeholder counts. Full table: `14_RELEASE_COMPARISON.csv`.

### 12. Did the Phase 3 freeze remain unchanged?
**Yes** — 90/90 content checksums and 19/19 script checksums verified (`verify_freeze_checksums.py`: 109 verified, 0 problems).

### 13. Did the parent project remain unchanged?
**Yes** — all 5 top-level parent files match the Stage 5.2 read-only SHA-256 snapshot. No file in `D:\ChE_MSc_Selection` was written.

### 14. Is the new release suitable as the source for the upcoming website audit?
**Yes, with qualifications.** All critical display risks are resolved and each uncertain item carries an explicit status. A future website implementation must display `attribution_status`, `authorship_status`, structured DOI status, `NOT_APPLICABLE` gap records and the 76 visible audit notes; it must not present qualified/partially supported claims as verified. No website migration, build or audit was performed in this stage.

---

## 2. Validation summary

- Existing validators (isolated): phase1 0/0, phase2 0/0, phase3 0/0 (7 exceptions), website 0/0, freeze 109 verified/0 problems.
- Old release validator on scratch: 42/42 PASS (it also demonstrated the stale-self-hash write behaviour, which is why the new policy exists).
- Independent read-only structural validator: **29/29 PASS**.
- Four release-aware regression tests: **4/4 PASS**, each with a failing negative control on 1.1.
- Manifest: **133/133** checksums verified, self-hash external and matching.
- Full provenance: `12_RELEASE_CHANGELOG.jsonl` (534 Stage 5.3 changes) and `CORRECTION_HISTORY.jsonl` (620 entries, all 86 original entries preserved).

A structural PASS is not proof of scientific completeness; the open evidence issues in §7 remain unresolved by design.

## 3. Safeguards

| Safeguard | Confirmed |
|---|---|
| Phase 3 freeze immutable | Yes |
| `CONTENT-RELEASE-1.1` immutable | Yes |
| Parent project read-only | Yes |
| Historical audit reports untouched | Yes |
| No uncertain/weak record deleted | Yes |
| No fabricated author, DOI, anchor or attribution | Yes |
| No status upgraded without direct evidence | Yes (36 downgrades, 0 upgrades) |
| All original IDs and relationships preserved | Yes |
| Complete change history | Yes (620 entries) |
| No website migration, audit, deployment or Stage 6 | Yes |
| No secrets opened | Yes |

## 4. Handoff

**Release path:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Data\Releases\CONTENT-RELEASE-1.2\`
**Deliverables:** `Reports/CORRECTION_INTEGRATION_1_2/01`–`16` plus supporting JSON/JSONL/CSV and isolated scripts.
**Recommended next stage:** after review and explicit approval, begin the website audit using `CONTENT-RELEASE-1.2` canonical records and the display rules in §14. Do not begin Stage 6 or modify the website in this stage.
