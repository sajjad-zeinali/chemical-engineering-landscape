# Iteration 101 — Validator/Manifest Reconciliation

**Type:** narrow implementation of the approved Iteration 100 findings
(F01–F06) in the public repository only. **Date:** 2026-12-20.
**Baseline:** `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` plus the uncommitted
Iteration 99 change set (12 tracked files), which is preserved intact — no
I99 file was reverted, reset or overwritten. No commit, push, deploy or
publish; no new dependencies; internal repository untouched.

## Outcome

| Finding | Outcome |
|---|---|
| F01 1.11 divergence docs | **Resolved (documentation).** Append-only addendum lists all 29 divergent files with provenance; README release-availability corrected (1.8–1.10 internal-only). No history rewritten, no hashes fabricated, 1.12 untouched. Internal `PROJECT_STATUS.md` refresh **deferred** — internal-repo modifications are out of scope for this iteration; exact stale facts recorded in `01_…md`. |
| F02 Release-derived counts | **Resolved.** `validate_website` §3 now derives all six expectations from the current release via new `Scripts/release_counts.py`; frozen-lineage loads removed. |
| F03 Single freeze authority | **Resolved.** Website validator §1 delegates to `verify_freeze_checksums.py` (subprocess, problem lines surfaced verbatim) — script checksums and amendment legality now gate the website validation too. Subset reimplementation deleted. |
| F04 Shared sha256 helper | **Resolved.** New `Scripts/_hashing.py`; migrated builder_io, validate_website, verify_freeze_checksums, both release-transfer scripts. Equivalence proven against all four manifests. |
| F05 Redundant work | **Resolved.** Tier-3 gloss validator accepts `--skip-term-gloss` (website validator runs the canonical inventory exactly once; standalone behaviour unchanged); in-run page-text cache for §7/§8 sampled pages. No persistent cache. |
| F06 Post-build release integrity | **Resolved.** New `validate_website` §2b re-verifies every release-manifest entry hash, the self-hash, the exact on-disk file set, and agreement with the website-data manifest's recorded SHA — detects the F01 recurrence pattern on the current release. |

**Validation verdict: PASS** — builder regeneration is **byte-identical**
(76/76 generated files hash-identical before/after); full battery green:
`validate_website` 0/0, `verify_freeze_checksums` PASS, discovery validator
0/0, regressions 15/96/99/current/101 all pass; transfer 1.12
`--verify-only` PASS; transfer 1.11 `--verify-only` now explicitly reports
the documented F01 divergence. Six required negative tests pass on isolated
scratch fixtures (removed afterwards).

| File | Content |
|---|---|
| 01_IMPLEMENTATION_REPORT.md | Per-finding implementation, exact files (incl. regenerated-validator report), incident note, deferred items |
| 02_VALIDATION_AND_NEGATIVE_TESTS.md | Battery results, byte-identical proof, fixture-by-fixture negative-test evidence |
| 03_FINDING_DISPOSITION.csv | One traceable row per finding F01–F06 |
| 04_REPOSITORY_INTEGRITY.md | Release 1.12 integrity, I99 preservation, internal-repo untouched, final git state |
