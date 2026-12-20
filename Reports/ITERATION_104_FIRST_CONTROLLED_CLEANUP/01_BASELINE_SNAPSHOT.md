# 01 — Baseline snapshot (roadmap Step 0)

Created **before** any modification, by a fixed-allowlist script (the
five named files plus one before-state copy of the implementation
target). No `.env`, credential, token or other file was read or copied;
no glob/directory copy of the working tree was taken.

## Snapshot location (outside the repository)

`C:\Users\AST\AppData\Local\Temp\opencode\iteration104-baseline-snapshot\`

Contents: `MANIFEST.json`, the five files below under their repo-relative
`Scripts/` paths, the before-state `.github/workflows/pages.yml`, and
the before/after battery logs (`battery_before.log`, `battery_after.log`).

## The five untracked working-tree code files

Identified exactly as named in Iteration 103 (`07_…md` Step 0 and
`01_…md` §4). Each was confirmed untracked (`git ls-files
--error-unmatch` fails; no Git history). HEAD at snapshot time:
`3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, branch `main`, tracked
modifications: 20.

| # | Path | Size (bytes) | mtime (local) | SHA-256 |
|---|---|---:|---|---|
| 1 | `Scripts/_hashing.py` | 717 | 2026-12-20T18:16:10 | `ee6ff28c9e1f7d9bbe1c7ef136f7964ea949f15f5380a43dbf12dd690410d1e7` |
| 2 | `Scripts/release_counts.py` | 5,157 | 2026-12-20T18:16:29 | `11d2657e49f713b46d194d3ff82939374dbb9ad6d86c7407d932edff576d443f` |
| 3 | `Scripts/regression_iteration_99.py` | 8,079 | 2026-12-20T18:22:05 | `920c90f8a690300d4275d461e7900f6e8f02169ff9035dea918c5e2bea0251c8` |
| 4 | `Scripts/regression_iteration_101.py` | 11,971 | 2026-12-20T18:27:13 | `4b1fea49e051b95297f9c3d30551018b10023767a616a027f03f890267eb312e` |
| 5 | `Scripts/transfer_educational_layer_1_1.py` | 43,083 | 2026-12-18T00:00:38 | `00b510019eecaf23b4a435ac9d832eb81f331efc210b0387aad5b8201d3de06e` |

Cross-checks against prior records: #1–#4 hashes match those recorded
in Iteration 102 (`02_…md`) and Iteration 103 (`01_…md` §2) exactly,
including the I102 regression-99 baseline `920c90f8…`. #5 is recorded
here for the first time.

## Verification performed

1. Each snapshot copy was re-hashed after copying: **all five copies
   match their originals** (`copy_verified=true` for every file, and
   for the before-state `pages.yml` copy below).
2. After the Step-1 implementation and the after-battery, every
   original was re-hashed against `MANIFEST.json`: **all five
   unchanged** (same sizes and SHA-256 values as the table above).
3. All 20 tracked-modified files were additionally hash-recorded in
   `MANIFEST.json` (combined `git diff HEAD` at snapshot time:
   8,167,845 bytes, SHA-256
   `14646887e54789b51aaa9c5a313ae2d985fbcd6594a2c42ca91c3de2777923b5`).
   Post-implementation re-hash: **all 20 unchanged**.

## Before-state copy of the implementation target

`.github/workflows/pages.yml` — size 1,667 bytes at HEAD content,
SHA-256 `2fc85032809fac5dfd1393c0a7b2d7e47a38df83e168bca4203f0416365aa469`,
copied to the snapshot and verified. This copy is the non-destructive
restore source if Step 1 ever needs reverting (copy back; no Git
reset/checkout involved).

## Preserved untouched

Originals of all five files, all 20 tracked modifications, and every
pre-existing untracked report (I102/I103 folders and all earlier
untracked paths) remain in place, unmodified. The snapshot is
additive-only and lives outside the repository, so it cannot be
accidentally committed.
