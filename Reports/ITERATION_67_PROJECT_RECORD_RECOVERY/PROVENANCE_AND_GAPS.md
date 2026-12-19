# Provenance and Gaps

## Verified facts (directly inspected this iteration)

1. All four record sets exist as complete directories (41 files total)
   under `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Reports\`,
   timestamps 2026-12-19 14:24–18:18 local.
2. Internal repository HEAD is `25de5155b9da0ef1a2eee733b218462808ff1d5d`;
   all four directories are **untracked** there (`git status --porcelain`
   shows `??` for each). No file was modified by I67 (read-only access;
   SHA-256 manifest taken before/after-identical source).
3. Public repository HEAD `a2949f6e6a7336bd06373469508e331259beaa4c`
   (verified `git rev-parse HEAD` in I66 and I67) matches the commit
   identity, parent, message, and 3,006-page build recorded inside the
   recovered I65 execution report.
4. Public Git history contains none of these paths
   (`git log --all --name-only | grep` — no matches, executed I67).
5. I65's execution report documents the mechanism: a 72-path allowlist
   publication that deliberately staged no internal report directories,
   no `Data/` paths, and preserved pre-existing untracked work.

## Taken from existing handoffs (not independently re-verified)

- I64 verdict string `READY_WITH_NON_BLOCKING_CAVEATS` and its caveat
  list are quoted from the I65 report text read this iteration; the I64
  files themselves were inventoried and hashed, and their executive
  verdict file exists at the recorded path/size, but I67 did not
  re-audit I64's internal test claims.
- I63/I64 browser-journey results (screenshots, live checks) are
  accepted as recorded historical artefacts; I67 did not re-run them.

## Unknown / gaps

- **Durability:** the originals remain untracked in the internal
  working tree. Until the owner commits or archives that repository,
  the records' safety net is a single working copy. I67 recommends
  (does not perform) a commit of these four directories in the
  internal repo, or an owner-controlled backup.
- **Completeness vs. I61/I62:** internal `ITERATION_61_*` and
  `ITERATION_62_*` directories also exist (seen in directory listing);
  they were outside I67's recovery scope and were not inventoried.
- **Which tree is authoritative for future iterations** is an owner
  decision; I67 records only that briefs referencing
  `Reports/ITERATION_6x_*` must name which repository they mean.

## Method note

No reconstruction was needed for any of the four sets, so no
reconstructed summaries were created and nothing was fabricated. I66's
constructed six-question battery remains correctly labelled in the I66
report; it is superseded as a reference by the recovered I63 matrix,
not retroactively rewritten.
