# Iteration 125 — C-02: Archive One-Shot Transfer Scripts (executed)

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I124 (preserved; 164 staged I123 deletions verified intact throughout) ·
**Authorization:** I124 ARCHIVE verdicts for exactly three scripts.

## Result

| Move (via `git mv`, contents byte-identical) | Executed transfer commit |
|---|---|
| `Scripts/transfer_release_1_11.py` → `Scripts/archive/transfer_release_1_11.py` | `d942c48` (Release 1.11) |
| `Scripts/transfer_release_1_12.py` → `Scripts/archive/transfer_release_1_12.py` | `3eeaf50` (Release 1.12) |
| `Scripts/transfer_educational_layer_1_2.py` → `Scripts/archive/transfer_educational_layer_1_2.py` | `d942c48` (Educational Layer 1.2) |

Git detects all three as renames (`R`). Full contents preserved — verified by pre/post SHA-256.
Archive provenance documented in `Scripts/archive/README.md`; the sole live path reference
(`Data/EducationalLayer/README.md`) updated; historical records (CHANGELOG entry, transfer
manifests, script-internal strings) deliberately retain original paths. Freeze verification
passes with **no amendment** (scripts were never pinned). Full battery green. Nothing committed.

| File | Purpose |
|---|---|
| `01_ARCHIVAL_CHANGELOG.md` | Exact moves, hashes, doc edits |
| `02_PROVENANCE_AND_DOCUMENTATION.md` | Archive entries, reference audit (live vs historical) |
| `03_VALIDATION_RESULTS.md` | Compile, freeze, build, battery, diff-check evidence |
| `04_FINAL_GIT_STATE.md` | Staged/unstaged/untracked accounting |
