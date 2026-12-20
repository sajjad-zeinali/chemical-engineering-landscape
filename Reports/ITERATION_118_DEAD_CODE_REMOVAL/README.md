# Iteration 118 — Batch 1: Proven Dead Code Removal (A-01 + A-02)

**Date:** 2026-12-20 · **Baseline:** `main` @ `b644fbf` · **Scope executed:** Iteration 117 Batch 1 only.
**Not executed:** staging, commit, push, deploy, Batch 2+.

## Result

Both authorized removals implemented and fully validated. Generated-output diff is **exactly** as
predicted by Iteration 117: 3 files removed, 0 added, 1 changed (the manifest, losing precisely
its 3 corresponding entries), 175 generated files byte-identical.

| File | Purpose |
|---|---|
| `01_IMPLEMENTATION.md` | Exact edits (paths, symbols, line context) |
| `02_GENERATED_OUTPUT_DIFF.md` | Hash-level pre/post comparison of all 179 generated files |
| `03_VALIDATION_RESULTS.md` | Builder, Astro build, and the three required suites — commands + outcomes |
| `04_PRESERVATION_CHECK.md` | Git/scope verification: HEAD, staging, untracked preservation, Release 1.12 integrity |

## Final tree state (tracked)

- **Modified (3):** `Scripts/build_website_data.py`, `Site/src/data/website-data-manifest.json`, `Site/src/lib/publicLabels.ts`
- **Deleted (3):** `Site/src/data/authorship_status.json`, `Site/src/data/crosswalk.json`, `Site/src/data/fieldcov.json`
- **Created (5):** this report set. Nothing staged; HEAD remains `b644fbf`.

One environment issue documented separately (§03): `npm run check` (`astro check`) crashes inside
the pre-installed `@astrojs/language-server` on untouched files — pre-existing, unrelated to this
change; `tsc --strict` on the touched file passes and the full Astro build (3,022 pages) succeeds.
