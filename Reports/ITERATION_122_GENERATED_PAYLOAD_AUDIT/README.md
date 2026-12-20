# Iteration 122 — C-01: Generated Payload Repository Footprint Audit

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I121 (preserved) · **Mode: READ-ONLY.** Nothing untracked, deleted, or modified; no `.gitignore` change.
**Recommendation headline:** untracking is *technically* safe for the build-generated groups (CI already regenerates them; determinism hash-proven in I118/I119) and saves **18.05 MB of working tree (−17.7%)** plus all future payload-driven history growth — but it does **not** shrink clone size (history retains past blobs; GitHub packed size ≈16.6 MB), and an external raw-URL consumer base can be neither proven nor disproven from inside the repo. **Execution requires explicit owner decision; downloads are retain-leaning; history rewrite is not recommended.**

| File | Purpose |
|---|---|
| `01_PAYLOAD_INVENTORY.md` | Exact file groups comprising the footprint, with sizes and provenance |
| `02_DEPENDENCY_AND_CONSUMER_ANALYSIS.md` | Per-group consumers at runtime/build/CI/validation; reproducibility proof |
| `03_EXTERNAL_COMPATIBILITY.md` | Verifiable evidence vs irreducible uncertainty (raw URLs, releases, Pages) |
| `04_ALTERNATIVES_AND_TRADEOFFS.md` | Keep / build-time-only / release-assets / history-rewrite compared |
| `05_RECOMMENDATION.md` | File-level verdicts with quantified savings and required guards |

Footprint (present on disk, tracked): `Site/src/data` 4,194,426 B (29 files) + `Site/public` 12,671,649 B (58) + `Site/src/content` 1,186,967 B (89) = **18,053,042 B**. The brief's ~16.9 MB = src/data + public (`16,866,075 B`); content is also builder-derived (proven in §01) and included in the full accounting.
