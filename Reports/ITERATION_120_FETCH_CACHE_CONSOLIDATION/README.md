# Iteration 120 — B-02: Fetch and Cache Pattern Consolidation

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118/I119 changes (preserved) ·
**Outcome: NO code consolidation implemented — deliberately, with evidence.** No staging/commit/push/deploy.

## Verdict

The four implementations (Search, Compare, Explore, Evidence) share a superficial
`fetch → ok-check → json` idiom but implement **different, user-visible failure and caching
policies**. This was proven both by code reading and by induced-failure browser tests:

- **Search / Evidence:** a failed shard's rejected promise stays cached — the page never re-fetches
  it that session (empirically: 1 attempt across two queries, UI stuck on "Index unavailable").
- **Explore edge shards:** failure evicts the cache entry — retry succeeds (empirically: attempt 2
  renders the trail). **Explore discovery-index:** failure *is* cached (1 attempt across two Starts).
- **Compare:** no promise cache at all — failures are simply not recorded, so the next attempt
  re-fetches; batches are all-or-nothing.

Any shared helper that unifies these policies changes behavior on at least one page (a brief stop
condition); any helper that parameterizes them saves fewer lines than it adds (also a brief
criterion). Per the brief's core principle, the implementations are retained and the differences
documented as intentional/recorded behavior.

| File | Purpose |
|---|---|
| `01_FETCH_CACHE_INVENTORY.md` | All 8 fetch sites: triggers, caches, retry, races, UI states, runtime traces |
| `02_BEHAVIORAL_EQUIVALENCE.md` | Pairwise classification + the 6 mandated scenario assessments |
| `03_IMPLEMENTATION_DETAILS.md` | Candidate helpers evaluated (LOC math); future candidates explicitly not implemented |
| `04_PERFORMANCE_AND_NETWORK_COMPARISON.md` | Baseline network behavior per page (pre = post, unchanged code) |
| `05_VALIDATION_RESULTS.md` | Build, tsc, full battery, browser checks incl. induced-failure tests |
| `06_PRESERVATION_CHECK.md` | Final Git verification and counts |

**Created by I120: 7 reports, 0 code changes.** Two future candidates recorded for separate
authorization: Compare concurrent double-fetch dedup, and the Explore inline comment that
overstates its index-retry semantics (see `03_…md`).
