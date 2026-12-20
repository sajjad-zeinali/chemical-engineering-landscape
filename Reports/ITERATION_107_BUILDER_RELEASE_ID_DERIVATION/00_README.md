# Iteration 107 — Builder Release-ID Derivation (Roadmap Step 4)

**Type:** implementation of Step 4 only from the Iteration 103 roadmap,
after reading the Iteration 103–106 reports. **Date:** 2026-12-20.
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, 23 tracked
modifications at start (20 × I99/I101 + `pages.yml` I104 + `global.css`
I105 + `transfer_educational_layer_1_2.py` I106), all preserved.

## Verdict: PASS

- **Authoritative metadata source:** `Site/src/data/meta.json` —
  specifically its `release_id`, `release_manifest_sha256` and
  `data_source` fields, cross-checked against
  `Data/Releases/<release_id>/RELEASE_MANIFEST.json` (its hash and its
  own `release_id`). This is the same source the validators already use
  (`release_counts.current_release_id`, I101-F02; website §2b/§3,
  regression-current, regression-101).
- **Exact files changed:** 2 —
  `Scripts/build_website_data.py` (tracked, already modified by I99;
  Step-4 hunks added within the same file) and
  `Scripts/release_counts.py` (untracked since I101; gains the shared
  `resolve_active_release()` helper). The builder now contains **zero**
  `CONTENT-RELEASE-1.12` literals — including in generated-output note
  strings, which now interpolate the resolved `RELEASE_ID`. There is no
  fallback release anywhere: missing, malformed or conflicting metadata
  fails closed before anything is read or written.
- **Generated outputs byte-identical:** all 142 manifest-listed
  generated files hash-identical before/after a full builder run with
  the derived ID (`02_…md` §3). Astro build therefore skipped, with
  reason documented.
- **Fixture/negative tests: 25/25 PASS**, including a different valid
  release (`CONTENT-RELEASE-9.99`) resolving without source edits,
  8 invalid-ID shapes, missing/malformed/non-object metadata, three
  conflict classes, and two full builder fail-closed runs in isolated
  replica roots (exit ≠ 0, `FAIL CLOSED`, zero output files written).
- **Builder and validators now agree:** both resolve
  `CONTENT-RELEASE-1.12` from the same meta source through the same
  module; the full battery (freeze, educational-layer, transfer 1.12,
  discovery, regressions 15/96/99/current/101, website validation)
  is green.
- **Integrity:** 23 pre-existing modifications preserved (builder file
  excepted by design — its Step-4 hunks are the change; every other file
  hash-identical, incl. `pages.yml`, `global.css`, the I106 transfer
  script, and the intact I104 snapshot copies); historical/freeze-pinned
  scripts untouched; Release 1.12 unchanged; no commit/push/deploy.

**Step 4 is complete, and Step 5 (optional test/plumbing consolidation)
is safe to begin** as its own iteration. One operational consequence to
note for the future (documented in `01_…md`): bumping to a new release
now starts by updating `meta.json`’s three fields to the new manifest,
after which the builder regenerates `meta.json` from the verified
release — the fail-closed cross-checks make a stale or tampered value
abort the build rather than build the wrong release.

| File | Content |
|---|---|
| 01_AUTHORITY_AND_IMPLEMENTATION.md | Authority trace, hard-coded-pin inventory, exact implementation |
| 02_FIXTURE_AND_NEGATIVE_TESTS.md | 25 fixture/negative/runtime asserts with results |
| 03_VALIDATION_RESULTS.md | Byte-identical proof, battery, Astro-skip rationale |
| 04_DIFF_AND_INTEGRITY.md | Final diff, preservation verification, readiness for Step 5 |
