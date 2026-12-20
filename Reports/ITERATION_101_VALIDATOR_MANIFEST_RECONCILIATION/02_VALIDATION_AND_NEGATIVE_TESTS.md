# 02 — Validation and negative tests

## Byte-identical regeneration proof

Before running the builder, SHA-256 of all 76 generated files
(`Site/src/data/*.json`, `Site/public/*.json`, search shards, evidence-data,
downloads, compare-index) was recorded; after `python
Scripts/build_website_data.py` (release verified 125 files; edges 15,127;
skipped 0) all 76 hashed **identical** — "DIFFERING: NONE". The F04 helper
swap and all validator-side changes therefore alter no generated output.
`npm run build` then rebuilt 3,022 pages for the dist-level checks.

## Existing battery (all PASS)

| Command | Result |
|---|---|
| `python Scripts/regression_iteration_101.py` | **17/17 PASS** (below) |
| `python Scripts/regression_iteration_99.py` | PASS (24 checks; also re-verified after its restore — see 01) |
| `python Scripts/regression_iteration_96.py` | PASS (13 checks) |
| `python Scripts/regression_iteration_15.py` | PASS (25 checks) |
| `python Scripts/regression_current.py` | PASS (all R-checks) |
| `python Scripts/validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 (identical link count to pre-101 run) |
| `python Scripts/verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 |
| `python Scripts/transfer_release_1_12.py --verify-only` | PASS — source 133 / public 125 verified with migrated helper |
| `python Scripts/transfer_release_1_11.py --verify-only` | **FAIL (expected, documented):** "transfer manifest hashes do not match recomputed manifests" — the F01 divergence now surfaces explicitly instead of passing silently. This is the detection working as intended; the addendum is the record of record. |
| `python Scripts/validate_tier3_glosses.py` (standalone, no flag) | PASS — default internal term-gloss run preserved |

## Required negative tests (isolated fixtures in `regression_iteration_101.py`)

All fixtures are built under a fresh temp directory and removed in a
`finally` block; canonical files were only read.

1. **Tampered transferable release file detected** — fixture release copy
   verified clean, then one payload byte appended →
   `verify_release_manifest` reports "release hash mismatch". Also:
   unexpected extra file → "unexpected file in release copy"; wrong recorded
   website-manifest SHA → "different release manifest SHA". **PASS**
2. **Tampered build script detected** — isolated freeze root (copied
   `verify_freeze_checksums.py` + `_hashing.py`, fixture manifest with a
   `script_checksums` entry): clean root passes; append to the tool file →
   exit 1 with `SCRIPT MISMATCH`. **PASS** (Pre-101, `validate_website` §1
   would not have checked this at all; the delegated verifier does.)
3. **Invalid amendment rejected** — same fixture: canonical-data file
   tampered + amendment claiming `canonical-data`/`hash-refreshed` with
   matching current hash → exit 1 with `INVALID AMENDMENT` (category legality
   enforced regardless of hash agreement). **PASS**
4. **Valid newer release with changed counts accepted** — fixture
   `CONTENT-RELEASE-9.99` with 2 fields / 1 faculty / 1 trend / 3 topics /
   3 publications (1 superseded) / 2 methods + matching stub dist →
   `expected_page_counts` returns the new values (publications = 2,
   superseded excluded) and `count_mismatches == []`. **PASS**
5. **Genuine count mismatch rejected** — same fixture with one publication
   page removed → mismatches `[("publication pages", 1, 2)]`. **PASS**
6. **Shared helper equivalence across all four manifests** — helper
   reproduces every hash in: freeze `files` (90) and `script_checksums`
   (19) (honouring the two documented hash-refreshed amendments, whose
   current hashes the helper also reproduces), release 1.12 manifest (125),
   website-data manifest (142). Archived-and-absent freeze entries skipped
   exactly as the verifier treats them. **PASS**

Plus real-tree assertions: release-derived expected counts equal
67/101/22/248/218/66, real dist has zero mismatches, and the real current
release re-verifies clean under §2b logic.

## Notes on test repairs during 101

- The first F04 freeze assertion failed on the 2 amended entries
  (`Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json`,
  `Scripts/validate_phase3.py`) — the helper was *correct*; the test now
  honours valid amendments exactly as the freeze verifier does. No product
  code was changed for this.
- `validate_website`'s regenerated report diff is limited to the check list
  (freeze line via verifier summary "verified: 92 amended: 17"; new §2b
  line "0 problem(s)"); verdict, page/link counts unchanged.
