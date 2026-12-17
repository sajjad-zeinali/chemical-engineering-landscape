# CONTENT-RELEASE-1.3 — Documented Correction Successor

**Previous release:** `CONTENT-RELEASE-1.2` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** successor correction, 2026-12-16

## Applied corrections
- CORR-0021 (IS-003): removed 21 dangling topic→source and question→source references to six source IDs
  (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) that have no record in
  `sources.json`. The references could not be reinstated without fabricating sources, so they are
  removed to restore relationship integrity. Topics/questions retain all other metadata.

## What is NOT changed
`CONTENT-RELEASE-1.2`, `CONTENT-RELEASE-1.1`, the frozen baseline, the parent project, all canonical IDs,
all uncertain records, and all genuine scientific contradictions are unchanged.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl`, `RELEASE_MANIFEST.json` and `MANIFEST_SELF_SHA256.txt`
for provenance and checksums.
