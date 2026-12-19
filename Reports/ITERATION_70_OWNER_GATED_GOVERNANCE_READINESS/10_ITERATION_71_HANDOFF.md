# Iteration 71 Handoff

## Starting state (post-I70, all foreground-verifiable)

- Public tree HEAD `a2949f6` + uncommitted I66–I69 working-tree changes
  (site templates, register builder/validators, report dirs I66–I70).
  Canonical `Data/` untouched throughout; freeze PASS.
- Register: 30 records — 5 active, 13 provisional, 6 review, 5 rejected,
  1 insufficient; 154 preserved not-registered (+2 preserved UT-004
  siblings in I69 screened JSON). Active presentation byte-identical
  to I69.
- Historical 41 files: hash-intact, untracked internally, awaiting
  AUTH-RECORDS-1.

## Suggested I71 scope (depends on owner decisions received)

1. **If AUTH-DEPS-1 granted:** install, classify first-run `astro check`
   diagnostics, fix only issues in templates I71 touches; re-prove
   two-build determinism.
2. **If AUTH-DEDUP-A granted:** execute Plan A transaction exactly as
   specced in `02_…`; validate counts (218), aliases, F12–F14.
   B2–B4 only on their own approvals (B2 needs authorship ruling first).
3. **If AUTH-ABS-1 granted:** collect abstracts strictly per `03_…`
   template (provenance fields mandatory); re-adjudicate the matrix in
   `04_…`; expect provisional outcomes at best for single-publication
   cases — activation still needs independence ≥2.
4. **If AUTH-SEARCH-1 granted:** implement P1/P2 stem equivalences with
   the regression tests listed in `05_…`; goldens must not move.
5. **If AUTH-RECORDS-1 granted:** verify post-commit hashes against the
   I67/I70 manifest and close the preservation risk.

## Standing constraints carried forward

No threshold lowering for coverage; duplicates collapsed in all
independence counting; topic mappings never imply question-level work;
internal reports/registries never enter the public tree; owner-gated
items stay gated until explicitly authorized in the iteration brief.
