# 03 — Validation Results

All commands run from the repo root (build from `Site/`) in the existing environment
(Python 3.11, Node 24 per CI config; `node_modules` pre-installed). PowerShell execution policy
blocks the `npm.ps1` shim, so `npm.cmd` was used — same npm, no scope difference.

| # | Command | Exit | Result |
|---|---|---|---|
| 1 | `python Scripts/build_website_data.py` | 0 | `release: CONTENT-RELEASE-1.12 \| release files verified: 125` (checksum gate passed — Release 1.12 source intact); search entries 3,019; discovery nodes 2,997 / edges 15,127 / skipped 0; claim-source links 1,310 |
| 2 | `npm.cmd run build` (in `Site/`) | 0 | **3,022 pages built in 40.13s** — full Astro/Vite build green with the de-exported label map |
| 3 | `python Scripts/validate_website.py` | 0 | `errors 0 warnings 0 pages 3023 links 164981`; includes freeze-checksum, term-gloss, tier3-gloss subprocess gates |
| 4 | `python Scripts/regression_current.py` | 0 | **27 checks, 27 passed, 0 failed** (CONTENT-RELEASE-1.12) |
| 5 | `python Scripts/regression_iteration_101.py` | 0 | **ALL ITERATION 101 CHECKS PASSED** (incl. tamper-detection fixtures) |
| 6 | `tsc --noEmit --strict … src/lib/publicLabels.ts` | 0 | A-02 type-safety verified directly |
| 7 | `npm.cmd run check` (`astro check`) | 1 | **Pre-existing toolchain failure — see below; not caused by this change** |

No test was weakened or skipped. Suites 3–5 are the three required by the Iteration 118 brief,
run unmodified against the rebuilt `dist/`.

## Pre-existing environment issue (documented separately, per brief)

`astro check` crashes before producing diagnostics:

```
Error: TypeError: (0 , astro2tsx_1.convertToTsx) is not a function.
Cannot read properties of undefined (reading 'DoesntExist')
  at @astrojs/language-server/dist/core/astro2tsx.js:22:67
  … transforming Site/src/components/Badge.astro
```

This is an incompatibility inside the locally installed `@astrojs/language-server`/`@volar`
toolchain, triggered while transforming `Badge.astro` (untouched by this iteration) — it never
reaches project files. It is consistent with I117's observation that `astro check` is not wired
into CI. Mitigations already in place: strict `tsc` on the touched file passes (row 6), and the
production Astro build — which type-strips/compiles every page including all `publicLabels`
consumers — succeeds (row 2). Fixing the language-server version drift is out of Batch 1 scope;
flagged for a future tooling iteration.

## Validator side-effect disclosure

`validate_website.py` regenerates `Reports/WEBSITE_VALIDATION_REPORT.md` on every run. Its
regenerated content differed from HEAD by exactly one line —
`Derived website files verified: 155 / 155` → `152 / 152` — i.e. independent confirmation of the
expected 3-entry manifest reduction, with all other lines unchanged (freeze verified 92/17/0,
release manifest 0 problems, field/faculty pages 67/67 and 101/101). To keep the final tree to
exactly the authorized scope, that generated report was restored to HEAD after validation
(`git checkout -- Reports/WEBSITE_VALIDATION_REPORT.md`). **At commit time**, the owner should
include the regenerated 152/152 version (re-running the validator reproduces it deterministically)
or leave the historical snapshot — either is consistent; it is not a code change.

## Post-change reference sweeps

- `Site/src` grep for `authorship_status.json|fieldcov.json|crosswalk.json` → **no matches**.
- `INSTITUTION_NAMES` in `Site/src` → only definition (line 157) + internal use (line 163).
- Builder internal crosswalk path intact: `"crosswalk": load("registry/source_crosswalk.json")`
  (line 73), sanitize loop, and `files["crosswalk"]` reads (lines 1296–1297) all present; the
  regenerated parent-source resolution output is byte-identical (§02), proving behavior preserved.
