# 05 — Findings, qualifications, deferred items, and readiness

## Verdict restated: PASS_WITH_QUALIFICATIONS — ready for the next phase

**The repository is ready to proceed to the separately scoped codebase
optimization and cleanup phase.** Iterations 99 and 101 are intact,
complete and consistent with their reports in every load-bearing
respect; the independently re-run battery (freeze, transfer 1.12,
discovery, website, regressions 15/96/99/current/101, tier-3 standalone)
is fully green; Release 1.12 and the `3eeaf50` publication association
are unchanged. The qualifications below are documentation-precision and
minor-hardening items, none of which blocks the next phase. This audit
does not begin that phase, and made no commit, push, deployment or
modification to any existing file.

## Qualifications

### Q1 — Regression-99 recovery is functionally complete, not byte-verifiable

`Scripts/regression_iteration_99.py` matches the documented 24-check
inventory exactly (including the chunk-search fix) and passes 24/24, but
no trustworthy byte baseline exists (untracked, never committed, no
recorded hash in I99/I101 reports), so byte-identical recovery is
neither claimed nor claimable. Current baseline recorded by this audit:
8,079 bytes, SHA-256
`920c90f8a690300d4275d461e7900f6e8f02169ff9035dea918c5e2bea0251c8`.
*Next-phase action (owner/commit-time, not this audit):* preserve this
hash as the baseline when the file is first committed.

### Q2 — I99 report precision (derived-data description)

Two statements in the I99 implementation report are imprecise against
the actual diff, in ways fully traced in `02_…md` §4: (a) field-guide
regenerated diffs are not “exclusively” boundary cuts — 7
`publication_count` values decrease by 1 as the direct, intended
consequence of excluding superseded PUB-0166 via `pubs_by_faculty`
(AUT-009’s 7 fields); (b) the “publication_count basis … deliberately
unchanged” note describes the faculty-count path, which is indeed
unchanged, while the distinct field-guide path changes. The data is
correct (duplicate deduplicated, survivor retained); only the prose
under-describes it. No correction to data is needed; readers should use
`02_…md` §4 as the precise inventory.

### Q3 — Minor hardening candidates (for the next phase’s scope decision)

1. **§2b self-hash conditional:** `verify_release_manifest` verifies
   `MANIFEST_SELF_SHA256.txt` only when present (`release_counts.py`
   lines 96–102); deleting that single file would pass §2b (the transfer
   gate still catches it). Recommend requiring the file for the current
   release.
2. **Import convention:** `_hashing`/`release_counts` imports assume
   `Scripts/` is `sys.path[0]` (script execution) — the established
   `builder_*` pattern, documented in `_hashing.py`. A path guard or
   relative import would make library-style imports robust; decide in
   the cleanup phase, do not assume.
3. Cosmetic only: dead `dups` computation at
   `regression_iteration_99.py` lines 75–76 (overwritten by the correct
   `Counter` version); unused `count_mismatches` import in
   `validate_website.py` line 9. Both harmless.

### Q4 — Evidence boundaries of this audit

- Live-site association with `3eeaf50` is repository-evidenced (HEAD,
  tracking equality, reflog), not live-fetched; no fetch/deploy was
  performed.
- Dist-level regression assertions read the pre-existing I101-built
  `Site/dist/` (3,023 pages); this read-only audit did not rebuild it.
  All dist markers pass, but a rebuild is part of the normal next-phase
  validation, not a gap requiring browser re-testing here.
- The I101 report’s “Hand-edited (9)” counting sentence is arithmetically
  ambiguous; its file inventory nevertheless reconciles exactly to git
  (`01_…md` §2).

## Deferred items — recorded, explicitly not fixed

1. **Stale internal `PROJECT_STATUS.md`.** Per I100
   (`01_REPOSITORY_AUTHORITY_AND_BASELINE.md` §§ Internal repository):
   the untracked internal status document still records internal release
   1.9 / public 1.7 and an older public HEAD, while the measured internal
   state at I100 inspection was HEAD `38a1653…`, 0 tracked modifications,
   294 untracked paths, releases through 1.12 produced internally. I101
   deferred the refresh because internal-repository modification was out
   of scope; this audit likewise did not touch it. Owner may refresh it
   in the internal repo at any time; no public code depends on it.
2. **Release 1.11 post-transfer divergence (documented, retained).**
   29 common files differ between the internal transfer-time source and
   the public copy (public side newer; full table in
   `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`).
   Public copy retained as-is to preserve website history; 1.11 is
   superseded by the byte-identical 1.12. Independently re-confirmed in
   this audit: `transfer_release_1_11.py --verify-only` exits 1 at the
   manifest cross-check, i.e. the divergence now surfaces loudly instead
   of passing silently. No history was rewritten and no hash fabricated.
3. **Canonical PUB-0166 publink cleanup** (I99 §B deferred): flagging/
   removing the superseded link row in the release
   `publication_links.json` belongs to the next governed content
   amendment with correction history. Derived outputs no longer surface
   the duplicate anywhere.
4. **PS cross-reference census** (I99 §A deferred): remaining reciprocal
   register edges (e.g. PS-01↔PS-06, PS-01↔PS-03, PS-02↔PS-03 reverses,
   PS-04 type adjudication) require per-row governed evidence assessment
   in a future release amendment. Discovery traversability no longer
   depends on them; the register is unchanged by design.
5. **I95B-07…13 residual presentation findings** remain as dispositioned
   in the 95B audit (out of I99 scope, untouched since).

## Recommended sequencing for the next (separately scoped) phase

1. Snapshot-preserve the current state first (20 tracked modifications,
   5 new untracked code/doc files, all prior untracked reports — see
   `01_…md` inventories and hashes) before any optimization begins.
2. Decide Q3 items explicitly (require §2b self-hash file; import
   robustness) rather than discovering them mid-refactor.
3. Record the `regression_iteration_99.py` baseline hash (Q1) in the
   commit that first tracks the file.
4. Rebuild `Site/dist/` and re-run the same battery used here
   (freeze → transfer 1.12 verify-only → discovery → regressions
   15/96/99/current/101 → website validation) as the next phase’s
   before/after gate; expect the 1.11 verify to keep failing by design.

No further action is taken in Iteration 102. Audit complete.
