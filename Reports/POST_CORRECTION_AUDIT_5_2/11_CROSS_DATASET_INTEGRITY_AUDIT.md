# 11 — Cross-Dataset Consistency and Provenance Audit (Stage F)

**Scope:** all canonical entity layers and their relationships in `CONTENT-RELEASE-1.1`, plus the 30 issue records and the correction history.

---

## 1. Referential integrity — PASS

Recomputed from the release (`_a2_integrity.py`):

| Check | Result |
|---|---|
| Claim targets (fields, subfields, topics) invalid | **0** |
| Claim `source_ids` pointing to nonexistent sources | **0** |
| Source `fields` pointing to nonexistent fields | **0** |
| Faculty–field links with invalid faculty or field | **0** / **0** |
| Publication links with invalid publication or faculty | **0** / **0** |
| Trend signals with invalid source or field | **0** / **0** |
| Duplicate canonical claim / source / faculty / publication IDs | **0** in every layer |
| Duplicate (faculty, field) link pairs | **0** |
| Field-document CLM/SRC references not in registry | **0** across all 67 documents (`_g_verify.json`) |
| Field-document frontmatter count mismatches | **0** (57 docs recomputed in Stage 5.1) |
| Field CLM markers with non-standard format | **0** of 5,240 |

*Method note:* 161 claims target `SUB-*` subfields or `TOP-*` topics rather than `FLD-*`. The valid-target set includes all three entity classes (67 fields + 301 subfields + 248 topics); with that set, **zero** dangling targets remain. A field-only check would falsely report 161 orphans — this was explicitly tested and rejected.

`ISS-0014` names `SRC-RE0020`, which is not a current source ID. It is preserved as `SRC-BI0056.aliases = ["SRC-RE0020"]` — an intentional retired alias, not a dangling relationship.

## 2. Correction history vs final release

- `CORRECTION_HISTORY.jsonl`: 86 entries, 26 distinct correction IDs. Decisions: 12 `ACCEPTED`, 71 `ACCEPTED_WITH_MODIFICATION`, 3 `PARTIALLY_ACCEPTED`.
- Release manifest: 32 accepted IDs, 1 rejected (`CORR-0012`, Klinkenberg equation — correctly rejected; the standard correction was verified not to be an error), 1 deferred (`CORR-0022`).
- Six accepted corrections have no history line because their integration action was a no-file-change/overlay action (`CORR-0005`, `0007`, `0017`, `0023`, `0024`, `0033`); their provenance is in the manifest, `AUDIT_OVERLAY.json`, `STATUS_SEMANTICS.md`, field prose or release notes. This is documented, not treated as missing.
- Independently confirmed in the release: `FLD-EN-06` equation `ΔP = μu(Rₘ+R_c)` (the remaining `/A` is the legitimate definition `u = Q/A`, not an extra filtration term); `FLD-MA-02` artefact removed; `FLD-PS-03` delimiter fixed; `SRC-RE0023` DOI/authors restored; `SRC-EN0052` year set to null; `TRD-0009` sources replaced; `PUB-0113/SUT-019` link marked `UNVERIFIED_ATTRIBUTION`; six PRIMARY mappings downgraded. No original record was deleted.

## 3. The 1,093 vs 1,301 discrepancy — resolved

- Master `registry/claims.jsonl`: 1,301 unique `(claim_id, source_id)` pairs.
- Nine per-domain `claims_XX.jsonl` files (1,000 rows): the identical 1,301 pairs; 0 symmetric difference.
- `Scripts/build_phase3_freeze_manifest.py` hard-codes `claim_source_links: 1093`. The frozen manifest was intentionally not edited; the new release manifest records 1,301. **Confirmed: 1,093 is stale metadata, not a data defect.**

## 4. Issue-register reassessment (30 records)

`12_UPDATED_UNRESOLVED_ISSUES_REGISTER.csv` contains all 30 reassessed plus 7 new findings (37 rows).

| Category | Count |
|---|---:|
| Resolved with evidence | 12 |
| Accepted exception | 12 |
| Still open | 11 |
| Partially resolved | 2 |

- The six `UNRESOLVED` contradictions (`ISS-0001`, `0002`, `0005`, `0006`, `0008`, `0009`) are genuine, preserved disagreements — correctly still open, not defects. `ISS-0006` is **partially resolved** because `CORR-0007` added a system-boundary note while the underlying regimes remain distinct.
- `ISS-0011` (16 source-less gap records), `ISS-0012`, `ISS-0019`–`0022`, `ISS-0024`, `ISS-0026`–`0030` are correctly accepted exceptions: gaps, tiers and sampling limits are stated, not hidden.
- `ISS-0013`–`0018`, `ISS-0023`, `ISS-0027` are resolved with evidence and independently re-verified (counts 63/60/4/7, alias preservation, 5,240 markers, 248 topics/406 questions, vocabulary 56/14/10/9, `SRC-PS0007` URL).
- No issue was found incorrectly classified; none was silently reconciled.

## 5. New conflicts registered (not silently reconciled)

1. **A5-001** — release manifest self-checksum stale (declared 43,729 B / `0c648b8e…`; actual 44,037 B / `4fe3c747…`). Cause: `_validate_release.py` hashes files at line 122 then rewrites the manifest at line 130 with a fresh validation object. All other 129 files verify. Register, do not stop.
2. **A5-002** — 136 source + 123 publication DOI placeholders still literal in data despite the "represented as missing values" report claim.
3. **A5-003** — README lists a nonexistent `issues/` directory.
4. **A5-004** — history covers 26 of 32 accepted correction IDs (distributed provenance).
5. **A5-006** — parent project has no published numeric checksum baseline; a Stage 5.2 snapshot is now recorded.
6. **FD-076** — canonical `UNVERIFIED_ATTRIBUTION` vs derived `Primary` for `PUB-0113/SUT-019` (Stage D).
7. **FD-001…FD-075** — faculty array/link confidence and audit-note desync (Stage D).

## 6. Reconstructed versus reported counts — final statement

Every count in §1 and in `01_AUDIT_BASELINE_AND_INVENTORY.md` §3 was recomputed from files. The freeze checksums (90/90 content + 19/19 scripts), release checksums (129/130, the sole mismatch explained), 1,301 links, 488 mappings, 161/203/124 tiers and 48/63/60/4/7 field coverage all reconcile. The release is clearly distinguishable from the frozen baseline (66 changed files + 109 new files), so no STOP condition applies.

**Deliverables:** `11_CROSS_DATASET_INTEGRITY_AUDIT.md`, `12_UPDATED_UNRESOLVED_ISSUES_REGISTER.csv`, `_a2_integrity_results.json`, `_a5_diff_results.json`, `_inventory_checksums.csv`, `_H_validator_outputs.txt`.
