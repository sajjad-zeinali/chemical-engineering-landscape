# 05 — Validation Results

Method: production build re-run, targeted TypeScript strict check, full Python battery, and
Playwright browser checks against `astro preview` (127.0.0.1:8791) of the built site —
initial-load, interaction, induced-failure (route abort), desktop + 390 px mobile —
with resource-log and console capture. No code was changed, so browser results double as the
behavioral baseline for §01/§02/§04.

## Build and type checks

| Check | Result |
|---|---|
| `npm.cmd run build` (Site/) | exit 0 — **3,022 pages in 29.9 s** |
| `tsc --noEmit --strict --skipLibCheck --lib es2022,dom --types astro/client src/scripts/search.ts src/scripts/compare.ts` | exit 0 (the `astro/client` types are what the project tsconfig supplies; without them the only errors are `import.meta.env` — a flag artifact, not a code defect) |
| `npm run check` (`astro check`) | Not re-run: known pre-existing `@astrojs/language-server` crash (I118 §03), unrelated to any change (none made); production build + strict tsc cover the changed-module surface |

## Python battery (all CI suites, unmodified)

| Command | Exit | Result |
|---|---|---|
| `validate_website.py` | 0 | errors 0 warnings 0 pages 3023 links 164981 |
| `validate_discovery_relationships.py` | 0 | nodes 2997 edges 15127 errors 0 warnings 0 |
| `regression_current.py` | 0 | 27 checks, 27 passed, 0 failed |
| `regression_iteration_15.py` | 0 | ALL CURRENT-RELEASE REGRESSION CHECKS PASSED |
| `regression_iteration_96.py` | 0 | ALL ITERATION 96 CHECKS PASSED |
| `regression_iteration_99.py` | 0 | ALL ITERATION 99 CHECKS PASSED |
| `regression_iteration_101.py` | 0 | ALL ITERATION 101 CHECKS PASSED |

`validate_website.py` again regenerated `Reports/WEBSITE_VALIDATION_REPORT.md` (single-line
155→152 diff from I118, unrelated to I120); that one artifact was restored specifically.

## Browser checks (Playwright/Chromium vs local preview)

| # | Scenario | Result |
|---|---|---|
| B1 | Search initial load | manifest + tier3 only (6 resources); **0 console errors** |
| B2 | Search query `electrolyser` | all 15 type shards fetched once each; results render; 0 errors |
| B3 | Compare initial load | manifest only |
| B4 | Compare `?ids=FLD-EN-01,FLD-EN-02` | manifest + `field.json` only; 0 errors |
| B5 | Explore initial load (desktop + 390 px) | **zero** discovery fetches both viewports |
| B6 | Explore Start `FLD-EN-01` | `discovery-index.json` + `discovery-edges/field.json`; trail renders; 0 errors |
| B7 | Evidence initial load | **zero** `evidence-data/*` fetches |
| B8 | Evidence Show-more (claims) | `evidence-data/claims.json` only; 0 errors |
| B9 | Induced failure: Explore edge shard aborted once | 1st Start → unavailable message; 2nd Start → **re-fetch succeeds**, trail renders (eviction semantics proven) |
| B10 | Induced failure: Search `claim.json` aborted | 1 attempt across two queries; "Index unavailable" persists (retained-rejection semantics proven) |
| B11 | Induced failure: Explore `discovery-index.json` aborted | 1 attempt across two Starts; unavailable persists (index failure is cached — cf. F-2) |

The single console error in B9–B11 is the deliberately aborted request itself; no page errors
on any success path. Browser and preview server were closed/stopped after the checks.
