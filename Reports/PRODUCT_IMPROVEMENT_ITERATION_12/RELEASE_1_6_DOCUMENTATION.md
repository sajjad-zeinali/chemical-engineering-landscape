# Release 1.6 Documentation — Iteration 12 (Deliverable 10)

**Created:** `Data/Releases/CONTENT-RELEASE-1.6/` — patch successor to 1.5.
Canonical release documents live *inside* the release directory
(`README.md`, `VERSION.json`, `CORRECTION_HISTORY.jsonl` CORR-0024/0025,
`RELEASE_MANIFEST.json`, `MANIFEST_SELF_SHA256.txt`); this file summarizes them.

| Property | Value |
|---|---|
| release_id / version | CONTENT-RELEASE-1.6 / 1.6 |
| previous_release | CONTENT-RELEASE-1.5 (immutable, untouched) |
| baseline | PHASE3-FREEZE-2026-12-12 (unchanged) |
| files / manifest self-hash | 133 / `4a46885dcd8163bdf5e9ddbebb598a8577856d010d1747a86fb61a7123770d5a` |
| change_count | 2 (CORR-0024 claim sourcing; CORR-0025 stamp) |
| claim–source links | 1,301 → 1,302 |
| Construction | Full copy of 1.5 tree → 2 record patches → manifest regenerated (all hashes recomputed) → builder-verified ("release files verified: 133") → website rebuilt (2,960 pages) → validator 0/0 |

Files differing from 1.5 (by construction): `registry/claims.jsonl`,
`registry/claims_BI.jsonl`, `faculty/mapping_summary.json`, `VERSION.json`,
`CORRECTION_HISTORY.jsonl`, `README.md`, `RELEASE_MANIFEST.json`,
`MANIFEST_SELF_SHA256.txt`. Everything else byte-identical to 1.5.
Website authority switched to 1.6 (builder + READMEs; backups in this directory).
Release 1.5 post-check: 0/133 mismatches. Phase 3 freeze: 109/109 PASS.
