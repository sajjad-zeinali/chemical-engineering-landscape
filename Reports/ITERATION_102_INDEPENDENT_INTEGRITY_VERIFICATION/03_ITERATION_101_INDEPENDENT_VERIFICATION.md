# 03 — Iteration 101 independent verification

Method: direct code inspection of every I101 diff hunk and new module,
plus independent re-execution of the validation battery. The I101
regression suite was **re-run by this audit** (not merely trusted), which
re-executes its six negative-test fixtures in isolated temp directories.
The builder was **not** re-run (read-only constraint); builder-output
equivalence is established by code identity plus the F04 evidence below,
as stated in each section.

## F01 — Release 1.11 divergence documentation

- `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md` (new,
  untracked) lists all 29 divergent files with per-side byte counts and
  sampled provenance; it supplements, and does not modify, the 1.11
  transfer manifest or any payload. `README.md` line corrected to
  “Public copies present here: 1.1–1.7, 1.11, 1.12 (releases 1.8–1.10
  were internal-only…)”.
- Independent re-run: `python Scripts/transfer_release_1_11.py
  --verify-only` → **exit 1**, “FAIL: transfer manifest hashes do not
  match recomputed manifests” — exactly the documented F01 surfacing
  (source 133 and destination 125 file hashes and the exact file set
  pass first; the failure is the recorded-vs-recomputed manifest
  cross-check). This is the detection working as designed; disposition
  remains deferral (see `05_…md`).

## F02 — Release-derived validation counts (`Scripts/release_counts.py`)

- `expected_page_counts(root)` (lines 34–58) derives all six expectations
  from `Data/Releases/<release_id>/…` where `release_id` comes from
  `Site/src/data/meta.json` (`current_release_id`, lines 26–27):
  taxonomy/fields, faculty, trends, taxonomy/topics, publications
  (excluding `superseded_by`, preserving I71 semantics) and
  `config/vocabularies.json` methods (I88 semantics).
- `validate_website.py` §3 (lines 88–98) now calls
  `expected_page_counts(ROOT)` inside a try/except that converts a
  missing/unreadable release into a validation error. The frozen-lineage
  loads (`Data/taxonomy/…`, `Data/faculty/…`, `Data/trends/…`,
  `Data/config/…`) and both emergency override patches are deleted —
  confirmed by inspection and by grep (no remaining frozen-lineage load
  in the file).
- Observed values today: 67/101/22/248/218/66, identical to the former
  frozen-derived expectations (`validate_website` report lines 11–16;
  regression-101 F02 checks PASS in this audit’s re-run).

## F03 — Single freeze authority

- `validate_website.py` §1 (lines 32–53) subprocess-runs
  `verify_freeze_checksums.py` (path resolved from `__file__`), records
  its `verified: …` summary line as a check, and on non-zero exit
  surfaces up to 10 `MISMATCH`/`MISSING`/`INVALID AMENDMENT` lines
  verbatim as errors. The former files-only subset reimplementation is
  deleted. Coverage therefore strictly increases (script checksums and
  amendment-category legality now gate website validation).
- Independent re-runs: `verify_freeze_checksums.py` → “verified: 92
  amended: 17 problems: 0”, exit 0; `validate_website.py` → freeze line
  “verified: 92 amended: 17 problems: 0; exit 0”. Regression-101 F03
  fixtures (clean root passes; tampered tool → `SCRIPT MISMATCH`;
  invalid canonical-data amendment → `INVALID AMENDMENT`) PASS.

## F04 — Shared SHA-256 helper (`Scripts/_hashing.py`)

- New helper (19 lines): binary read in 1 MiB chunks
  (`f.read(1 << 20)`), hex digest — character-identical algorithm to
  every former copy (verified against the removed bodies in the diffs).
- Migrated consumers, consistently aliased: `builder_io.ReleaseIO.sha256`
  delegates (lines 11, 20–22); `validate_website` (`sha`, line 8);
  `verify_freeze_checksums` (`sha`, line 30); `transfer_release_1_12`
  (`sha256`, line 39); `transfer_release_1_11` (`sha256`, line 48);
  plus new consumers `release_counts` and `regression_iteration_101`.
  Grep over `Scripts/` confirms the only remaining local `hashlib.sha256`
  file-hash copies are the documented out-of-scope tools
  (`validate_phase2/3`, educational-layer transfers, `regression_current`,
  `regression_iteration_15`, archives) — matching the I101 report’s
  “not migrated” list exactly.
- Equivalence independently re-established a posteriori: regression-101
  F04 checks reproduce **every** entry of all four manifest systems
  (freeze files 90 present, freeze `script_checksums` 19, release 1.12
  manifest 125, website-data manifest 142; two hash-refreshed freeze
  amendments honoured exactly as the verifier honours them) — all PASS
  in this audit’s re-run; and transfer 1.12 `--verify-only` passes with
  the migrated helper (source 133, public 125, exit 0).
- Convention note (qualification Q3): imports rely on `Scripts/` being
  `sys.path[0]` (script execution), the pre-existing pattern for all
  `builder_*` modules, documented in `_hashing.py` lines 7–9. Running
  the scripts as `python Scripts/<name>.py` — the documented invocation
  everywhere — works; importing them as libraries from another directory
  without `Scripts/` on the path would fail at import. Pre-existing
  pattern, not a new risk class.

## F05 — Redundant work eliminated

- `validate_tier3_glosses.py` accepts `--skip-term-gloss` (lines
  140–150): when present it skips its internal canonical-validator
  subprocess and says so in its PASS line; default (standalone)
  behaviour is unchanged (lines 157–161). `validate_website.py` runs
  `validate_term_glosses.py` itself once (lines 296–305) and passes
  `--skip-term-gloss` to tier-3 (line 313) — one canonical execution per
  inventory per run.
- Independent re-runs: standalone tier-3 → “PASS: tier3 inventory intact
  (6 approved scoped, 4 rejected unpublished); canonical 51-gloss
  validator green”, exit 0; full website validation → exit 0 with both
  gloss checks at exit 0. Regression-101’s static F05 wiring check PASS.
- Page-text cache: module-level `_page_cache` dict + `_read_page_text`
  (lines 19–26), used only by §7 sampled pages (line 212) and §8’s
  `_dist_text`/`_dist_raw` probes (lines 218–228). The §4 full link pass
  still opens each of the 3,023 pages directly (lines 132–133). The
  cache lives only for the process and is never written to disk — there
  is no cross-run or persistent cache. Confirmed by inspection; no
  `.cache`-like artifact was introduced anywhere in the diff.

## F06 — Post-build release integrity (§2b)

- `release_counts.verify_release_manifest` (lines 71–116): every
  manifest entry must exist with matching SHA-256; the manifest
  self-hash is verified when `MANIFEST_SELF_SHA256.txt` is present
  (lines 96–102); the on-disk set must equal entries + manifest files,
  with unexpected files reported (lines 103–109); and, when supplied,
  the website-data manifest’s recorded release-manifest SHA must equal
  the actual `RELEASE_MANIFEST.json` hash (lines 110–115).
  `validate_website.py` §2b (lines 61–74) runs it on every validation
  and surfaces problems as errors.
- Observed: “Current release manifest re-verified (CONTENT-RELEASE-1.12):
  0 problem(s)”; regression-101 F06 real-tree and fixture checks PASS
  (tamper, unexpected file, wrong recorded SHA all detected; clean
  fixture passes).
- Qualification Q1 (minor): if `MANIFEST_SELF_SHA256.txt` itself were
  deleted, §2b would treat the expected set as entries + manifest only
  and would not flag the deletion (the transfer gate, which hard-codes
  the expected set including the self-hash file, still would). The
  “when present” behaviour is documented in the docstring; for the
  current release the file is present and verified. Recommended
  hardening for the next phase: require the self-hash file outright for
  the current release.

## Builder-output and payload non-interference

- The only I101 hunk touching the builder path is `builder_io.py`’s
  delegation to the identical helper (F04 above). `build_website_data.py`
  and `builder_text.py` diffs vs HEAD contain only Iteration 99 hunks.
  No file under `Data/Releases/`, `Site/src/data/`, `Site/src/content/`
  or `Site/public/` was changed by I101 as a tracked modification
  (the data diffs present are exactly the I99 regeneration set, §2 of
  `02_…md`); the release-manifest schema and builder output format are
  untouched. I101’s byte-identical-regeneration claim is therefore
  consistent with everything observable without re-running the builder;
  the migrated helper is independently proven equivalent by F04.

## Independent validation battery (this audit, read-only)

| Command | Result |
|---|---|
| `python Scripts/verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 |
| `python Scripts/transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 |
| `python Scripts/regression_iteration_15.py` | PASS — all current-release checks (exit 0) |
| `python Scripts/regression_iteration_96.py` | PASS — 13/13 |
| `python Scripts/regression_iteration_99.py` | PASS — 24/24 |
| `python Scripts/regression_current.py` | PASS — 27/27 |
| `python Scripts/regression_iteration_101.py` | PASS — 17/17 (incl. all negative fixtures) |
| `python Scripts/validate_tier3_glosses.py` (standalone) | PASS — canonical validator green |
| `python Scripts/validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981; report hash unchanged by the re-run |
| `python Scripts/transfer_release_1_11.py --verify-only` | FAIL (expected, documented F01 divergence) — exit 1, manifest cross-check |

No browser or screenshot suite was re-run: no implementation or report
evidence from this audit gave a specific reason to doubt the I99
live-browser verification, and reproducing it is outside the smallest
sufficient read-only set. The dist-level assertions inside the
regression suites (which read the existing I101-built `Site/dist/`) all
pass; see the limitation noted in `05_…md`.
