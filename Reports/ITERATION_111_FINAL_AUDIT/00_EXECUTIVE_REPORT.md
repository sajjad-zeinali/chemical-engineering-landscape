# Iteration 111 — Final Read-Only Codebase and Release Readiness Audit

**Type:** strictly read-only audit of the public repository after Iterations 99–110. No application code, tests, configuration, scientific data, generated source data, manifests, or historical files were modified. The only files created are the seven reports in this folder.
**Date:** 2026-12-20
**Repository:** `D:\ChE_MSc_Selection\chemical-engineering-landscape`, branch `main`
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` ("feat: publish scientifically verified content release 1.12") — **matches the expected commit exactly.**
**Method note:** all mutating-by-design verification (builder regeneration, Astro build, `validate_website.py`, browser tests, shard-404 test) was executed in an isolated replica under the system temp directory, never in the working tree. Per-file SHA-256 hashes of all 409 pre-existing status paths were taken before any check and re-verified at the end (see `01_GIT_STATE_AND_CHANGE_INVENTORY.md` §6).

## Overall verdict

# RELEASE_READY_WITH_QUALIFICATIONS

Confidence: **High** that the current local tree is internally consistent, scientifically intact (Release 1.12), and functionally correct; **Medium** that the first live GitHub Actions run will be green (the workflow has never executed on this tree — every CI command was replicated locally and passed, but the ubuntu-latest run itself is still pending the owner's push).

## Why this verdict

The accumulated Iterations 99–110 change set (28 tracked modifications + critical untracked sources) is coherent: every file is explained by a prior iteration, no unexpected change was found, the replica battery is fully green, the builder regenerates byte-identical output (155/155 manifest files), discovery shards merge to exactly the pre-sharding graph plus the 175 intended I99 edges, and browser behaviour for Explore/Search/Compare was independently re-verified including a shard-404 failure path.

Three qualifications prevent an unqualified verdict:

1. **P1 — `Scripts/validate_website.py` exits 0 even when it reports FAIL** (it contains no `sys.exit`/`SystemExit` at all; flagged at I108, still unfixed). In CI this means website-validation failures — including freeze-governance, derived-data, and release-manifest §2b failures that no regression suite re-checks against the real tree — would **not stop the Pages deployment**. The current tree validates clean (0 errors), so this is a gate-effectiveness defect, not a current-output defect. It is a one-line fix in a separate small iteration.
2. **Critical sources are still untracked.** `Scripts/_hashing.py`, `Scripts/release_counts.py`, `Scripts/regression_iteration_99.py`, `Scripts/regression_iteration_101.py`, `Site/src/scripts/search.ts`, `Site/src/scripts/compare.ts`, and the 13 generated `Site/public/discovery-edges/*.json` shards must be staged/committed for the release; CI imports or executes every one of them. Committing only the 28 tracked modifications would break the CI build.
3. **CI has never run on this tree** (I104 qualification, carried forward). The owner must observe the first green run after pushing.

## Headline findings

| # | Severity | Finding |
|---|---|---|
| F-111-01 | P1 | `validate_website.py` never exits non-zero; CI's website-validation step cannot fail the build/deploy (see `04_VALIDATION_AND_CI_AUDIT.md` §4). |
| F-111-02 | P1 (process) | 7 critical untracked source files + 13 generated shards are required by CI; release staging must include them (see `01_…md` §3). |
| F-111-03 | P2 | `validate_discovery_relationships.py` (the only shard-completeness assert: duplicate-source/type/total checks) is **not** run in CI and not called by `validate_website`; regression shard-merges silently overwrite duplicates via `dict.update`. |
| F-111-04 | P3 | Client failure-caching inconsistencies: Explore main-index failure and Search shard/manifest failures are cached for the session (no retry without reload), while Explore shard failures and Compare failures retry correctly. |
| F-111-05 | P3 | Explore step-click double-click race widened by I110's `await` before `path.push` (pre-existing synchronous handler had no window). |
| F-111-06 | P3 | Search filtered-mode degradations (pre-existing since I14): domain-prefix boost and cross-type `byId` title resolution silently absent when the relevant shard is not loaded. |
| F-111-07 | P3 | `release_counts.verify_release_manifest` (and builder gate) treat `MANIFEST_SELF_SHA256.txt` as optional-if-present; deleting it alone passes §2b (I102-Q3, still open; mitigated by the recorded manifest SHA checks). |
| F-111-08 | P3 | Pre-existing doc drift: `DATA_AND_WEBSITE_ARCHITECTURE.md` still describes a non-existent `Scripts/build_search_index.py`; `astro check` crashes in the bundled language server (`Badge.astro`, `convertToTsx is not a function`, exit 1) — pre-existing, unrelated to I109, not in CI. |
| — | — | **No P0 found. No scientific-integrity regression. No unexplained change.** |

## Search optimization — special conclusion

**Do not implement further Search optimization, and do not commission a dedicated feasibility/design study at this time.** Search is already lazy per type (I14): landing loads only the 2,666 B manifest; a type-filtered search loads one shard (field = 113,452 B raw / 24,252 B gzip); only an *unfiltered-type* search loads all 15 shards (2,175,604 B raw / **376,095 B gzip**, one-time per session, triggered by user intent, with an explicit "Loading search records…" state). Any scheme that avoids that load must sacrifice at least one of: exact all-type counts, global relevance ranking over full text, or stable intermediate results — each is user-visible behaviour, not an internal detail. With no usage telemetry or complaint evidence in the repository, the expected saving (≈0.38 MB gzipped, once per session) does not justify the regression risk. Revisit triggers are listed in `05_PERFORMANCE_AND_OPTIMIZATION_ASSESSMENT.md` §4. Classification: **potentially useful but not yet justified**; progressive-partial-result variants: **unsafe/not recommended**.

## Recommended next action

One small, separately scoped **release-fix iteration**: (1) make `validate_website.py` exit 1 when errors exist (+ negative test in a temp copy); (2) add `validate_discovery_relationships.py` as a CI step after website validation. Then the owner stages the full change set (including untracked critical sources), commits, pushes `main`, and observes the first CI run. **No new optimization roadmap is justified** — the I103 roadmap (Steps 0–7) is fully executed; what remains is the two-item gate fix above plus optional P3 client hardening that can ride along or defer.

## Deliverable map

| File | Content |
|---|---|
| `01_GIT_STATE_AND_CHANGE_INVENTORY.md` | Baseline verification, 28 tracked + 381 untracked inventory, I104 snapshot reconciliation, ignored artifacts |
| `02_IMPLEMENTATION_AND_ARCHITECTURE_AUDIT.md` | Iterations 99–110 review, extraction/sharding proofs, coupling and latent issues |
| `03_SCIENTIFIC_AND_RELEASE_INTEGRITY.md` | Release 1.12, freeze, manifest, generated-data reconciliation |
| `04_VALIDATION_AND_CI_AUDIT.md` | Replica battery with exact exits, CI ordering/coverage, exit-code flaw |
| `05_PERFORMANCE_AND_OPTIMIZATION_ASSESSMENT.md` | Measured payloads (raw+gzip), workflow costs, opportunity classifications, Search feasibility |
| `06_RELEASE_READINESS_AND_RECOMMENDATIONS.md` | Prioritized decision list (must/should/defer/abandon/future), verdict restated |

**Scope boundary:** this audit assesses website implementation correctness and release integrity. It is not a re-validation of the scientific content of Release 1.12 (last scientifically audited at I92/I93; integrity mechanisms re-verified here, scientific claims not re-adjudicated).
