# Owner Decision Package B — Historical Records (NOT executed)

**Request AUTH-RECORDS-1:** commit the 41 recovered files in the
internal repository only.

## Reconfirmed facts (I70, read-only verification)

- **41/41 files SHA-256-identical** to the I67 manifest
  (`Reports/ITERATION_67_PROJECT_RECORD_RECOVERY/recovered_file_sha256.json`);
  0 missing, 0 changed. Verified again in I70 preflight.
- **Exact paths** (internal repo
  `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Reports\`):
  `PRODUCT_DECISION_AUDIT_60/` (14 files),
  `ITERATION_63_STUDENT_VALUE_COMPLETION/` (11),
  `ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW/` (13),
  `ITERATION_65_PUBLICATION/` (3).
- **Why untracked:** they were produced in the internal working tree
  and I65's allowlist publication deliberately staged no internal
  report directories; nobody has since committed them. They are
  **not git-ignored** — `git status` shows `??` (committable).

## Recommended strategy (internal-only)

1. One records-preservation commit in the internal repo (commands below).
2. Optional owner off-machine mirror of the same 4 directories.
3. Keep them out of the public repository (I65 boundary) unless the
   owner separately decides otherwise.

## Exact proposed commands (owner executes; NOT run in I70)

```
git -C D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape add Reports/PRODUCT_DECISION_AUDIT_60 Reports/ITERATION_63_STUDENT_VALUE_COMPLETION Reports/ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW Reports/ITERATION_65_PUBLICATION
git -C D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape status --short
git -C D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape commit -m "records: preserve Audit 60 and Iterations 63-65 reports (recovered, hash-verified)"
```

## Risks

Minimal: content is already the working-tree state; commit only adds
snapshots. Risks are (a) committing unintended neighbouring files —
mitigated by explicit pathspecs above; (b) none to the public repo
(separate repository, no push implied). Rollback: `git reset --soft HEAD~1`
in the internal repo before any push (owner's call).
