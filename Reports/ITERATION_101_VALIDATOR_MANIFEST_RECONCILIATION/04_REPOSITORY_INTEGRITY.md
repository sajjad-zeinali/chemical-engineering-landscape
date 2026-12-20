# 04 — Repository integrity

## Release 1.12 integrity (preserved)

- `Data/Releases/CONTENT-RELEASE-1.12/` untouched: the builder's checksum
  gate verified all 125 files before generating, `validate_website` §2b
  re-verified entry hashes + self-hash + exact on-disk set + recorded
  website-manifest SHA (0 problems), and `regression_iteration_99/101`
  assert the canonical counts (893 relations, 219 publications incl.
  PUB-0166 superseded provenance record).
- No file under `Data/Releases/` (any release), `Site/src/data/`,
  `Site/src/content/`, `Site/public/` (other than byte-identical
  regeneration), or `Site/src/pages|components|layouts|styles` (other than
  the pre-existing Iteration 99 edits) was modified by Iteration 101.

## Iteration 99 preservation

Pre-101 `git status` showed the 12 I99 tracked modifications. Post-101 the
same 12 files remain modified with their I99 content intact (builder
regeneration byte-identical over all 76 generated files proves the I99
builder behaviour is unchanged); I101 additions are the 8 further tracked
files listed in `01_IMPLEMENTATION_REPORT.md` plus 4 new untracked files
(`Scripts/_hashing.py`, `Scripts/release_counts.py`,
`Scripts/regression_iteration_101.py`,
`Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`) and this
report folder. One incident: `regression_iteration_99.py` was briefly
overwritten by a mistaken placeholder write, immediately restored from the
session-authored content, and re-verified (24/24 PASS) before proceeding —
disclosed in `01_IMPLEMENTATION_REPORT.md`.

## Internal repository

Not modified in any respect: no code synchronization, no documentation
edits (the `PROJECT_STATUS.md` refresh is deferred per the out-of-scope
constraint, with exact stale facts recorded). Its releases remain the
production source; the public transfer gate (pinned internal manifest SHA
`409fd521…` for 1.12) still verifies clean via
`transfer_release_1_12.py --verify-only`.

## Final git state (public repository)

- HEAD unchanged: `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` (no commit made).
- Tracked modifications: the 12 Iteration 99 files (preserved) + Iteration
  101 files (`README.md`, `Reports/WEBSITE_VALIDATION_REPORT.md`,
  `Scripts/builder_io.py`, `Scripts/transfer_release_1_11.py`,
  `Scripts/transfer_release_1_12.py`, `Scripts/validate_tier3_glosses.py`,
  `Scripts/validate_website.py`, `Scripts/verify_freeze_checksums.py`).
- Untracked: pre-existing report folders (incl. I95/I99/I100) plus the three
  new I101 code files, the F01 addendum, and this report folder.
- Scratch fixtures existed only under the OS temp directory during the
  regression run and were removed; probe scripts in temp were deleted.
  `Site/dist/` is git-ignored build output, rebuilt locally for validation.

## Guarantees statement

Every validation guarantee that existed before Iteration 101 still runs:
freeze governance (now through one implementation, with *more* coverage —
script checksums), release checksum gate at build, derived-data manifest
verification, route/link/search/SEO/disclosure checks, discovery-graph
validation, and all regression suites. Additions: post-build release
re-verification (§2b) and release-derived route expectations (§3). The only
behavioural deltas are stricter (freeze legality in the website gate;
release-copy tampering detectable without a rebuild) plus the documented
1.11 transfer verify now failing loudly on the known, recorded divergence.
