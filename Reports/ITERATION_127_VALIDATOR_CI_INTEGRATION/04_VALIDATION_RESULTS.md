# 04 — Validation Results

## The three integrated validators (run independently, timed)

| Validator | Exit | Result | Time |
|---|---|---|---|
| `validate_question_researcher_relevance.py` | 0 | PASS V01–V11 (ends `PASS V11 no unsupported 'works on this question' presentation`) | ≈0.6 s |
| `validate_educational_layer.py` | 0 | `errors: 0`, `VERDICT: PASS` | ≈0.5 s |
| `validate_navigation_integrity.py` (repaired) | 0 | `OK` — 164,944 links 0 broken; 3,019 search records 0 broken; `technologys` 0 files | ≈3.8 s |
| `validate_faculty_topic_register.py` (manual, unchanged) | 1 (expected) | 13/14; sole FAIL F05 `FTM-0012 'no active link PUB-0107'` — known drift, not a gate | ≈1.3 s |

Combined wall for the four runs: 6.3 s. Faculty file diff vs HEAD: **empty** (unchanged).

## Build, types, freeze, battery

| Check | Result |
|---|---|
| `npm.cmd run build` (prebuild guard fires) | exit 0 — 3,022 pages in 26.5 s |
| `tsc --strict` (search/compare/publicLabels, from `Site/`) | exit 0 |
| `verify_freeze_checksums.py` | exit 0 — PASS (frozen data untouched) |
| `validate_website.py` | exit 0 — errors 0 warnings 0 pages 3023 links 164981 |
| `validate_discovery_relationships.py` | exit 0 — nodes 2997 edges 15127 errors 0 |
| `regression_current.py` | exit 0 — 27/27 |
| `regression_iteration_15.py` | exit 0 — ALL PASSED |
| `regression_iteration_96.py` | exit 0 — ALL PASSED |
| `regression_iteration_99.py` | exit 0 — ALL PASSED |
| `regression_iteration_101.py` | exit 0 — ALL PASSED |
| `git diff --check` / `git diff --cached --check` | both exit 0 (after LF-normalizing the 6 inserted YAML lines — see `03_…md`) |

No generated payloads, release manifests, or frozen data changed (builder not re-run in I127;
no `Data/` or payload diffs in status). `validate_website.py`'s incidental
`WEBSITE_VALIDATION_REPORT.md` regeneration was restored specifically, as in prior iterations.
Counts identical to all prior iterations (3,022 built / 3,023 validated pages, 164,981 links).
