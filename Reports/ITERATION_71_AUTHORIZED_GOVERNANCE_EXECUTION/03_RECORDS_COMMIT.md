# AUTH-RECORDS-1 — Historical Record Preservation Commit

- **Repository:** internal only (`D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`)
- **Commit:** `38a1653eba71ab7762bfaef94fc35fa20202d103`
  ("records: preserve Audit 60 and Iterations 63-65 reports (recovered, hash-verified)")
- **Staged set verified before commit:** exactly 41 files via explicit
  pathspecs (PRODUCT_DECISION_AUDIT_60 ×14, ITERATION_63 ×11,
  ITERATION_64 ×13, ITERATION_65 ×3). No unrelated/generated files.
- **Byte-identity verification:** post-commit, all 41 blobs in HEAD
  SHA-256-match the I67 recovery manifest. Two baseline evidence .txt
  files initially normalized CRLF→LF by autocrlf; corrected by storing
  exact bytes (hash-object plumbing + amend) — final blobs identical,
  working tree clean, files on disk unchanged throughout.
- **Not pushed.** Public repository untouched by this action.
- Rollback (owner, pre-push): `git reset --soft HEAD~1` in the internal repo.
