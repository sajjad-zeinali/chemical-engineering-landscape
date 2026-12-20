# 02 — Required Untracked Dependencies and CI Closure

Method: AST import trace of every script CI executes, subprocess-callee trace of the validators, Astro import trace (config → plugins, pages → scripts/lib), plus `git check-ignore` and `git ls-files --others --exclude-standard` verification for every required untracked path. "Required" below means: a clean clone of the proposed commit, running the workflow as written, fails without it.

## 1. CI step-by-step dependency closure

| CI step | Executes | Untracked files it needs (proposed #) | Already-committed dependencies (no staging) |
|---|---|---|---|
| Generate website data | `Scripts/build_website_data.py` | `release_counts.py` (#30, fail-closed release resolution), `_hashing.py` (#29, via `builder_io`/`release_counts`) | `builder_io.py`* , `builder_text.py`*, `builder_compare.py`, `builder_derived.py`, `builder_tier3.py` (all tracked); `Data/Releases/CONTENT-RELEASE-1.12/**`, `Site/src/data/meta.json` (committed) |
| Install + Build static site | `npm ci`, `npm run build` | `Site/src/scripts/search.ts` (#33), `Site/src/scripts/compare.ts` (#34) — imported by the two page templates | `Site/package.json` + `package-lock.json`, `Site/astro.config.mjs` + 8 `src/plugins/*.mjs`, `src/lib/publicLabels.ts`, `src/layouts/**`, `src/components/**`, `src/scripts/{filter-ui,shortlist,term-gloss}.ts`, all tracked `src/data/**` + `src/public/**` inputs (builder also regenerates them in-step 1) |
| Validate built site | `Scripts/validate_website.py` | `_hashing.py` (#29), `release_counts.py` (#30) | Subprocess callees (all tracked): `verify_freeze_checksums.py`*, `validate_term_glosses.py`, `validate_tier3_glosses.py`*; governance data `Data/PHASE3_DATA_FREEZE_MANIFEST.json`, `Scripts/freeze_amendments.json` |
| Validate discovery relationships | `Scripts/validate_discovery_relationships.py`* | none directly — but it reads the 13 shards (#35–47) under `Site/public/` | Tracked `Site/src/data/{claims,sources,links,publinks}.json`, release `registry/claims.jsonl` + `taxonomy/fields.json`; dist from build step |
| Regressions current / I15 / I96 | `Scripts/regression_*.py` | none | `regression_current.py`*, `regression_iteration_96.py`* (tracked, in manifest); `regression_iteration_15.py` (tracked, unmodified) |
| Regression I99 | `Scripts/regression_iteration_99.py` (#31) itself | #31 + its import `builder_text`* | stdlib otherwise |
| Regression I101 | `Scripts/regression_iteration_101.py` (#32) itself | #32 + `_hashing.py` (#29), `release_counts.py` (#30) | stdlib + fixture copies of the above |
| Upload/deploy | artifacts | — | `needs: build` unchanged |

\* = tracked-modified and therefore in the staging manifest (§1 there); unstarred = already committed, no staging action.

## 2. The 20 required untracked files — verification

All 20 were verified programmatically: (a) present in `git ls-files --others --exclude-standard` output (i.e., visible to Git, not ignored); (b) `git check-ignore` returns no matches for any of them (exit 1, empty output). By file:

| Path | Needed by (failure if omitted) |
|---|---|
| `Scripts/_hashing.py` | Builder step dies (`builder_io`/`release_counts` import); validators and I101 die likewise |
| `Scripts/release_counts.py` | Builder dies at import (fail-closed resolution); validate_website §2b/§3 die |
| `Scripts/regression_iteration_99.py` | CI regression step: file-not-found (python exit 2) |
| `Scripts/regression_iteration_101.py` | CI regression step: file-not-found |
| `Site/src/scripts/search.ts` | Astro build fails: `pages/search/index.astro` imports `../../scripts/search` |
| `Site/src/scripts/compare.ts` | Astro build fails: `pages/compare/index.astro` imports `../../scripts/compare` |
| `Site/public/discovery-edges/*.json` ×13 | Runtime: Explore shard fetch 404 → "Relationship index unavailable". CI nuance: the builder step regenerates them before the build, so a *hosted* run would self-heal — but the committed tree would then disagree with `website-data-manifest.json` (which lists all 13 with hashes) and with the tracked-generated convention; a local `npm run build` without the Python builder step would ship a broken Explore. Stage them. |
| `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md` | No CI/runtime need; governance documentation for I101 (staged as docs, §2 #48) |

## 3. Already-committed closure (present in HEAD, nothing to stage)

Builder modules `builder_compare.py`, `builder_derived.py`, `builder_tier3.py`; validator `validate_term_glosses.py`; regression `regression_iteration_15.py`; Astro config/plugins/layouts/components/lib and the three tracked client scripts (`filter-ui.ts`, `shortlist.ts`, `term-gloss.ts`); `Site/package.json`/`package-lock.json`; freeze governance (`PHASE3_DATA_FREEZE_MANIFEST.json`, `freeze_amendments.json`); the full committed `Data/Releases/**` (1.12 = 125 files) and Phase-3 canonical data. Each was confirmed tracked (`git ls-files --error-unmatch` succeeds) and unmodified unless starred in §1.

Offline (non-CI) transfer tooling in the manifest — `transfer_release_1_11.py`, `transfer_release_1_12.py`, `transfer_educational_layer_1_2.py` (all tracked-modified, staged for provenance so the recorded transfer mechanisms match the shared-hash refactor) — imports `_hashing.py` (#29) as well; omitting #29 would break them too.

## 4. Conclusion

Dependency closure is complete: **every untracked file that CI or runtime requires is in the proposed manifest (20 files), none is git-ignored, and all remaining closure files are already committed.** The single untracked script *not* required — `transfer_educational_layer_1_1.py` — is analysed in `03_…md` §3.
