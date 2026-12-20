# 04 — Release and scientific integrity

## 1. Release 1.12 canonical content unchanged

- `git diff HEAD --name-only -- Data/Releases` is empty: no file in any
  release (including 1.12) differs from the published commit `3eeaf50`
  in the working tree. Neither Iteration 99 (builder reads the release
  read-only behind its checksum gate) nor Iteration 101 (validators
  only) modified release payloads.
- `Data/Releases/CONTENT-RELEASE-1.12/RELEASE_MANIFEST.json`:
  `release_id` CONTENT-RELEASE-1.12, **125 file entries**, each with
  `path`/`bytes`/`sha256`. On disk the release directory contains
  exactly 127 files = 125 entries + `RELEASE_MANIFEST.json` +
  `MANIFEST_SELF_SHA256.txt`.
- Self-hash agreement (computed in this audit): the manifest file hashes
  to `57bbc773748b9738f25ec9d51573b9c176d9c8597467b0367b6ef25cece43369`,
  which equals both the contents of `MANIFEST_SELF_SHA256.txt` and
  `release_manifest_sha256` recorded in `Site/src/data/website-data-manifest.json`
  and in `Site/src/data/meta.json`.
- Three independent gates re-verified this in this audit alone:
  `transfer_release_1_12.py --verify-only` (source-side pin
  `409fd521…` for the internal manifest, 133 source files, 125 public
  files, exit 0); `validate_website.py` §2b (0 problems); and
  regression-101’s F06 real-tree check. The builder’s pre-generation
  checksum gate is the fourth, unchanged, line of defence.

## 2. Transferable / internal-only representation

- The 125 transferable files are exactly the public manifest entries.
- The 8 internal-only exclusions are recorded in the manifest’s
  `public_copy.excluded_files` and in `transfer_release_1_12.py`’s
  `EXCLUDED` map, identically: `CORRECTION_HISTORY.jsonl`,
  `derived/evidence_links.json`, `derived/evidence_sources_parent.json`,
  `derived/faculty_identity.json`, `derived/profile_metadata.json`,
  `derived/profile_source_register.json`, `derived/research_profiles.json`,
  `derived/run_manifest.json`. The transfer verifier asserts their
  absence from the public copy (PASS) and the §2b exact-set check
  reports no unexpected files (0 problems). 133 − 8 = 125, internally
  consistent on both sides.

## 3. No scientific content was modified by I99 or I101

- **Canonical registers untouched:** `relations.jsonl` (893 records),
  `publications.json` (219 records incl. PUB-0166 with `superseded_by`
  PUB-0165 intact), `publication_links.json`, claims, sources, taxonomy
  and faculty records all sit under the hash-verified release (§1) and
  show no diff. Regression-99 B01/B02 assertions re-passed in this audit.
- **Derived data:** the complete HEAD-vs-working-tree characterisation
  (`02_…md` §4) shows only (a) reversed *presentation* traversal edges
  in discovery — labelled with their true other-field provenance, the
  register itself never mutated; (b) exclusion of the proven superseded
  duplicate PUB-0166 from derived indexes, leaving survivor PUB-0165 as
  AUT-009’s linked record; and (c) word-boundary truncation points in
  display strings. No relationship was asserted, no attribution
  inferred, no publication/faculty mapping added or removed, and no
  canonical relationship data changed. The one derived count consequence
  (7 field-guide `publication_count` decrements) is the deduplication of
  that same duplicate and is traced in `02_…md`.
- **Publication attribution:** unchanged canonically. PUB-0113’s
  UNVERIFIED_ATTRIBUTION handling, DOI/authorship labels and faculty
  coverage classifications are all re-verified by the re-run suites
  (regression-15, regression-current 27/27, validate-website 0/0).

## 4. Publication association

- HEAD is the release-1.12 publication commit
  `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`; local `origin/main` equals
  HEAD (§1 of `01_…md`); the reflog shows no later commit. All I99/I101
  changes exist only as uncommitted working-tree modifications, and the
  local `Site/dist/` build that validates against them is git-ignored
  build output, not a deployment.
- Accordingly the live publication remains associated with commit
  `3eeaf50` on the available repository evidence, and **nothing was
  deployed by this audit**. This audit did not fetch the live site, so
  the association is stated as repository-evidenced (HEAD + tracking
  equality + no intervening commit), not live-fetched — recorded as part
  of qualification Q4 in `05_…md`.
