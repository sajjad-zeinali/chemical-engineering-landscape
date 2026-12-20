# Builder Integration Report

## Switch (only after scratch tests passed)
`Scripts/build_website_data.py`: all 10 `CONTENT-RELEASE-1.11` strings → `CONTENT-RELEASE-1.12`
(docstring ×2, `RELEASE` path, `RELEASE_ID`, and 6 provenance/note strings at former lines
251/291/311/338/360/1316). No logic changes; mirrors the `d942c48` precedent switch.

## Build outcomes
- `python Scripts/build_website_data.py` → exit 0:
  `release: CONTENT-RELEASE-1.12 | release files verified: 125`, 23 site data files,
  3,019 search entries, 2,997 discovery nodes / 14,952 edges, 67 derived markdown fields;
  claim-source links 1,310; tier counts PRIMARY 147 / SECONDARY 217 / OCCASIONAL 124
  (reflecting R-01/R-02 demotions).
- `cmd /c npm.cmd run build` (Site) → exit 0, **3,022 pages built** in 27.05s. No dependencies installed; existing `node_modules` used.

## Gloss fingerprint regeneration (documented procedure)
First `validate_term_glosses` run failed as expected: unexpected MTH-061…066 + fingerprint
mismatch (TEC-002 wording). Applied the script's documented procedure: expected set extended
MTH-001…066 (80 glosses), `EXPECTED_FINGERPRINT` regenerated over builder-produced entries
(`6afda9e39ff5…`), stale comment updated. Re-run: **PASS** (80 approved glosses intact).
This is a generated-artifact fingerprint update, not a canonical content change.

## Regression-15 repoint + expectation rebasing (I39 precedent)
Suite repointed 1.11→1.12 (5 replacements). Three expectations updated to 1.12 arithmetic,
each verified against records: zero-registered-method fields 1→0 (R-23 registered EM-02's
methods); methods-with-definition 60→66; PRIMARY single-title-hit 107/149→106/147
(R-01/R-02 demotions). Re-run: **ALL CURRENT-RELEASE REGRESSION CHECKS PASSED**.

## Untouched
Transfer script for 1.11, builder logic, site components/layouts, lockfiles, internal repo.
