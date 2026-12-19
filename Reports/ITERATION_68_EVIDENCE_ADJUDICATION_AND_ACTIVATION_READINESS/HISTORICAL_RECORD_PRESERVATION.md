# Historical Record Preservation (41 recovered files)

## Current status (verified Iteration 68, read-only)

- **Integrity:** all 41 files SHA-256-identical to the Iteration 67
  recovery manifest (`recovered_file_sha256.json`): 0 missing, 0 changed.
- **Git status (internal repo, HEAD `25de5155`):** all four directories
  (`PRODUCT_DECISION_AUDIT_60`, `ITERATION_63_*`, `ITERATION_64_*`,
  `ITERATION_65_*`) are **untracked** (`??`). They are **not ignored** —
  `.gitignore` does not exclude them, and `git status` lists them as
  committable. No snapshot exists in any repository history: public
  history contains none of these paths (verified I67), internal history
  likewise (untracked working-tree files only).
- **Contents:** Audit 60 (14 files), I63 (11), I64 (13), I65 (3) —
  including screenshots and evidence JSONs, at the internal paths
  recorded in `Reports/ITERATION_67_PROJECT_RECORD_RECOVERY/RECOVERY_INDEX.md`.

## Risks of the current arrangement

1. **Single working copy:** loss of that one directory (disk failure,
   accidental clean, machine replacement) destroys the only originals;
   the SHA-256 manifest in the public tree can detect loss but cannot
   reconstruct content.
2. **Accidental deletion exposure:** untracked ≠ protected; routine
   cleanup commands in the internal repo would remove them silently.
3. **Discoverability drift:** future iterations must know to look in
   the internal tree (I66's miss); the recovery index mitigates but
   does not eliminate this.

## Recommended preservation action (owner approval required — NOT taken)

Preferred, in order:

1. **Commit the four directories in the internal repository** (one
   docs/evidence commit) — smallest change, makes them part of that
   repo's history with the manifest cross-check available.
2. Additionally mirror to owner-controlled off-machine storage
   (the owner's existing backup route) — screenshots make the set
   ~800 KB, trivial to store.
3. Do **not** publish them to the public repository: I65's allowlist
   decision deliberately scoped internal reports out of the public
   site/release; preserving that boundary is an owner decision, not
   an I68 assumption.

No file was committed, moved, rewritten, or archived in this iteration,
per constraints. This report plus the I67 manifest give the owner
everything needed to approve and execute step 1 in minutes.
