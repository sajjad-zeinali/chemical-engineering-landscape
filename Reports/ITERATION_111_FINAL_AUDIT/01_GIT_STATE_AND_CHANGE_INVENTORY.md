# 01 — Git State and Change Inventory

## 1. Baseline verification

| Item | Expected | Measured at audit start |
|---|---|---|
| Branch | — | `main` |
| HEAD | `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` | **identical** (`git rev-parse HEAD`) |
| HEAD subject | publish Release 1.12 | `feat: publish scientifically verified content release 1.12` |
| Remote tracking | — | `main...origin/main` (no ahead/behind shown); all accumulated changes are **uncommitted** working-tree state |
| Well-formed EOL policy | — | `.gitattributes` is `* -text` (no EOL conversion on commit) |

No staged changes (`git diff --cached` empty). The entire Iterations 99–110 accumulation lives in the working tree.

## 2. Tracked modifications (28 files, +1,472 / −2,649 lines vs HEAD)

Every file is attributable to a documented iteration; **no unexpected tracked change was found.**

| File | Iteration(s) | Nature |
|---|---|---|
| `.github/workflows/pages.yml` | I104 | +10 lines: five regression steps inserted before artifact upload |
| `README.md` | I101 | Release-availability correction (1.8–1.10 internal-only) |
| `Reports/WEBSITE_VALIDATION_REPORT.md` | I101 + regenerated I110 | Validator output; derived-count line 142 → 155 |
| `Scripts/build_website_data.py` | I99 + I107 + I110 | PUB-0166 exclusion, `sub_full`, FLD↔FLD symmetrisation, release-ID derivation, edge-shard emission |
| `Scripts/builder_io.py` | I101 | SHA-256 delegated to `_hashing.sha256_file` |
| `Scripts/builder_text.py` | I99 | `short()` word-boundary truncation |
| `Scripts/regression_current.py` | I109 | R11c retargeted to extracted `src/scripts/*.ts` (I110/I101 did not touch it) |
| `Scripts/regression_iteration_96.py` | I110 | Shard-merge adaptation |
| `Scripts/transfer_educational_layer_1_2.py` | I106 | Local `sha256()` replaced by shared helper |
| `Scripts/transfer_release_1_11.py` | I101 | Shared helper |
| `Scripts/transfer_release_1_12.py` | I101 | Shared helper |
| `Scripts/validate_discovery_relationships.py` | I110 | Shard merge + completeness asserts |
| `Scripts/validate_tier3_glosses.py` | I101 | `--skip-term-gloss` flag |
| `Scripts/validate_website.py` | I101 | Freeze delegation (§1), release re-verification (§2b), release-derived counts (§3), shared helper, page cache |
| `Scripts/verify_freeze_checksums.py` | I101 | Shared helper |
| `Site/public/discovery-index.json` | I99 + I110 (generated) | Sharded main index (edges → `edge_shards` map) |
| `Site/public/search-index/{claim,faculty,field,question,topic}.json` | I99 (generated) | `short()` propagation; faculty `AUT-009` rels PUB-0166 removal |
| `Site/src/data/field_guides.json` | I99 (generated) | Truncation text changes + 7 `publication_count` decrements (see `03_…md` §4) |
| `Site/src/data/website-data-manifest.json` | I99 + I110 (generated) | 142 → 155 files (+13 shards); 7 entries rehashed |
| `Site/src/pages/compare/index.astro` | I109 | Inline script extracted (−736 lines net) |
| `Site/src/pages/explore/index.astro` | I99 + I110 | Focus/scroll/`sub_full` (I99); lazy shard loader (I110) |
| `Site/src/pages/institutions/index.astro` | I99 | Unmapped-ID join rendering |
| `Site/src/pages/search/index.astro` | I109 | Inline script extracted (−656 lines net) |
| `Site/src/styles/global.css` | I105 | 7 dead CSS groups removed (−23/+1 lines) |

Count reconciliation with prior reports: I102/I103 measured 20 (I99+I101) → I104 +1 = 21 → I105 +1 = 22 → I106 +1 = 23 → I107 added none new (modified already-tracked builder + untracked `release_counts`) → I108 +0 = 23 → I109 +3 = 26 → I110 +2 = **28**. Matches the measured tree exactly. (I108's correction of its brief's "25" to the measured 23 is consistent with this chain.)

## 3. Untracked files (381)

| Class | Count | Release relevance |
|---|---:|---|
| `Scripts/` sources | 5 | **Critical — CI imports/executes 4 of them** (see below) |
| `Site/src/scripts/*.ts` | 2 | **Critical — Astro build imports both** |
| `Site/public/discovery-edges/*.json` | 13 | Generated shards; listed in website-data-manifest; CI builder regenerates them, but tracked-generated convention and local §2 checks require them present |
| `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md` | 1 | I101 documentation of the 1.11 divergence; should be committed with I101 |
| `Reports/**` | 360 | Historical iteration evidence (I24, PI25–32, I80–I110, governance/stage folders, screenshots). No runtime dependency; commit decision is the owner's (see §5) |

Critical untracked sources, individually:

| Path | Introduced | Needed by |
|---|---|---|
| `Scripts/_hashing.py` | I101 | builder_io, validate_website, verify_freeze, transfer_1_11/1_12/edu_1_2, release_counts, regression_101 |
| `Scripts/release_counts.py` | I101 (+I107 `resolve_active_release`) | builder (fail-closed release resolution), validate_website §2b/§3 |
| `Scripts/regression_iteration_99.py` | I99 (+I110 merge hunk) | CI step |
| `Scripts/regression_iteration_101.py` | I101 | CI step |
| `Scripts/transfer_educational_layer_1_1.py` | pre-I99 historical tool | nothing at runtime; referenced only by `Scripts/archive/README.md` and old reports — owner commit/archive decision |
| `Site/src/scripts/search.ts` | I109 | `pages/search/index.astro` import |
| `Site/src/scripts/compare.ts` | I109 | `pages/compare/index.astro` import |

**Failure mode if only tracked files are committed:** CI builder fails immediately (`ModuleNotFoundError: _hashing`), and even past that, `npm run build` fails on the missing `.ts` imports and the regression steps fail on missing scripts. This is the single most likely release-process accident; see F-111-02.

## 4. I104 baseline-snapshot reconciliation

The I104 preservation snapshot (`C:\Users\AST\AppData\Local\Temp\opencode\iteration104-baseline-snapshot\`, outside the repo) still exists and all five snapshot copies re-hash to the manifest values. Current-tree reconciliation for those five files:

- `_hashing.py`, `regression_iteration_101.py`, `transfer_educational_layer_1_1.py` — **unchanged** since I104 (SHA-256 match).
- `release_counts.py` — changed by exactly the I107 addition (+57 lines, `resolve_active_release`); no other delta vs snapshot copy (`git diff --no-index`).
- `regression_iteration_99.py` — changed by exactly the I110 shard-merge hunk (+5/−1); original preserved in the snapshot (still available for byte-level recovery, closing I102-Q1 for this file going forward).

## 5. The historical-report backlog (owner decision, not an audit defect)

360 untracked report files span I24–I110 plus governance stages. They are evidence, repeatedly preserved by every iteration's brief, and none is imported by code. They should **not** be deleted (they are the audit trail for Releases 1.11/1.12 governance). The owner should decide, as one explicit staging choice, to commit them (possibly in a separate docs commit) or to leave the tree dirty — but the release commit (code + generated) must not silently depend on that choice.

## 6. Initial snapshot and final integrity gate

At audit start, SHA-256 hashes were recorded for every one of the 409 paths in `git status --porcelain=v1 -uall` (28 modified + 381 untracked), plus the combined tracked-diff hash. Interim re-verification during the audit: **0 mismatches / 409**. The final re-verification (after writing this folder) is reported in the closing chat summary and §7 below via the same method.

Ignored artifacts present (not part of status, listed for release awareness): `Site/dist/` (3,149 files, 64.6 MB — a stale-but-current build from I110, regenerable), `Site/node_modules/` (178.7 MB), `Site/.astro/`, `.playwright-mcp/` (self-ignored scratch, hundreds of prior snapshot/console files), Python `__pycache__/`. None of these is committed; CI recreates dist/node_modules.

One disclosure: Playwright MCP browser snapshots taken during this audit were written by the tool into the pre-existing ignored `.playwright-mcp/` directory; the 11 files created by this audit session were removed again, restoring that directory to its initial contents. No tracked or untracked (non-ignored) file was affected.

## 7. Unexpected changes

**None.** Every tracked modification and every non-report untracked file is explained by Iterations 99–110 or by the pre-I99 historical items inventoried at I103/I104. `Data/Releases/**`, canonical `Data/**` registers, taxonomy/faculty/trends sources: zero diff vs HEAD (verified; detail in `03_…md`).
