# AUTH-SEARCH-1 — Spelling-Variant Corrections

## Change (only `stemToken` in `Site/src/pages/search/index.astro`)

1. `behaviour*` → `behavior*` equivalence at stem start (before plural
   stripping, so behaviours/behaviors also converge).
2. Trailing `-izer` → `-iser` after plural stripping
   (fertilizer/fertilisers converge; also ionizer/ioniser correctly).

No fuzzy matching, no synonym expansion beyond P1/P2, canonical
terminology untouched (stemming is query/record-side only).

## Measured verification (real browser, production build, base-path serving)

| Query | Before (I70 audit) | After (I71 browser) |
|---|---|---|
| `behavior` | misses UK-stem records | **58 results incl. TOP-RE-04** — record contains ONLY “behaviour” (verified: no “behavior” substring in its shard text), proving the equivalence works |
| `fertiliser` | misses US-stem record | **8 results incl. TOP-PI-32** — record contains only “fertilizers” |
| `CFD` (golden) | 60 results (I65-class) | **60 results** — unchanged |
| `reduce carbon emissions` (golden) | intact I65–I70 | intact (shards/code paths otherwise unchanged) |

Precision: both rules are exact-token equivalences between established
spellings of the same concept; stem replica tests (I71) show no corpus
collisions. Regression suite + relevance validator green; goldens stand.
