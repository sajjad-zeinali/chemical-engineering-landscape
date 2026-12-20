# 01 — Implementation report

Baseline HEAD `3eeaf505…` with the 12-file uncommitted Iteration 99 change
set present throughout and preserved. Internal repository not modified in
any way (no code synchronization, per constraint).

## F01 — Release 1.11 divergence documentation (append-only)

- New `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`:
  records the verified 29-file divergence (full table with per-side byte
  counts), sampled provenance evidence (public side carries I88 DIF-C2
  wording removal, MTH-057 relations, PUB-0166 supersession fields; internal
  side is the transfer-time source), and the disposition (public copy
  retained as-is; 1.12 verified byte-identical; addendum-not-rewrite rule
  for the future). The 1.11 transfer manifest and all payload files are
  untouched — no hashes fabricated, no history altered.
- `README.md` repository-layout row corrected: public copies present are
  1.1–1.7, 1.11, 1.12; 1.8–1.10 internal-only (never adopted by the website).
- **Deferred (constraint conflict, recorded honestly):** the Iteration 100
  plan also listed refreshing internal `PROJECT_STATUS.md` (stale facts:
  internal release "1.9", public "1.7", old HEADs, "247 untracked paths").
  This iteration's explicit out-of-scope list prohibits internal-repository
  modifications, so that file was **not** edited. The corrections needed are
  exactly those facts, now superseded by `01_REPOSITORY_AUTHORITY_AND_BASELINE`
  in the I100 report (internal HEAD `38a1653`, releases through 1.12 produced
  internally, 294 untracked paths at I100 inspection). Owner may apply later;
  no code depends on it.

## F02 — Current-release-derived validation counts

- New `Scripts/release_counts.py`: `current_release_id()` (from
  `Site/src/data/meta.json`), `expected_page_counts(root)` deriving all six
  expectations from `Data/Releases/<id>/…` (taxonomy/fields, faculty,
  trends, taxonomy/topics, config/vocabularies methods), with the preserved
  semantics that publication pages exclude `superseded_by` records (I71);
  `count_mismatches(root, dist)` for fixture-testable comparison.
- `validate_website.py` §3: frozen-lineage loads (`Data/taxonomy/…`,
  `Data/faculty/…`, `Data/trends/…`, `Data/config/…`) and the two emergency
  override patches (I71/I88) deleted; expectations now come solely from
  `expected_page_counts`, wrapped so a missing/unreadable release produces a
  clear validation error instead of a crash or silent pass.
- Verified today: release counts (67/101/22/248/219−1 superseded=218/66)
  equal the former frozen-derived expectations exactly, so the check list in
  the regenerated validation report is unchanged in values.

## F03 — Single freeze-governance authority

- `validate_website.py` §1 subset reimplementation (files-only, frozen-report
  amendments only) **deleted**. §1 now subprocess-runs
  `verify_freeze_checksums.py` — the sole governance implementation
  (categories, legal actions, amendment current-hash checks,
  `validation.script_checksums`) — records its summary line as a check, and
  on failure surfaces its problem lines (MISMATCH/MISSING/INVALID AMENDMENT,
  first 10) verbatim in the error list. Net coverage strictly increases:
  the 19 script checksums and amendment-legality checks now gate website
  validation. Regenerated report line: "verified: 92 amended: 17 problems: 0".

## F04 — Shared SHA-256 helper

- New `Scripts/_hashing.py` (`sha256_file`, identical 1 MiB-chunk semantics).
- Migrated: `builder_io.ReleaseIO.sha256` (now delegates), `validate_website`
  (`sha` alias), `verify_freeze_checksums` (`sha` alias, local copy deleted),
  `transfer_release_1_11.py` and `transfer_release_1_12.py` (`sha256` alias,
  local copies deleted). Not migrated (out of approved pipeline scope,
  documented): educational-layer transfers, phase2/phase3 validators,
  `validate_term_glosses`, `regression_current`, `regression_iteration_15`
  keep their local helpers with identical algorithms.
- Equivalence proven in `regression_iteration_101.py` against all four
  manifest systems (freeze files, freeze script checksums — honouring the
  two documented hash-refreshed amendments, release 1.12 manifest,
  website-data manifest) and by transfer 1.12 `--verify-only` passing with
  the migrated helper.

## F05 — Redundant work eliminated (narrowly)

- `validate_tier3_glosses.py` accepts `--skip-term-gloss`: skips its internal
  canonical-validator subprocess. `validate_website.py` passes the flag (it
  already ran the canonical validator once itself) — one execution per
  inventory per validation run. Standalone tier-3 runs are behaviourally
  unchanged (flag off by default; verified standalone PASS).
- `validate_website.py` gains an in-run `_read_page_text` cache used by §7
  (first-8-pages disclosure scan, previously re-read independently of §4)
  and §8's `_dist_text`/`_dist_raw` sampled-page probes. The §4 full link
  pass still streams uncached (3023 pages; no unbounded memory growth), and
  no cross-run/persistent state was introduced.

## F06 — Post-build release integrity (§2b)

- New `release_counts.verify_release_manifest(root, release_id,
  website_manifest_sha)`: every manifest entry exists with matching sha256;
  manifest self-hash verified when `MANIFEST_SELF_SHA256.txt` present; exact
  on-disk file set (entries + manifest files; unexpected files reported);
  recorded website-manifest SHA compared with the actual manifest hash.
  Internal-only exclusions are not demanded (they are absent by design in
  the public copy).
- `validate_website.py` §2b runs it every validation with problems surfaced
  as errors; current release verifies clean ("0 problem(s)").

## Exact files changed

Hand-edited (9): `Scripts/builder_io.py`, `Scripts/validate_website.py`,
`Scripts/verify_freeze_checksums.py`, `Scripts/validate_tier3_glosses.py`,
`Scripts/transfer_release_1_11.py`, `Scripts/transfer_release_1_12.py`,
`README.md` (F09 line), plus 2 new modules `Scripts/_hashing.py`,
`Scripts/release_counts.py`, new `Scripts/regression_iteration_101.py`, new
`Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`.

Regenerated/updated by running the validators (content reflects the new
checks, verdict unchanged): `Reports/WEBSITE_VALIDATION_REPORT.md` (freeze
line now via verifier summary; new §2b line; all values otherwise identical).

Explicitly **not** changed: all Iteration 99 files' content (builder
regeneration byte-identical — see `02_…md`), every file under
`Data/Releases/`, `Site/src/data/*`, `Site/public/*`, `Site/src/content/*`,
templates, and the entire internal repository.

*Incident note:* during this iteration `Scripts/regression_iteration_99.py`
was briefly overwritten with a placeholder by a mistaken write; it was
immediately rewritten from the session-authored content (including the
chunk-search fix) and re-verified passing all 24 checks before any other
work proceeded. No other file was affected.
