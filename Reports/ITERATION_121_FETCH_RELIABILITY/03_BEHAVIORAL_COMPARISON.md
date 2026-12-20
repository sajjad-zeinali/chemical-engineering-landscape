# 03 — Behavioral Comparison (before → after)

Only the intended reliability deltas appear; every other observed behavior is identical
(same UIs, same counts, same lazy triggers, same success-path request counts).

| Scenario | Before | After | Delta intended? |
|---|---|---|---|
| F-1: two overlapping ensures for same shard | 2 network requests | **1 network request** | ✅ the fix |
| F-1: field + method shards together | each fetched per call | each fetched **once**, independently | ✅ (counts same on success path) |
| F-1: shard fetch fails, then Retry clicked | re-fetch, renders | re-fetch, renders (2 attempts) | unchanged path, verified |
| F-1: failed batch merging | all-or-nothing (Promise.all) | unchanged | — |
| F-1: manifest Retry resets state | `loadIndex` clears `loadedTypes` | unchanged (in-flight map self-evicts) | — |
| F-2: index fetch aborts → Start again | 1 attempt, stuck unavailable | **2nd Start re-fetches; succeeds if server recovers** | ✅ the fix |
| F-2: index loaded → Start another trail | cached, no re-fetch | cached, no re-fetch (attempts stay 2 in abort-once test: 1 fail + 1 success, then cached) | unchanged |
| F-2: edge shard abort → retry | evict + retry works | unchanged (re-verified) | — |
| F-2: initial page load | zero discovery fetches | zero (desktop + mobile) | unchanged |
| F-3: shard aborts → next deliberate query | 1 attempt ever; stuck unavailable | **next query retries once; succeeds on recovery** | ✅ the fix |
| F-3: shard loaded → more queries | cached, no re-fetch | cached (attempts stay 2 after recovery in abort-once test) | unchanged |
| F-3: landing / too-short query | zero shard fetches | zero | unchanged |
| F-3: result counts (`electrolyser`) | 13 unfiltered / 1 field-filtered | **13 / 1 — identical** | unchanged |
| F-3: automatic retries | none | none (retry only on user-triggered `run()`) | unchanged |
| Evidence page | — | untouched by I121 | — |

One pre-existing behavior explicitly **not** changed (out of scope, noted for honesty): in
Compare, if the *initial* deep-link load fails inside `loadIndex`, `records` is null and the
`popstate` handler early-returns — recovery there is via the existing Retry button (verified
working above), exactly as before F-1.
