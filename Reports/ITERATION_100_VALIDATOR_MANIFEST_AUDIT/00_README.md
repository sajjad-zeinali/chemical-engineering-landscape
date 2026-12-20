# Iteration 100 — Codebase Optimization Baseline & Validator/Manifest Audit

**Type:** read-only investigation. Nothing in either repository was modified;
this report folder (in the public repository, the code authority — see
`01_…md`) is the only creation. **Date:** 2026-12-20. No packages installed,
no `.env`/credentials opened, no commits.

## Headline conclusions

1. **Authority is split, and the split must be respected by the cleanup
   program.** The *internal* repository
   (`Chemical_Engineering_Research_Landscape`, HEAD `38a1653`, 1.7-era) is the
   authoritative **scientific production** workspace: it authors corrections
   and builds immutable content releases. The *public* repository
   (`chemical-engineering-landscape`, HEAD `3eeaf505`) is the authoritative
   **code** repository for the builder, validators, manifests and website —
   every implementation exercised by Iterations 61–99 lives there. Cleanup of
   validator/manifest *code* therefore belongs in the public repository;
   release *production* stays internal, connected by the controlled transfer
   scripts that live in the public repository.
2. **Iteration 99 changes are NOT present in the internal repository** (no
   `_related_fld_pairs`, `scrollTrailIntoView`, `sub_full`, or word-boundary
   `short()` there; its builder is the 36 KB 1.7-era monolith vs the public
   78 KB modular builder). They do not need synchronization *into* internal —
   internal website code is a frozen ancestor, not a mirror. What needs
   control is the opposite direction at release time: the pinned-hash transfer
   gate, which is exactly how 1.12 moved safely.
3. **Exact defects worth fixing (Iteration 101 scope):** (a) `validate_website`
   route expectations still load counts from the frozen Phase-3 `Data/`
   lineage for fields/faculty/trends/topics while publications/methods were
   already emergency-patched to the release (I71/I88) — the next release count
   change will silently misvalidate; (b) freeze-governance logic is implemented
   twice with different strictness (`validate_website` §1 vs
   `verify_freeze_checksums`); (c) ≥10 copies of the identical sha256 helper;
   (d) the public 1.11 release copy diverged post-transfer in 29 files with no
   record in its transfer manifest (1.12 is clean — byte-identical); (e) minor
   doc drift (public README claims releases 1.1–1.12 but 1.8–1.10 are
   internal-only; internal `PROJECT_STATUS.md` is stale).

| File | Content |
|---|---|
| 01_REPOSITORY_AUTHORITY_AND_BASELINE.md | Both repos: HEAD/branch/status, file-by-file equivalence, I99 presence, authority decision |
| 02_VALIDATION_PIPELINE_MAP.md | Complete pipeline: 4 manifest systems, builder gate, validators, regressions, transfer, internal pipeline |
| 03_FINDINGS_AND_EVIDENCE.md | 9 findings (F01–F09) with evidence, affected files, severity, recommendation; intentional differences separated |
| 04_REMEDIATION_PLAN.md | Minimal Iteration 101 scope and the tests that prove no guarantee is weakened |
