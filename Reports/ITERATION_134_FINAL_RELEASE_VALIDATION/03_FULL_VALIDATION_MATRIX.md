# 03 — Full Validation Matrix

All commands are the repository's documented invocations, run sequentially on the final tree.
No failures; nothing skipped silently; no validator modified.

| # | Check | Command | Exit | Result (timed where noted) |
|---|---|---|---|---|
| 1 | Astro production build | `npm.cmd run build` (Site/) | 0 | **3,022 pages in 25.0 s** (29.6 s wall incl. prebuild guard) |
| 2 | Website validator | `python Scripts/validate_website.py` | 0 | errors **0**, warnings **0**, pages 3023, links 164981 |
| 3 | Discovery validator | `validate_discovery_relationships.py` | 0 | nodes 2997, edges 15127, errors 0 |
| 4 | Researcher relevance (new CI step) | `validate_question_researcher_relevance.py` | 0 | PASS V01–V11 |
| 5 | Educational layer (new CI step) | `validate_educational_layer.py` | 0 | errors 0, VERDICT PASS |
| 6 | Navigation integrity (repaired, new CI step) | `validate_navigation_integrity.py` | 0 | 164,944 links 0 broken; 3,019 search records 0 broken; technologys 0 |
| 7 | Regression current | `regression_current.py` | 0 | 27/27 |
| 8 | Regression I15 | `regression_iteration_15.py` | 0 | ALL PASSED |
| 9 | Regression I96 | `regression_iteration_96.py` | 0 | ALL PASSED |
| 10 | Regression I99 | `regression_iteration_99.py` | 0 | ALL PASSED |
| 11 | Regression I101 | `regression_iteration_101.py` | 0 | ALL PASSED |
| 12 | Strict TypeScript | `tsc --noEmit --strict … search.ts compare.ts publicLabels.ts` | 0 | clean (astro/client types as tsconfig provides) |
| 13 | Freeze verification | `verify_freeze_checksums.py` | 0 | PASS — frozen inputs/amendments intact |
| 14 | YAML parse + step order | PyYAML load of `pages.yml` | 0 | valid; build → website → discovery → question → educational → navigation → regressions → upload; each new validator exactly once |
| 15 | `git diff --check` / `--cached --check` | — | 0 / 0 | clean |

## Incidental-artifact handling (per stop-condition procedure)

Pre-run hash of `Reports/WEBSITE_VALIDATION_REPORT.md` recorded (`9a5cd98d…`).
`validate_website.py` regenerated it with a 2-line diff (date 2026-12-20→21;
derived-files 155/155→152/152 — the I123 untracking consequence). Proven incidental,
restored that single file exactly; post-restore hash equals the pre-run hash.
No other test side-effects; no broad restores used anywhere.

## Explicit non-results (not claimed)

- `astro check`: **not run** — known pre-existing `@astrojs/language-server` crash (I118),
  unrelated to build/tsc outcomes above.
- Browser matrices: not re-run (I121 post-fix evidence stands; no `Site/src` changes since).
- Fresh-clone build / hosted CI: see `04_…md` — NOT_VERIFIABLE_BEFORE_COMMIT.
