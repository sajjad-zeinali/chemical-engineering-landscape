# 01 — Preflight and Git Integrity

Re-verified live at audit start — matches I133 exactly, reconciled item-by-item:

- Repository `D:\ChE_MSc_Selection\chemical-engineering-landscape`, branch `main`,
  HEAD **`b644fbf`**, `main...origin/main` in sync.
- **Staged 171** = 164 deletions (I123: src/data 32, public payloads 43, content 89) +
  **7 renames detected** (3× I125 scripts → `Scripts/archive/`, 4× I130 docs →
  `Reports/PLANNING_BASELINE_2026-12-12/`). `XY` census: `D `×164, `R `×7.
- **Unstaged 18** modified files (I118–I133 set, unchanged). **Untracked 396** at start.
- **No file in both staged and unstaged sets** (path intersection empty) — no conflicting states.
- **Archived-file hashes**: all 7 re-computed SHA-256 identical to pre-move records
  (3 transfer scripts `d954d39f…`/`a5cda8d0…`/`721d2f81…`; 4 planning docs
  `909789af…`/`1152a217…`/`c12185f5…`/`1bab9098…`).
- **`downloads/` + `favicon.svg`**: 15 files still tracked; `git diff HEAD` on both paths empty
  (byte-identical), re-verified again after the Phase-2 builder run.
- No unexpected or unexplained modifications anywhere in the tree.
