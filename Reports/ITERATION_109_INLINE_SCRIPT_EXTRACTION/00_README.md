# Iteration 109 — Compare/Search Inline Script Extraction (Roadmap Step 6)

**Type:** implementation of Step 6 only from the Iteration 103 roadmap,
after reading Iterations 103–108. **Date:** 2026-12-20.
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, measured
**23** tracked modifications at start (the brief’s 25 from I108 was
corrected there and here; evidence governs), all preserved except the
explicitly authorized Step-6 files below.

## Verdict: PASS_WITH_QUALIFICATIONS

- **Blocks extracted (2, verbatim):** the Compare inline script
  (737 lines) → `Site/src/scripts/compare.ts` (40,473 B,
  `2b2d52d4…`); the Search inline script (656 lines) →
  `Site/src/scripts/search.ts` (35,210 B, `1810da46…`). Both templates
  now carry only the established BaseLayout-pattern import
  (`import '../../scripts/<name>';`). No logic was rewritten, minified
  or refactored — the sole textual change inside the moved code is the
  relative `publicLabels` import path (`../../lib/` → `../lib/`), plus
  uniform dedentation. No other inline script was touched (explore,
  evidence, questions remain inline; roadmap scope was compare/search).
- **Execution order/behaviour preserved:** no `define:vars`, no
  serialized props — both scripts were already TS modules using
  `import.meta.env.BASE_URL`, DOM lookups at module eval, client-side
  `fetch` of the same JSON shards, `CERLShortlist` global (loaded by
  the unchanged BaseLayout script) and `URLSearchParams`/history state.
  The import-only replacement runs through the identical Astro bundling
  mechanism. Browser parity is exact (`03_…md`): search `hydrogen` →
  “60 shown of 185”, `type=field` → “4 results” with identical URL
  state; compare shared-link loading, remove-click and URL rewrite
  identical — desktop and mobile, **0 console errors** before and after.
- **Generated-output differences (intended, explained):** Compare chunk
  is *content-identical* (same hashed filename `xgiEN74c.js`, 26,516 B);
  Search chunk renamed `Dudc25qF.js` (18,795 B) → `DXZPYktu.js`
  (18,775 B, −20 B bundling-wrapper delta) with behaviour proven
  identical above. Generated HTML on both pages now references the
  external chunks with no large inline bodies (only the pre-existing
  250–263 B JSON-LD block, unchanged). All other chunks/CSS/favicons
  keep their I105-built names and sizes; tracked scientific data is
  untouched (no builder run).
- **Files changed:** tracked — `Site/src/pages/compare/index.astro`
  (+1/−737), `Site/src/pages/search/index.astro` (+1/−656),
  `Scripts/regression_current.py` (+9/−2, R11c retargeted to the
  extracted modules at equal strength — see `02_…md` §3); new untracked
  — `Site/src/scripts/compare.ts`, `Site/src/scripts/search.ts`.
  Tracked count 23 → 26, exactly those three files.
- **Sole qualification:** `astro check` cannot run in this environment
  — the bundled `@astrojs/language-server` crashes transforming the
  untouched `Badge.astro` (`convertToTsx is not a function`), a
  pre-existing toolchain incompatibility unrelated to this change.
  Substituted evidence: project `tsc --noEmit -p tsconfig.json` clean
  (exit 0), production Astro build clean, browser parity exact.

**Step 6 is complete, and Step 7 (payload sharding, separately scoped)
is safe to begin.** No commit, push or deployment.

| File | Content |
|---|---|
| 01_SCRIPT_DEPENDENCY_AND_BEHAVIOUR_BASELINE.md | Pre-extraction locations, sizes, contracts, timings, baseline browser behaviour |
| 02_IMPLEMENTATION_REPORT.md | Exact extraction mechanics, files created/modified, R11c follow-up |
| 03_BUILD_AND_BROWSER_VALIDATION.md | Build/check results, chunk/HTML diffs, before/after browser parity, battery |
| 04_DIFF_AND_INTEGRITY.md | Final diff, preservation of the 23, readiness for Step 7 |
