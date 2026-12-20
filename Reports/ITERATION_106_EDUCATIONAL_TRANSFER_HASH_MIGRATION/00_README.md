# Iteration 106 — Educational Transfer Hash Migration (Roadmap Step 3)

**Type:** implementation of Step 3 only from the Iteration 103 roadmap,
after reading the Iteration 103/104/105 reports. **Date:** 2026-12-20.
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, 22 tracked
modifications at start (20 × I99/I101 + `pages.yml` I104 + `global.css`
I105), all preserved.

## Verdict: PASS

- **Exact files changed (tracked): 1** —
  `Scripts/transfer_educational_layer_1_2.py` (+2/−6): its local
  `sha256()` definition replaced by
  `from _hashing import sha256_file as sha256`, exactly the Iteration 101
  alias pattern. Nothing else in the file changed; no other tracked file
  was modified (23 tracked = prior 22 + this file).
- **Semantics preserved exactly:** the removed implementation and
  `_hashing.sha256_file` are character-identical algorithms (binary read,
  1 MiB chunks, lowercase hex digest). Equivalence was proven against
  the verbatim pre-migration body on 9 representative files (empty →
  >1 MiB binary) plus identical `FileNotFoundError` behaviour, split
  output (detail in `02_…md`).
- **Active transfer verification passes:** the script has **no
  `--verify-only` CLI** (its `main()` verifies in a Phase-1 gate, then
  writes) — so the identical gate checks were exercised read-only via
  module import with the migrated helper: Layer-1.2 manifest verified,
  source pin `c5c99719…` and predecessor pin `0dd03808…` match, public
  package pin `92e805e5…` matches. `validate_educational_layer.py`
  (the roadmap’s named gate) reports **PASS, 0 errors**; Release 1.12
  transfer `--verify-only` still PASS.
- **Historical scripts untouched:** `Scripts/archive/**`,
  `validate_phase1/2/3.py`, regression-local hash copies, and the
  untracked historical `transfer_educational_layer_1_1.py` all show no
  diff (`03_…md`).
- **Full battery PASS** (freeze, transfer 1.12, discovery, regressions
  15/96/99/current/101, website validation 0/0). Astro build not re-run:
  the changed file is an offline transfer tool outside the
  builder/Astro import graph, and tracked generated data is provably
  unchanged (`02_…md` §4).
- **I104/I105 changes byte-identical:** `pages.yml` `afd28654…` and
  `global.css` `8c0c7d26…` re-verified; I104 snapshot intact.

**Step 3 is complete, and Step 4 (builder release-ID derivation) is
safe to begin** as its own separately scoped iteration. No commit,
push or deployment; stop after Step 3 honoured.

| File | Content |
|---|---|
| 01_IMPLEMENTATION_REPORT.md | Located implementation, call sites, exact replacement, semantics analysis |
| 02_HASH_EQUIVALENCE_AND_VALIDATION.md | Equivalence harness, Phase-1 gate, focused + full battery results |
| 03_HISTORICAL_INTEGRITY.md | Freeze-pinned/historical copies verified untouched |
| 04_DIFF_AND_INTEGRITY.md | Final diff, preservation checks, readiness for Step 4 |
