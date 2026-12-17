# Release Changelog — CONTENT-RELEASE-1.3 (successor to 1.2)

**Project:** Chemical Engineering Research Landscape
**Successor release:** `CONTENT-RELEASE-1.3`
**Previous release:** `CONTENT-RELEASE-1.2` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Date:** 2026-12-16
**Generated from:** `Data/Releases/CONTENT-RELEASE-1.3/`

---

## 1. Release identity

| Field | Value |
|-------|-------|
| Release ID | `CONTENT-RELEASE-1.3` |
| Version | 1.3 |
| Previous release | `CONTENT-RELEASE-1.2` |
| Baseline | `PHASE3-FREEZE-2026-12-12` (unchanged) |
| Integration stage | Successor correction (documented) |
| Change count | 21 reference removals |
| File count | 133 (same as 1.2) |

## 2. Changes in 1.3

### CORR-0021 — Remove dangling topic→source and question→source references (IS-003)

**Problem:** 21 references in `taxonomy/topics.json` (9) and `taxonomy/questions.json` (12) pointed to six source IDs with no record anywhere in the release:
- `SRC-BI0010`, `SRC-BI0040`, `SRC-MA0001`, `SRC-MA0034`, `SRC-PI0067`, `SRC-RE0020`

These IDs appear in no claims, no field pages, and no source crosswalk — they were pure broken references.

**Action:** Removed all 21 dangling `source_id` references. Topics/questions retain all other metadata and render gracefully without sources.

**Why no source records were added:** No bibliographic metadata exists for the six IDs; fabricating sources would violate the evidence and provenance policy.

**Evidence:** Correction `CORR-0021` recorded in `CORRECTION_HISTORY.jsonl` with full evidence, confidence (HIGH), and decision (ACCEPTED).

### Files changed (within 1.3 only)

| File | Change |
|------|--------|
| `taxonomy/topics.json` | Removed 9 dangling `source_id` entries |
| `taxonomy/questions.json` | Removed 12 dangling `source_id` entries |
| `CORRECTION_HISTORY.jsonl` | Appended `CORR-0021` |
| `VERSION.json` | New (version 1.3) |
| `RELEASE_MANIFEST.json` | New (133 files, SHA-256 checksums) |
| `MANIFEST_SELF_SHA256.txt` | New (external manifest self-checksum) |
| `README.md` | Updated for release 1.3 |

### Files NOT changed

- `CONTENT-RELEASE-1.2` — immutable; every file byte-identical to before.
- `CONTENT-RELEASE-1.1` — untouched.
- All 67 field Markdown documents — no scientific corrections required.
- All canonical IDs, uncertain records, and genuine scientific contradictions — preserved.

## 3. Checksums

`RELEASE_MANIFEST.json` records the SHA-256 of all 133 content files. The manifest itself is excluded from its own `files[]` list and written last; `MANIFEST_SELF_SHA256.txt` holds the manifest's own SHA-256, written after the manifest. No circular self-hash.

Only `taxonomy/topics.json` and `taxonomy/questions.json` have different SHA-256 values than in 1.2 (they are the only files whose content changed). All 131 other files are byte-identical to 1.2.

## 4. Provenance

- Source release: `CONTENT-RELEASE-1.2`
- Target release: `CONTENT-RELEASE-1.3`
- Correction ID: `CORR-0021`
- Decision: ACCEPTED
- Confidence: HIGH
- Date: 2026-12-16

## 5. Relationship to CONTENT-RELEASE-1.2

`CONTENT-RELEASE-1.3` is a **versioned standalone successor release**, not a modification of 1.2. Per project policy, frozen content is never silently modified; scientific corrections requiring changes to authoritative content go into a successor release with its own version, change history, validation, and checksums. `CONTENT-RELEASE-1.2` remains the immutable baseline.

## 6. Checklist

- [x] `VERSION.json` written (1.3)
- [x] `CORRECTION_HISTORY.jsonl` appended (`CORR-0021`)
- [x] `RELEASE_MANIFEST.json` written (133 files, checksums)
- [x] `MANIFEST_SELF_SHA256.txt` written (external self-checksum)
- [x] `README.md` updated
- [x] `CONTENT-RELEASE-1.2` left unmodified
- [x] Site derived data synced to 1.3
- [x] Site rebuilt (2,960 pages, 0 errors)
