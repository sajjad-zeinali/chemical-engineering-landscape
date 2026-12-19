# Project Record Recovery — Index (Iteration 67)

## Outcome: ALL FOUR RECORD SETS RECOVERED (originals, unmodified)

Iteration 66 reported these absent from the tree it inspected (public
working tree at HEAD `a2949f6`). They were located, intact, in the
separate internal repository
`D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Reports\`
as **untracked** directories (internal HEAD `25de5155`). They have never
been committed in either repository and do not appear in public Git
history (`git log --all --name-only` search: no matches) — by design:
Iteration 65's execution report documents an allowlist publication in
which internal report directories were explicitly excluded from staging.

No content was copied into the public tree (avoiding duplication);
this index points to the verified canonical locations. Per-file
SHA-256 hashes recorded at recovery: `recovered_file_sha256.json`
(41 files) in this directory.

| Record | Canonical location (internal repo) | Files | Status docs |
|---|---|---|---|
| PRODUCT_DECISION_AUDIT_60 | `Reports/PRODUCT_DECISION_AUDIT_60/` | 14 | `AUDIT_60_RECORD_STATUS.md` |
| ITERATION_63_STUDENT_VALUE_COMPLETION | `Reports/ITERATION_63_STUDENT_VALUE_COMPLETION/` | 11 | `ITERATION_63_RECORD_STATUS.md` |
| ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW | `Reports/ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW/` | 13 | `ITERATION_64_RECORD_STATUS.md` |
| ITERATION_65_PUBLICATION | `Reports/ITERATION_65_PUBLICATION/` | 3 | `ITERATION_65_RECORD_STATUS.md` |

## Why I66 could not see them

I66 inspected only the public tree `chemical-engineering-landscape`
(HEAD `a2949f6`), where the I65 publication deliberately excluded these
internal-only materials (I65 report §"Exclusions & final state": reports,
evidence hashes, and screenshots exist only in the internal repository).
The brief's paths were relative to that public tree. The records were
never lost; they were access-scoped.

## Consequence for I66 statements (correction, recorded honestly)

- I66's constructed six-question battery and Q5 journey method were
  labelled as equivalents because the originals were not consulted.
  The originals are now located: I63 `ITERATION_63_SIX_QUESTION_MATRIX.md`
  (student journeys Q1–Q6; Q5 = "Relevant professors/publications, how
  strongly?") and I64 `SIX_QUESTION_REASSESSMENT.md`. I66's governance
  conclusions do not depend on the battery choice and remain valid;
  its preflight framing ("do not exist in this tree") was accurate for
  the public tree and incomplete about the internal tree.
- I66's hygiene findings (StatusBadge `Math.random()`, the single
  rendered HTML comment) corroborate I64/I65 caveats recorded in the
  originals ("HTML-comment iteration tags in page source; StatusBadge
  dist-byte nondeterminism (inherited)") — I66 fixed exactly those.

## Provenance and gaps

See `PROVENANCE_AND_GAPS.md`. Nothing was reconstructed; no historical
finding was rewritten. Gaps that remain: the internal repository is
itself uncommitted for these paths (untracked), so their durability
depends on that working tree until the owner commits or archives them.
