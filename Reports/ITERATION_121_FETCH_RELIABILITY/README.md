# Iteration 121 — Targeted Fetch Reliability Improvements (F-1, F-2, F-3)

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118/I119 (preserved); I120 was analysis-only.
**Outcome: all three findings fixed with independent, minimal changes. No shared fetch framework introduced.**
No staging/commit/push/deploy.

| Finding | Fix (one mechanism each) | File |
|---|---|---|
| F-1 Compare concurrent dedup | In-flight promise map, evicted on settle (`finally`) — success/retry semantics unchanged | `Site/src/scripts/compare.ts` |
| F-2 Explore index retry | Evict `discoveryPromise` on failure (`= null` in catch), mirroring edge shards; comment corrected | `Site/src/pages/explore/index.astro` |
| F-3 Search shard retry | Evict failed shard promise (catch-delete-rethrow); next deliberate search retries once; successes unchanged | `Site/src/scripts/search.ts` |

| File | Purpose |
|---|---|
| `01_FINDING_REPRODUCTIONS.md` | Pre-fix reproductions with measured request counts |
| `02_IMPLEMENTATION_DETAILS.md` | Exact diffs and per-finding semantics preserved/changed |
| `03_BEHAVIORAL_COMPARISON.md` | Before/after behavior table per finding (only intended deltas) |
| `04_VALIDATION_RESULTS.md` | Build, tsc, battery, and the full browser matrix |
| `05_PRESERVATION_CHECK.md` | Final Git verification and counts |

Headline browser evidence: F-1 concurrent field requests **2 → 1**; F-2 index attempts across two
Starts **1 → 2** (retry succeeds, success still cached); F-3 claim attempts across two queries
**1 → 2** (retry succeeds, then cached; result counts identical: 13 unfiltered / 1 field-filtered).
