# 04 — Diff and integrity

## Final diff inspection

`git diff HEAD --stat`: **21 files changed, 1,271 insertions,
1,192 deletions** — exactly the 20 preserved Iteration 99+101 files
(1,261 insertions / 1,192 deletions at I102) plus this iteration’s
single file:

| File | Change |
|---|---|
| `.github/workflows/pages.yml` | **+10 / −0** (five regression steps inserted) |

No other hunk exists anywhere in the diff. Specifically verified:

- The 20 I99+I101 tracked files are **byte-identical to their
  pre-iteration state**: each file’s SHA-256 was recorded in the
  snapshot manifest before the edit and re-verified after —
  all 20 unchanged, and the combined pre-edit diff (8,167,845 bytes,
  SHA-256 `14646887…`) is superseded only by the addition of the
  `pages.yml` hunk.
- The five untracked code files are unchanged (sizes and hashes in
  `01_BASELINE_SNAPSHOT.md`, re-verified post-implementation).
- HEAD remains `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` on `main`;
  nothing staged (`git diff --cached` empty at baseline and untouched
  since); no commit, push or deployment occurred.
- Untracked additions beyond the snapshot (outside the repo) are only
  this report folder. All pre-existing untracked reports (including
  I102 and I103) are present and unmodified.
- No frozen-pinned script, archived file, release payload, canonical
  record, or internal-repository file was read for modification or
  written; the internal repo was touched only by the transfer
  validator’s own read-only `--verify-only` path inside the battery,
  exactly as in I102/I103.

## Acceptance checklist (roadmap Step 1)

| Criterion | Result |
|---|---|
| Step 0 snapshot of the 5 untracked files, outside repo, hash-verified | **PASS** — `01_…md` |
| Five regression suites added after `validate_website`, before upload | **PASS** — `02_…md` diff |
| Existing CI behaviour preserved (no weakened/replaced checks) | **PASS** — pure insertion, +10/−0 |
| Local battery re-runs match (before = after, all green) | **PASS** — `03_…md` |
| Workflow green on a push/manual GitHub run | **PENDING (qualification)** — requires owner push/Pages enablement; prohibited within this iteration |

## Answers to the required statements

- **Snapshot verified?** Yes — all copies hash-match originals, and
  originals re-verified unchanged after implementation.
- **Which roadmap step was completed?** Step 1 (CI regression gate,
  C-01), with Step 0 as prerequisite. Steps 2–7 were not started.
- **All acceptance criteria passed?** All locally verifiable criteria
  pass; the GitHub-run criterion is pending owner action (sole
  qualification, verdict `PASS_WITH_QUALIFICATIONS`).
- **Ready for the next cleanup step?** **Yes.** Step 2 (dead CSS
  removal, D-01) is next in the roadmap and should run as its own
  separately scoped iteration with its rebuild + spot-check gate.
  Remainder for the owner, independent of Step 2: the first push or
  manual workflow dispatch will execute the new regression steps on
  GitHub and close the Step-1 gate empirically.

Stop point honoured: single implementation step only. No commit,
push, or deployment.
