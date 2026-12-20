# 01 — Proposed Staging Manifest (131 files)

Git status legend: `M` = tracked modified (unstaged), `??` = untracked. "CI dep." = required by the CI workflow steps (builder, npm build, validators, regressions) as committed; "Runtime" = fetched/imported by the built site in a visitor's browser.

## §1 Tracked modifications (28) — stage all

| # | Path | Status | Reason / iteration | CI / Runtime |
|---:|---|---|---|---|
| 1 | `.github/workflows/pages.yml` | M | CI gate: regressions (I104) + discovery validator + enforced exit semantics (I112) | CI: workflow itself |
| 2 | `README.md` | M | Release-availability correction 1.1–1.7/1.11/1.12 (I101) | docs |
| 3 | `Reports/WEBSITE_VALIDATION_REPORT.md` | M | Validator output regenerated against current tree (I101/I110 lineage; content PASS, 155 files) | docs (not served) |
| 4 | `Scripts/build_website_data.py` | M | PUB-0166 exclusion, FLD symmetrisation, `sub_full` (I99); release-ID derivation (I107); shard emission (I110) | CI: builder |
| 5 | `Scripts/builder_io.py` | M | Shared `_hashing` delegation (I101) | CI: builder |
| 6 | `Scripts/builder_text.py` | M | `short()` word-boundary truncation (I99) | CI: builder (runtime via output) |
| 7 | `Scripts/regression_current.py` | M | R11c retargeted to `src/scripts/*.ts` (I109) | CI: regression step |
| 8 | `Scripts/regression_iteration_96.py` | M | Shard-merge adaptation (I110) | CI: regression step |
| 9 | `Scripts/transfer_educational_layer_1_2.py` | M | Shared-hash migration (I106) | offline tooling (provenance) |
| 10 | `Scripts/transfer_release_1_11.py` | M | Shared-hash migration (I101); now reports documented divergence | offline tooling |
| 11 | `Scripts/transfer_release_1_12.py` | M | Shared-hash migration (I101) | offline tooling |
| 12 | `Scripts/validate_discovery_relationships.py` | M | Shard merge + completeness asserts (I110); now CI-run (I112) | CI: validator step |
| 13 | `Scripts/validate_tier3_glosses.py` | M | `--skip-term-gloss` single-run wiring (I101) | CI: via validate_website |
| 14 | `Scripts/validate_website.py` | M | Freeze delegation, §2b, release-derived counts (I101); **non-zero exit on failure (I112)** | CI: validator step |
| 15 | `Scripts/verify_freeze_checksums.py` | M | Shared-hash migration (I101); sole freeze authority | CI: via validate_website §1 |
| 16 | `Site/public/discovery-index.json` | M | Sharded main index: nodes+counts+`edge_shards` (I99/I110) | Runtime: Explore fetch; CI: builder regenerates |
| 17 | `Site/public/search-index/claim.json` | M | I99 truncation propagation (708 rows) | Runtime: Search shard fetch |
| 18 | `Site/public/search-index/faculty.json` | M | AUT-009 PUB-0166 removal (I99) | Runtime: Search shard fetch |
| 19 | `Site/public/search-index/field.json` | M | I99 truncation propagation (13 rows) | Runtime: Search shard fetch |
| 20 | `Site/public/search-index/question.json` | M | I99 truncation propagation (74 rows) | Runtime: Search shard fetch |
| 21 | `Site/public/search-index/topic.json` | M | I99 truncation propagation (111 rows) | Runtime: Search shard fetch |
| 22 | `Site/src/data/field_guides.json` | M | I99 truncation + 7 traced `publication_count` decrements | Build input (Astro) |
| 23 | `Site/src/data/website-data-manifest.json` | M | 142→155 entries (+13 shards), 7 rehashed (I99/I110) | CI: validate_website §2 checks it |
| 24 | `Site/src/pages/compare/index.astro` | M | Script extracted to `compare.ts` (I109) | Build: imports untracked #34 |
| 25 | `Site/src/pages/explore/index.astro` | M | I99 focus/scroll/`sub_full`; I110 lazy shard loader | Runtime: inline page script |
| 26 | `Site/src/pages/institutions/index.astro` | M | Unmapped-ID join rendering (I99) | Build/runtime page |
| 27 | `Site/src/pages/search/index.astro` | M | Script extracted to `search.ts` (I109) | Build: imports untracked #33 |
| 28 | `Site/src/styles/global.css` | M | 7 dead CSS groups removed (I105) | Build/runtime stylesheet |

## §2 Required untracked files (20) — stage all

| # | Path | Status | Reason / iteration | CI / Runtime |
|---:|---|---|---|---|
| 29 | `Scripts/_hashing.py` | ?? | Single SHA-256 helper (I101) | CI: imported by builder_io, validators, release_counts, regression_101 |
| 30 | `Scripts/release_counts.py` | ?? | Release-derived counts + §2b + fail-closed `resolve_active_release` (I101/I107) | CI: builder + validate_website |
| 31 | `Scripts/regression_iteration_99.py` | ?? | I95B regression suite (I99, I110 merge hunk) | CI: regression step |
| 32 | `Scripts/regression_iteration_101.py` | ?? | I100 regression suite incl. I112 exit-semantics fixtures (I101/I112) | CI: regression step |
| 33 | `Site/src/scripts/search.ts` | ?? | Search client logic extracted verbatim (I109) | Build: imported by #27; Runtime: chunk |
| 34 | `Site/src/scripts/compare.ts` | ?? | Compare client logic extracted verbatim (I109) | Build: imported by #24; Runtime: chunk |
| 35–47 | `Site/public/discovery-edges/{claim,domain,faculty,field,method,process,publication,question,source,subfield,technology,topic,trend}.json` (13 files, listed individually in §5 commands) | ?? | Per-type edge shards partitioning the 15,127-edge graph (I110) | Runtime: Explore lazy fetch; CI: builder regenerates, manifest §2 expects them |
| 48 | `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md` | ?? | Documented 1.11 post-transfer divergence, 29 files (I101) | docs/governance |

(The shard rows are numbered 35–47 as a block; with the template row above the block spans manifest positions 35–47, and the addendum is position 48 — see the exact command list in §5 for the 13 explicit shard paths.)

## §3 Reports accompanying the release (83 files, all `??`)

Reason for every file below: iteration evidence for the change set being published (I99–I112) plus this preparation (I113). CI/runtime dependence: none (documentation). One shared rationale per folder; every file path is listed exactly.

**I99 — `Reports/ITERATION_99_TARGETED_RESIDUAL_REMEDIATION/` (7):** `00_README.md`, `01_IMPLEMENTATION_REPORT.md`, `02_VALIDATION_REPORT.md`, `03_FINDING_DISPOSITION.csv`, `screenshots/01-explore-PS03-related-desktop.png`, `screenshots/02-institutions-joined-desktop.png`, `screenshots/03-explore-PS05-mobile390.png`.

**I100 (5):** `Reports/ITERATION_100_VALIDATOR_MANIFEST_AUDIT/00_README.md`, `01_REPOSITORY_AUTHORITY_AND_BASELINE.md`, `02_VALIDATION_PIPELINE_MAP.md`, `03_FINDINGS_AND_EVIDENCE.md`, `04_REMEDIATION_PLAN.md`.

**I101 (5):** `Reports/ITERATION_101_VALIDATOR_MANIFEST_RECONCILIATION/00_README.md`, `01_IMPLEMENTATION_REPORT.md`, `02_VALIDATION_AND_NEGATIVE_TESTS.md`, `03_FINDING_DISPOSITION.csv`, `04_REPOSITORY_INTEGRITY.md`.

**I102 (6):** `Reports/ITERATION_102_INDEPENDENT_INTEGRITY_VERIFICATION/00_README.md`, `01_REPOSITORY_AND_DIFF_INTEGRITY.md`, `02_ITERATION_99_RECOVERY_VERIFICATION.md`, `03_ITERATION_101_INDEPENDENT_VERIFICATION.md`, `04_RELEASE_AND_SCIENTIFIC_INTEGRITY.md`, `05_FINDINGS_AND_NEXT_STEPS.md`.

**I103 (9):** `Reports/ITERATION_103_CODEBASE_OPTIMIZATION_AUDIT/00_README.md`, `01_ARCHITECTURE_AND_INVENTORY.md`, `02_DEAD_CODE_AND_ASSET_FINDINGS.md`, `03_DUPLICATION_AND_MAINTAINABILITY.md`, `04_BUILD_PIPELINE_AND_DEPENDENCIES.md`, `05_PAGE_AND_USER_EXPERIENCE_REVIEW.md`, `06_TEST_COVERAGE_AND_RISK_MAP.md`, `07_PRIORITIZED_CLEANUP_ROADMAP.md`, `08_EVIDENCE_AND_MEASUREMENTS.csv`.

**I104 (5):** `Reports/ITERATION_104_FIRST_CONTROLLED_CLEANUP/00_README.md`, `01_BASELINE_SNAPSHOT.md`, `02_IMPLEMENTATION_REPORT.md`, `03_VALIDATION_RESULTS.md`, `04_DIFF_AND_INTEGRITY.md`.

**I105 (5):** `Reports/ITERATION_105_DEAD_CSS_CLEANUP/00_README.md`, `01_CANDIDATE_EVIDENCE.csv`, `02_IMPLEMENTATION_REPORT.md`, `03_VALIDATION_RESULTS.md`, `04_DIFF_AND_INTEGRITY.md`.

**I106 (5):** `Reports/ITERATION_106_EDUCATIONAL_TRANSFER_HASH_MIGRATION/00_README.md`, `01_IMPLEMENTATION_REPORT.md`, `02_HASH_EQUIVALENCE_AND_VALIDATION.md`, `03_HISTORICAL_INTEGRITY.md`, `04_DIFF_AND_INTEGRITY.md`.

**I107 (5):** `Reports/ITERATION_107_BUILDER_RELEASE_ID_DERIVATION/00_README.md`, `01_AUTHORITY_AND_IMPLEMENTATION.md`, `02_FIXTURE_AND_NEGATIVE_TESTS.md`, `03_VALIDATION_RESULTS.md`, `04_DIFF_AND_INTEGRITY.md`.

**I108 (5):** `Reports/ITERATION_108_OPTIONAL_TEST_PLUMBING_CONSOLIDATION/00_README.md`, `01_OVERLAP_AND_DEPENDENCY_ANALYSIS.md`, `02_IMPLEMENTATION_OR_NO_CHANGE_DECISION.md`, `03_VALIDATION_RESULTS.md`, `04_DIFF_AND_INTEGRITY.md`.

**I109 (5):** `Reports/ITERATION_109_INLINE_SCRIPT_EXTRACTION/00_README.md`, `01_SCRIPT_DEPENDENCY_AND_BEHAVIOUR_BASELINE.md`, `02_IMPLEMENTATION_REPORT.md`, `03_BUILD_AND_BROWSER_VALIDATION.md`, `04_DIFF_AND_INTEGRITY.md`.

**I110 (5):** `Reports/ITERATION_110_PAYLOAD_SHARDING/00_EXECUTIVE_REPORT.md`, `01_IMPLEMENTATION_AND_DESIGN.md`, `02_BEHAVIOUR_AND_PERFORMANCE_VERIFICATION.md`, `03_INTEGRITY_AND_REGRESSION_RESULTS.md`, `04_DIFF_AND_SCOPE_AUDIT.md`.

**I111 (7):** `Reports/ITERATION_111_FINAL_AUDIT/00_EXECUTIVE_REPORT.md`, `01_GIT_STATE_AND_CHANGE_INVENTORY.md`, `02_IMPLEMENTATION_AND_ARCHITECTURE_AUDIT.md`, `03_SCIENTIFIC_AND_RELEASE_INTEGRITY.md`, `04_VALIDATION_AND_CI_AUDIT.md`, `05_PERFORMANCE_AND_OPTIMIZATION_ASSESSMENT.md`, `06_RELEASE_READINESS_AND_RECOMMENDATIONS.md`.

**I112 (5):** `Reports/ITERATION_112_RELEASE_READINESS_FIXES/00_EXECUTIVE_REPORT.md`, `01_VALIDATOR_EXIT_SEMANTICS.md`, `02_DISCOVERY_CI_INTEGRATION.md`, `03_REGRESSION_AND_INTEGRITY.md`, `04_DIFF_AND_SCOPE_AUDIT.md`.

**I113 (4, this folder):** `Reports/ITERATION_113_STAGING_PREPARATION/00_STAGING_READINESS.md`, `01_PROPOSED_STAGING_MANIFEST.md`, `02_REQUIRED_UNTRACKED_DEPENDENCIES.md`, `03_EXCLUSIONS_AND_RISKS.md`.

Report subtotal: 79 (I99–I112) + 4 (I113) = **83**.

## §4 Grand total

28 (§1) + 20 (§2: 4 scripts incl. 2 tests counted in group table as Tests, 2 client scripts, 13 shards, 1 addendum) + 83 (§3) = **131 files**. Grouping (each file counted once): Source 19 · Tests 4 · Configuration 1 · Generated runtime assets 21 · Reports/documentation 86.

## §5 Exact proposed staging commands (NOT executed by this iteration)

Run from the repository root. Explicit paths only — do not substitute `git add -A`/`git add .`/`git add Reports/` (see risks in `03_…md`).

```powershell
# 1) Tracked modifications (28)
git add -- .github/workflows/pages.yml README.md Reports/WEBSITE_VALIDATION_REPORT.md Scripts/build_website_data.py Scripts/builder_io.py Scripts/builder_text.py Scripts/regression_current.py Scripts/regression_iteration_96.py Scripts/transfer_educational_layer_1_2.py Scripts/transfer_release_1_11.py Scripts/transfer_release_1_12.py Scripts/validate_discovery_relationships.py Scripts/validate_tier3_glosses.py Scripts/validate_website.py Scripts/verify_freeze_checksums.py Site/public/discovery-index.json Site/public/search-index/claim.json Site/public/search-index/faculty.json Site/public/search-index/field.json Site/public/search-index/question.json Site/public/search-index/topic.json Site/src/data/field_guides.json Site/src/data/website-data-manifest.json Site/src/pages/compare/index.astro Site/src/pages/explore/index.astro Site/src/pages/institutions/index.astro Site/src/pages/search/index.astro Site/src/styles/global.css

# 2) Required untracked code (6)
git add -- Scripts/_hashing.py Scripts/release_counts.py Scripts/regression_iteration_99.py Scripts/regression_iteration_101.py Site/src/scripts/search.ts Site/src/scripts/compare.ts

# 3) Discovery shards (13)
git add -- Site/public/discovery-edges/claim.json Site/public/discovery-edges/domain.json Site/public/discovery-edges/faculty.json Site/public/discovery-edges/field.json Site/public/discovery-edges/method.json Site/public/discovery-edges/process.json Site/public/discovery-edges/publication.json Site/public/discovery-edges/question.json Site/public/discovery-edges/source.json Site/public/discovery-edges/subfield.json Site/public/discovery-edges/technology.json Site/public/discovery-edges/topic.json Site/public/discovery-edges/trend.json

# 4) Documentation addendum (1)
git add -- Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md

# 5) Iteration reports I99-I113 (83 files in 15 folders; each folder's current contents are exactly the §3 lists)
git add -- Reports/ITERATION_99_TARGETED_RESIDUAL_REMEDIATION Reports/ITERATION_100_VALIDATOR_MANIFEST_AUDIT Reports/ITERATION_101_VALIDATOR_MANIFEST_RECONCILIATION Reports/ITERATION_102_INDEPENDENT_INTEGRITY_VERIFICATION Reports/ITERATION_103_CODEBASE_OPTIMIZATION_AUDIT Reports/ITERATION_104_FIRST_CONTROLLED_CLEANUP Reports/ITERATION_105_DEAD_CSS_CLEANUP Reports/ITERATION_106_EDUCATIONAL_TRANSFER_HASH_MIGRATION Reports/ITERATION_107_BUILDER_RELEASE_ID_DERIVATION Reports/ITERATION_108_OPTIONAL_TEST_PLUMBING_CONSOLIDATION Reports/ITERATION_109_INLINE_SCRIPT_EXTRACTION Reports/ITERATION_110_PAYLOAD_SHARDING Reports/ITERATION_111_FINAL_AUDIT Reports/ITERATION_112_RELEASE_READINESS_FIXES Reports/ITERATION_113_STAGING_PREPARATION

# 6) Verify staged set == this manifest (131 files) before committing
git diff --cached --name-only
git diff --cached --stat
git status --porcelain=v1 -uall
```

Expected verification outcome: `git diff --cached --name-only` lists exactly the 131 paths above; remaining untracked afterwards are only the excluded set in `03_…md` (293 backlog reports + `Scripts/transfer_educational_layer_1_1.py`).
