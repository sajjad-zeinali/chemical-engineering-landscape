# 02 — Behaviour and performance verification

Measured in headless Chromium (Playwright, existing tooling) against
the locally served production build, identical scenarios before and
after. Byte counts are `performance` resource transfer sizes
(localhost, uncompressed — same method both sides).

## Payload and request counts (real browser numbers)

| Workflow | Before: requests · bytes | After: requests · bytes | Saving |
|---|---|---|---|
| Explore picker, before Start | 0 · 0 B | 0 · 0 B | — (already lazy) |
| Start `FLD-EN-01` from picker | 1 · 2,472,613 B | 2 · 1,456,648 B (main 980,586 + `field.json` 476,062) | **−1,015,965 B (−41%)** |
| …then step to faculty `AUT-003` | 1 · 2,472,613 B (already local) | 3 · 1,533,948 B cumulative (+`faculty.json` 77,300) | **−938,665 B (−38%)** |
| Deep link `?path=FLD-PS-03` | 1 · 2,472,313 B | 2 · 1,456,048 B | **−41%** |
| Compare `?ids=FLD-EN-01,FLD-PI-01` (I109 baseline, unchanged code) | manifest + `field.json` only | unchanged (no Compare code touched) | already sharded |

Total shipped bytes are unchanged in aggregate (main + all 13 shards
≈ the former monolith + wrapper keys); the saving is per-user-per-
workflow: an Explore session that stays within fields/faculty — the
common trails — never downloads claim/source/subfield/topic/question/
publication/method shards (≈1.0 MB avoided). Traversing *every* type
eventually downloads all shards plus per-request overhead — the
trade-off recorded in `04_…md`.

## Behaviour parity (identical scenarios)

| Check | Before | After |
|---|---|---|
| Start `FLD-EN-01` card + groups | “Electrochemical Energy Conversion and Storage”; Subfields 5, Topics 2, Methods 11, Technologies 4, **Related fields 9**, Trend 1 | **identical** |
| Step to first faculty option | `AUT-003` → “Bahram Nasernejad”, his field/publication groups render | **identical** (screenshot inspected) |
| Deep link `FLD-PS-03` | “Process Control and Dynamics”, Related fields present | **identical** |
| Back-step from single-node trail | empty state, URL cleared | **identical** |
| Mobile deep link `FLD-EN-05` (390 px) | renders, no overflow | “Carbon Capture, Utilization and Storage”, no overflow (375=375) |
| Console errors (desktop + mobile) | 0 | **0** |

## Deterministic selection & graceful failure

- **Deterministic:** shard choice is a pure function of the visited
  node’s type (`edge_shards[nodes[id].type]`); builder emits types in
  sorted order with per-bucket edge order preserved from the monolith.
  Merged graph equivalence is machine-checked: 15,127 edges, 2,981
  unique sources, 0 duplicates across shards, 0 sources in a wrong-type
  shard (`03_…md`).
- **Failure scenario (deliberate):** with `field.json` removed from the
  built site only, deep link `?path=FLD-EN-01` shows “Relationship
  index unavailable — The local discovery index could not be loaded.
  Field browsing and Search remain available.”, current panel empty,
  no crash; the only console entry is the expected 404 for the removed
  shard. The shard was restored byte-identically (hash equals the
  `Site/public` source) and normal operation re-verified by the battery.
  Failures are not cached, so a transient miss retries on next navigation.
- **No unrelated requests:** picker-before-start remains 0 discovery
  requests; each type is fetched at most once per session (promise
  cache); Search/Compare request patterns unchanged from I109.

## Limitations / trade-offs (stated plainly)

- Deep trails crossing many types pay one extra request per new type
  (up to 13) and a sequential await per step; worst-case total bytes
  exceed the monolith by shard wrapper overhead (~hundreds of bytes).
  Typical short trails (the measured workflows) save ~1 MB.
- `nodes` (~0.98 MB) still downloads whole on first Start — further
  splitting nodes by type was rejected: step-option titles/badges for
  cross-type targets are rendered from `nodes`, and picker/deep-link
  validation needs the full node map; splitting it would add requests
  to every navigation for a smaller, riskier gain.
- Search’s eager all-shard load (~2.4 MB) is unchanged (out of Step-7
  scope; deferral would alter intermediate results). Recorded as the
  largest remaining payload opportunity for a future scoped decision.
