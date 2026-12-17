# CONTENT-RELEASE-1.2 — Controlled Correction Release

**Previous release:** `CONTENT-RELEASE-1.1`
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Audit:** `POST_CORRECTION_AUDIT_STAGE5_2_2026-12-12` (verdict CONDITIONAL_PASS)
**Integration:** STAGE 5.3, 2026-12-12

## Applied corrections
- PC-0009: PUB-0113/SUT-019 attribution made explicitly UNVERIFIED in canonical and derived data; excluded from active statistics. No faculty guessed.
- PC-0008: all 75 faculty-array/link-table mismatches adjudicated; arrays synchronised from canonical links.
- PC-0010: authorship status preserved on all 219 derived publications.
- PC-0011: 79 weak PRIMARY mappings reviewed — 68 retained, 11 downgraded; attribution status explicit.
- PC-0007: 136 source + 123 publication DOI placeholders represented structurally; legacy values preserved; 5 DOIs marked DOI_NOT_VERIFIED.
- PC-0001/0002/0003/0004/0013: overlay status annotations, schema exemptions, anchor flags, boundary qualifiers and completion of the TRD-0016 correction.
- PC-0015: deterministic, non-circular manifest checksum policy.

## What is NOT changed
Frozen baseline, CONTENT-RELEASE-1.1, parent project, website, all canonical IDs, all uncertain records, all genuine scientific contradictions.

See `VERSION.json`, `COMPATIBILITY.md`, `CORRECTION_HISTORY.jsonl`, `RELEASE_MANIFEST.json` and `Reports/CORRECTION_INTEGRATION_1_2/` for full provenance.
