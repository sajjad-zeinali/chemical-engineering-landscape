# 01 — Audit Baseline and Inventory (Stage A)

**Stage:** STAGE 5.2 — Independent Post-Correction Scientific & Evidence Audit
**Audit date:** 2026-12-12
**Release under audit:** `CONTENT-RELEASE-1.1`
**Baseline:** `PHASE3-FREEZE-2026-12-12`
**Project root:** `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`
**Parent project:** `D:\ChE_MSc_Selection` — read-only throughout this audit
**Audit output:** `Reports/POST_CORRECTION_AUDIT_5_2/` only

---

## 1. Authority and reconstruction method

This audit reconstructed project state directly from the repository. Prior reports and manifests were treated as objects of audit, never as proof. Every count and checksum below was recomputed from the files on disk by an isolated audit script in this directory (`_a2_integrity.py`, `_a5_diff2.py`, `_a10_inventory.py`); raw machine-readable results are `_a2_integrity_results.json`, `_a5_diff_results.json` and `_inventory_checksums.csv`.

Exact authoritative release:

| Item | Value |
|---|---|
| Release ID | `CONTENT-RELEASE-1.1` |
| Location | `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Data\Releases\CONTENT-RELEASE-1.1\` |
| Baseline | `PHASE3-FREEZE-2026-12-12` (frozen 2026-12-12T20:11:06) |
| Source audit | `INDEPENDENT_CONTENT_AUDIT_STAGE5_2026-12-12` |
| Generated (per manifest) | 2026-12-12T18:16:53.783207+00:00 |
| Files in release (on disk) | 130 |
| Files declared in release manifest | 130 |

The website at `Site/` and its build data at `Site/src/data/` are **not** the authority for scientific facts and were not modified. `Data/` (repository root) is the frozen baseline; the release is a separate, standalone copy.

---

## 2. File inventory and checksums

Full SHA-256 inventory (225 rows) is in `_inventory_checksums.csv`:

- 130 release files (`RELEASE`)
- 90 baseline files declared in the freeze manifest (`BASELINE`)
- 5 parent-project top-level files (`PARENT_SNAPSHOT`)

### 2.1 Baseline integrity — PASS

- Freeze manifest `files`: **90/90** SHA-256 values matched on disk.
- Freeze manifest `script_checksums`: **19/19** script SHA-256 values matched.
- Independent re-run of `Scripts/verify_freeze_checksums.py` in isolation: `verified: 109, problems: 0` (90 content files + 19 scripts), exit PASS.
- The original Phase 3 freeze is therefore intact and unchanged.

### 2.2 Release integrity — PASS with one documented self-reference defect

- Release manifest `files`: **129/130** SHA-256 values matched.
- The single mismatch is `RELEASE_MANIFEST.json` itself: manifest declares `bytes: 43729`, `sha256: 0c648b8e…`, while the file on disk is `bytes: 44037`, `sha256: 4fe3c747…`.
- **Cause established, not speculative:** `Reports/CORRECTION_INTEGRATION/_validate_release.py` computes the file hash list at line 122, then rewrites `RELEASE_MANIFEST.json` at line 130 with a newly generated `validation` object (`generated_utc` 18:18:35 vs manifest `generated_utc` 18:16:53). The self-entry is therefore computed against pre-rewrite bytes and is necessarily stale. The release copy is byte-identical to `Reports/CORRECTION_INTEGRATION/09_CONTENT_RELEASE_MANIFEST.json`. All **other 129 files match exactly**. This is an integrity-*documentation* defect, not content corruption; it does not make the release indistinguishable from the baseline.

### 2.3 Baseline → release file relationship (recomputed)

Of the 90 manifest-listed baseline files:

| Relationship | Count |
|---|---:|
| Byte-identical in release | 23 |
| Changed in release (all traceable in `modified_files` / `CORRECTION_HISTORY.jsonl`) | 66 |
| Present in baseline manifest but not copied into release | 1 |

- The 66 changed files = 57 field documents with recomputed frontmatter plus 9 data files (`registry/sources.json`, `faculty/faculty.json`, `faculty/faculty_field_links.json`, `faculty/field_coverage.json`, `faculty/institution_coverage.json`, `faculty/mapping_summary.json`, `publications/publications.json`, `publications/publication_links.json`, `trends/trend_signals.json`).
- The one not copied is the design document `Global_Research_Taxonomy/GLOBAL_CHE_TAXONOMY.md`; no content entity was deleted.
- Field documents moved from `Global_Research_Taxonomy/fields/*.md` (baseline) to `fields/*.md` (release) — a path relocation, with IDs unchanged.
- 109 release files have no baseline-manifest counterpart: the 67 relocated field documents, per-domain claim/source/topic files, 8 `derived/` files, and 6 provenance files (`AUDIT_OVERLAY.json`, `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json`, `CORRECTION_HISTORY.jsonl`, `PHASE3_DATA_FREEZE_MANIFEST.json`, `README.md`, `RELEASE_MANIFEST.json`, `STATUS_SEMANTICS.md`). The release is a superset, not a subset.

### 2.4 Parent project verification

No numeric checksum manifest for the parent files exists in the repository; prior reports assert "unchanged by SHA-256" without publishing the values. This audit therefore (a) confirmed no write path from any Stage 5.2 script touches the parent, and (b) recorded a **current read-only SHA-256 snapshot** in `_inventory_checksums.csv` (`PARENT_SNAPSHOT`) as a reference for future audits:

| File | Bytes | SHA-256 |
|---|---:|---|
| `01_Faculty_Overview_and_Screening.md` | 97638 | `c73a2a2c…73223746e` |
| `01_Faculty_Overview_and_Screening.md.bak` | 87375 | `72a40afb…48b91fd` |
| `02_Source_Register.md` | 21795 | `1c449fe1…9b85a724` |
| `02_Source_Register.md.bak` | 18413 | `b926baae…7ac108f98d` |
| `Faculty_Master_Database.xlsx` | 469702 | `52f64851…b6f2fa94a` |

**Limitation:** absence of a prior checksum register means "unchanged since freeze" cannot be independently proven from numeric evidence; it can only be confirmed from this audit forward. This is stated rather than silently upgraded to `VERIFIED`.

---

## 3. Available data entities and recalculated counts

All counts below were recomputed from the **release**, not copied from reports.

| Entity | Recalculated | Prior report / freeze value | Agreement |
|---|---:|---:|---|
| Domains | 9 | 9 | yes |
| Fields | 67 | 67 | yes |
| Indicative subfields | 301 | 301 | yes |
| Topics | 248 | 248 | yes |
| Questions | 406 | 406 | yes |
| Sources | 516 (516 unique IDs) | 516 | yes |
| Claims | 1000 (1000 unique IDs) | 1000 | yes |
| **Claim–source links (unique pairs)** | **1301** | 1093 (freeze manifest) / 1301 (release) | discrepancy resolved below |
| Relations | 585 | 585 | yes |
| Faculty | 101 (42 UT / 31 SUT / 28 AUT) | 101 | yes |
| Faculty–field mappings | 488 | 488 | yes |
| Publications | 219 (219 unique IDs) | 219 | yes |
| Publication links | 234 | 234 | yes |
| Trend signals | 22 | 22 | yes |
| Contradiction/evidence-gap issues | 30 | 30 | yes |
| Field documents | 67 | 67 | yes |
| Methods / technologies / processes / applications | 56 / 14 / 10 / 9 | same | yes |

Claim-type distribution (recomputed): `VERIFIED_FACT` 736, `INTERPRETATION` 99, `QUANTITATIVE_EXTRACTED` 144, `UNCERTAIN` 17, `ASSUMPTION` 3, `DERIVED` 1.
Mapping tiers (recomputed): `PRIMARY` 161, `SECONDARY` 203, `OCCASIONAL` 124.
Issue statuses (recomputed): `UNRESOLVED` 6, `OPEN_QUESTION` 2, `OPEN_FOR_FUTURE_RESOLUTION` 1, `RESOLVED_WITH_PROVENANCE` 3, `RESOLVED` 7, `ACCEPTED_EXCEPTION` 11.

### 3.1 The 1,093 vs 1,301 discrepancy — independently resolved

- `registry/claims.jsonl` master file: **1,301** unique `(claim_id, source_id)` pairs.
- Nine per-domain `claims_XX.jsonl` files (1,000 rows total): **1,301** unique pairs.
- Intersection: the two sets are **identical** (0 pairs in either difference); 0 pairs point to a non-existent source; 0 duplicate claim IDs.
- `Scripts/build_phase3_freeze_manifest.py` hard-codes `"claim_source_links": 1093` in `record_counts`. The frozen manifest was intentionally not edited; the new release manifest records 1,301.
- **Verdict:** 1,093 is a stale hard-coded metadata value, not a data defect. The count 1,301 is independently corroborated. This closes the discrepancy for the release; the frozen artifact remains unchanged by design.

### 3.2 Corrections provenance

- `CORRECTION_HISTORY.jsonl`: **86 entries**, 26 distinct correction IDs.
- Release manifest: 32 accepted correction IDs (15 `ACCEPTED`, 16 `ACCEPTED_WITH_MODIFICATION`, 1 `PARTIALLY_ACCEPTED`), 1 rejected (`CORR-0012`), 1 deferred (`CORR-0022`).
- Six accepted corrections have no `CORRECTION_HISTORY` line because their integration action changed no file (`CORR-0005` manifest count, `CORR-0017` overlay statuses, `CORR-0023` status-semantics doc, `CORR-0024` retain gaps, `CORR-0033` placeholder representation note) or was one of several grouped entries (`CORR-0007`). Their provenance is in `RELEASE_MANIFEST.json`, `AUDIT_OVERLAY.json`, `STATUS_SEMANTICS.md` and the integration reports — recorded here rather than treated as missing.

---

## 4. Existing validation results (independently re-run in isolation)

Production validators write reports into `Reports/`, so they were copied into this audit directory with their output path redirected before execution. No production or release file was written.

| Validator (isolated run) | Result |
|---|---|
| `validate_phase1.py` | 0 errors, 0 warnings; field docs 67, sources 516, claims 1000 |
| `validate_phase2.py` | 0 errors, 0 warnings; faculty 101, links 488 |
| `validate_phase3.py` | 0 errors, 0 warnings, 7 accepted exceptions |
| `validate_website.py` | 0 errors, 0 warnings; 1,658 pages, 26,384 links (reporting only; website not in scope) |
| `verify_freeze_checksums.py` | 109 verified, 0 problems |
| `_validate_release.py` (release copy + prior deliverables staged in scratch) | **42/42 checks PASS, 0 errors** |

Raw output: `_H_validator_outputs.txt`. These are structural checks only; a PASS does **not** establish scientific correctness.

*Note on an isolated-run artifact:* the first scratch run of `_validate_release.py` reported 10 errors because its redirected `REP` path did not contain the ten prior integration deliverables it checks for. After staging an isolated copy of `Reports/CORRECTION_INTEGRATION/` into the scratch directory, the same validator reported **42/42 PASS, 0 errors**. The 10 errors were therefore a test-harness path artifact, not release defects; no production file was written in either run.

Independent referential-integrity result: **0** dangling claim targets (targets may be fields, subfields or topics — all resolve), **0** invalid claim sources, **0** invalid source fields, faculty-field links, publication links, trend sources or trend fields; **0** duplicate canonical IDs. One issue record (`ISS-0014`) names a retired source alias `SRC-RE0020`; this is intentional and preserved as `SRC-BI0056.aliases` — not a dangling entity.

---

## 5. Known limitations of previous audits (carried forward, not silently cleared)

From Stage 5 final report §7 and Stage 5.1 final report §10:

1. Not a full-text audit of every source; 516 sources were metadata-verified, full text opened only for specific claims.
2. Paywalled/inaccessible sources reported as unverifiable, not disproven.
3. Faculty verification was structural/metadata-level; only 10 external checks; 219 publications originally lacked author names.
4. Stage 5.1 author lists come from CrossRef metadata; title-search candidates capped at `PARTIALLY_VERIFIED`; candidate DOIs not assigned to publications.
5. Full text not re-read for every source; manifestation notes rely on DOI metadata.
6. No website data regeneration or pipeline modification; no experimental reproduction of laboratory results.
7. Structural zero-errors explicitly does not mean all scientific uncertainty is resolved (`PASS_WITH_QUALIFICATIONS` in release manifest).

---

## 6. Discrepancies between reports and actual files (found in this reconstruction)

| # | Report / artifact claim | Observed on disk | Assessment |
|---|---|---|---|
| D1 | Release manifest lists its own SHA-256 | Self-entry stale (declared 43729 B / `0c648b8e…`; actual 44037 B / `4fe3c747…`) | Explainable validator self-reference defect; 129/130 files match. Register, do not stop. |
| D2 | README §Structure lists an `issues/` directory | No `issues/` directory; register is at release root | Editorial path description error. |
| D3 | Stage 5.1 §5: "137 placeholders are represented as missing values" | `sources.json` still contains **136** literal `DOI_NOT_AVAILABLE` strings; `publications.json` still contains **123**. Only `SRC-RE0023` gained a real DOI. | Normalization was documentation-level, not data-level. Overstated integration claim; register as editorial/structural. |
| D4 | Stage 5.1 §8: "86 entries, each with original value, corrected value, evidence and decision" | 86 entries but only 26 distinct correction IDs; 6 accepted corrections have no history line | True for entries, but not a complete per-correction history. Provenance exists elsewhere; document. |
| D5 | Freeze manifest: 1,093 claim–source links | 1,301 unique pairs in both master and per-domain files | Resolved for release; freeze intentionally immutable. |
| D6 | Stage 5: "30 field-document frontmatter count values not reproducible" | 57 field documents' frontmatter recomputed in release | Coverage differs from the 30 mismatches count; Stage G re-checks field-level counts. |
| D7 | Stage 5.1: 7 PRIMARY downgrades → 48 fields with PRIMARY | Recomputed 161/203/124 and 48/63/60/4/7 — all confirmed | No discrepancy; recorded as independently confirmed. |

No discrepancy found was of a kind requiring a STOP condition: the release remains clearly distinguishable from the frozen baseline (66 changed + 109 new files), all critical ID relationships resolve, and no audit step required modifying the baseline or parent.

---

## 7. Safeguard confirmation (Stage A)

| Safeguard | Status |
|---|---|
| Phase 3 freeze immutable | Confirmed — 90/90 + 19/19 checksums match |
| `CONTENT-RELEASE-1.1` unmodified by this audit | Confirmed — all reads; validator run on isolated scratch copy |
| Parent project read-only | Confirmed — snapshot recorded, no writes |
| No ID/canonical identity changed | Confirmed — recomputed unique-ID sets |
| No secret files opened | Confirmed |
| Counts recalculated, not copied | Confirmed — see §3 |
| External verification not used as substitute for release audit | Confirmed |

**Next:** Stage B–G focused audits (parallel), Stage F/H reconciliation, Stage I adjudication package. All outputs remain in `Reports/POST_CORRECTION_AUDIT_5_2/`.
