# 03 — Validation Results

| Check | Result |
|---|---|
| Old paths absent / archived paths present | ✅ 3/3 absent, 3/3 present |
| Byte-identity (SHA-256 pre vs post move) | ✅ all three identical (hashes in `01_…md`) |
| `python -m py_compile` on archived scripts (×3, no execution) | exit 0 |
| `python Scripts/verify_freeze_checksums.py` | exit 0 — `PASS: all authoritative inputs match the frozen checksums or valid governance amendments` — **no amendment needed**, as predicted (scripts unpinned) |
| `npm.cmd run build` | exit 0 — 3,022 pages in 29.0 s (prebuild guard green) |
| `tsc --strict` (search/compare/publicLabels) | exit 0 |
| `validate_website.py` | exit 0 — errors 0 warnings 0 pages 3023 links 164981 |
| `validate_discovery_relationships.py` | exit 0 — nodes 2997 edges 15127 errors 0 |
| `regression_current.py` | exit 0 — 27/27 |
| `regression_iteration_15.py` | exit 0 — ALL PASSED |
| `regression_iteration_96.py` | exit 0 — ALL PASSED |
| `regression_iteration_99.py` | exit 0 — ALL PASSED (first attempt's log path had a typo — `IST` vs `AST` — invalidating that capture; re-run cleanly, result above) |
| `regression_iteration_101.py` | exit 0 — ALL PASSED |
| `git diff --check` (unstaged) | exit 0 — clean |
| `git diff --cached --check` (staged) | exit 0 — clean |

No release payloads, manifests, or generated content changed unexpectedly: status contains no
`Site/src/data`, `Site/public`, `Site/src/content`, or `Data/Releases` entries beyond I118–I123's
pre-existing state. `validate_website.py`'s incidental `WEBSITE_VALIDATION_REPORT.md`
regeneration (known single-line 155→152 diff) was restored specifically, as in prior iterations.
