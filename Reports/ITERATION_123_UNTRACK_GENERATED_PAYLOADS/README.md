# Iteration 123 — C-01: Untrack Generated Payloads (executed)

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I121 (preserved) · **Authorization:** owner-approved groups only — `Site/src/data/`, generated `Site/public/` payloads, `Site/src/content/`.

## Result

**164 generated files removed from the Git index (15,189,349 B present preserved locally)**;
`Site/public/downloads/` (14 files) and `favicon.svg` remain tracked and byte-identical to HEAD.
A fail-fast prebuild guard was added *before* untracking and proven with an induced-failure test
(direct + through `npm run build`). Builder re-run reproduces all 176 generated files
**byte-identically**; full validation battery green. Nothing committed/pushed/deployed; no history rewrite.

| File | Purpose |
|---|---|
| `01_SCOPE_AND_FILE_INVENTORY.md` | Preflight reconciliation + exact candidate/keeper classification |
| `02_PUBLIC_PAYLOAD_GUARD.md` | Guard design, wiring, induced-failure evidence |
| `03_UNTRACKING_CHANGES.md` | Index removals by group, `.gitignore` rules, local-preservation proof |
| `04_VALIDATION_RESULTS.md` | Builder/build/battery/hash reconciliation, downloads identity |
| `05_FINAL_GIT_STATE.md` | Staged/unstaged accounting, counts, `diff --check`, upstream status |

Staged deletions (164) are the *intended* index state of this iteration — the only staged changes
in the tree. All prior I118–I121 modifications remain **unstaged**, untouched.
