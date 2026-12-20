# Validation & Regression Report (all executed this session)

| Check | Command | Result |
|---|---|---|
| Transfer postflight + `--verify-only` re-run | `transfer_release_1_12.py` (+verify-only) | PASS — 125/125 destination hashes; source 133 verified |
| Site data generation | `build_website_data.py` | PASS — checksum gate verified 125 files; counts incl. tiers 147/217/124 |
| Site build | `npm run build` | PASS — 3,022 pages |
| Website validation | `validate_website.py` | **PASS — errors 0, warnings 0, pages 3023, links 164981** |
| Educational layer | `validate_educational_layer.py` | **PASS — errors 0** |
| Term glosses | `validate_term_glosses.py` | PASS after documented fingerprint regen — 80 glosses intact |
| Regression I15 (repointed 1.12) | `regression_iteration_15.py` | **ALL CURRENT-RELEASE REGRESSION CHECKS PASSED** (3 expectations rebased, §builder report) |
| Regression I96 | `regression_iteration_96.py` | **ALL ITERATION 96 CHECKS PASSED** |
| Navigation integrity | `validate_navigation_integrity.py` | **PASS** — 164,944 links, 0 broken; 3,019 search records resolved |

Notes:
- `validate_website.py` rewrote `Reports/WEBSITE_VALIDATION_REPORT.md` (its standard report output, inside the authorized working tree).
- No validator failure remained unresolved; no canonical content was edited to force a pass.
- Count synchronization: builder/regression checks recompute counts independently from
  1.12 records (claims 1005, links 1310, tiers 147/217/124, methods 66) — all concordant.
- Limitations: browser checks are text-extraction spot-checks (see BROWSER_SPOT_CHECK_REPORT.md), not a full accessibility audit; no screen-reader session was performed (pre-existing limitation, unchanged).
