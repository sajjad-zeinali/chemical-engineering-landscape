# CONTENT-RELEASE-1.7 — Historical Path Privacy Normalization

**Previous release:** `CONTENT-RELEASE-1.6` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** public-destination path privacy normalization, 2026-12-17 (Iteration 13.7)

## Applied correction (CORR-0026)

Stored provenance strings in two files contained absolute Windows user-profile
paths (209 occurrences): `derived/profile_metadata.json` (208 stale profile-file
paths) and `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` (1). These are now
normalized to concise project-relative form
(`professor_profiles/<INST>/<FacultyID>_profile.docx|pdf`), preserving full
traceability to the same source files. No other records changed: taxonomy,
claims (1,302 links), sources, faculty, publications, field documents, and all
counts are identical to Release 1.6.

## What is NOT changed

Scientific content, evidence statuses, and identifiers are unchanged.
Releases 1.6, 1.5, 1.4, 1.3, 1.2, 1.1, the Phase 3 freeze, and their manifests
remain byte-identical; historical source files were not modified — this release
normalizes only the *current representation* going forward.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl` (CORR-0026),
`RELEASE_MANIFEST.json`, `MANIFEST_SELF_SHA256.txt`. Audit trail:
`Reports/PRODUCT_IMPROVEMENT_ITERATION_13_6/` and `…_13_7/`.
