# 04 — Validation Results

## Build / types / battery

| Check | Result |
|---|---|
| `npm.cmd run build` | exit 0 — 3,022 pages in 36.1 s |
| `tsc --strict` (search.ts + compare.ts, astro/client types) | exit 0 |
| `validate_website.py` | exit 0 — errors 0 warnings 0 pages 3023 links 164981 |
| `validate_discovery_relationships.py` | exit 0 — nodes 2997 edges 15127 errors 0 warnings 0 |
| `regression_current.py` | exit 0 — 27/27 |
| `regression_iteration_15.py` | exit 0 — ALL PASSED |
| `regression_iteration_96.py` | exit 0 — ALL PASSED |
| `regression_iteration_99.py` | exit 0 — ALL PASSED |
| `regression_iteration_101.py` | exit 0 — ALL PASSED |

(`astro check` remains blocked by the pre-existing language-server crash documented in I118;
not caused by or relevant to these edits — strict `tsc` + full build cover both touched modules;
Explore is inline `.astro`, covered by the build.)

## Browser matrix (Playwright vs local preview of the rebuilt site)

| # | Test | Expected | Observed |
|---|---|---|---|
| F1-a | Concurrent same-shard (delayed `field.json`, popstate during flight) | 1 request | **1 request**, comparison renders ✅ |
| F1-b | Different shards (`?ids=FLD-EN-01,MTH-001`) | field + method, once each | `compare-index.json`, `field.json`, `method.json` — both rendered ✅ |
| F1-c | Shard abort-once → Retry button | error panel, then re-fetch succeeds | attempts=2, error shown after 1st, renders after Retry ✅ |
| F2-a | Index abort-once → Start, Start again | unavailable, then trail renders | ✅ (index attempts total stays 2 after a 3rd Start on another field — success cached) |
| F2-b | Edge shard abort-once → Start again | retry renders (unchanged) | attempts=2, renders ✅ |
| F2-c | Initial load (desktop + 390 px) | zero discovery fetches | 0 / 0 ✅ |
| F3-a | Claim shard abort-once → query, change query, query again | unavailable → retry renders → cached | attempts 1→2→2; counts 60-shown (catalysis) then **13 results** ✅ |
| F3-b | Landing load | manifest + tier3 only, zero shards | ✅ (desktop + 390 px mobile: manifest only) |
| F3-c | Counts vs pre-change baseline | 13 unfiltered / 1 field-filtered | **13 / 1 — identical** ✅ |

Console: 0 errors on all success paths (incl. mobile); the only console error entries occur in
the induced-abort runs and correspond to the deliberately aborted request itself.
No automatic retry loops observed anywhere (attempt counts stable after recovery).

`validate_website.py`'s incidental `WEBSITE_VALIDATION_REPORT.md` regeneration (known 155→152
line from I118) was restored specifically, as in prior iterations. Generated data outputs
(`src/data`, `public`) unchanged — builder not touched; only client JS for the three pages
changed, as intended.
