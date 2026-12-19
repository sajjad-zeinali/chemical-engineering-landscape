# Regression and Integrity Results

All commands executed this iteration against CONTENT-RELEASE-1.11.

| Check | Result |
|---|---|
| `Scripts/regression_current.py` (22 invariants) | **22/22 PASS** (also 22/22 pre-change baseline) |
| `Scripts/validate_question_researcher_relevance.py` (new, V01–V11) | **11/11 PASS** (one initial FAIL traced to a validator regex missing two-hyphen IDs such as `W-AUT-016`; fixed and re-run green — product code was correct) |
| Six-question battery (constructed equivalent; named I63 battery absent from tree) | 6/6 correct level treatment — see `STUDENT_JOURNEY_RESULTS.md` |
| `Scripts/validate_navigation_integrity.py` | OK — 160,153 static links, 0 broken; 2,994 search records resolved, 0 broken |
| `Scripts/validate_website.py` | errors 0, warnings 0 (3,007 pages, 160,189 links) |
| `Scripts/verify_freeze_checksums.py` (strict canonical protection) | **PASS** — all authoritative inputs match frozen checksums/amendments |
| `Scripts/build_website_data.py` regeneration | Zero diff in `Site/src/data` + `Site/public` — derived data byte-stable, canonical release untouched |
| Two-build determinism | 3,118 files SHA-256 identical, 0 differing (`dist_hashes_build*.json`) |
| HTML-comment public scan | 0 comments site-wide (was 3,006) |
| Duplicate hint-ID scan | 0 pages with duplicates (8,499 hint IDs) |
| Search goldens (shard level) | CFD 64 records, PSE 13, emissions 28 across 14 lazy shards; manifest + per-type fetch structure intact |
| Compare / lazy-shard / shortlist | Sources untouched by I66 (`git diff` empty for search/compare/scripts); pages build (compare 13,252 B, search 8,579 B); shortlist persistence/shareable-URL code unchanged |
| Mobile navigation | Code inspection: nav markup/CSS unchanged except removed comment line; **no browser session run this iteration** — recorded as a limitation, not a pass |
| Astro diagnostics | Blocked by missing `@astrojs/check` (pre-existing); builds + `tsc --noEmit` exit 0 — see `ASTRO_DIAGNOSTICS.md` |

## Canonical-data protection

`git status` after all work: modified tracked files are only
`StatusBadge.astro`, `BaseLayout.astro`, `questions/[id].astro`, and the
validator-regenerated `Reports/WEBSITE_VALIDATION_REPORT.md` (one line).
No file under `Data/Releases/` (or any canonical register) was modified.
Freeze validator PASS confirms checksum integrity.

## Performance impact

- Dist total: 66,464,863 → 66,494,552 bytes (**+29,689, +0.045%**).
- Question pages (406): 7,391,018 → 7,841,100 bytes (+450,082, +6.09%);
  mean 18,204 → 19,313 bytes. Growth is the governance panel +
  per-person counts on 385 populated pages; level-4 pages grew only by
  the panel text. No new assets/scripts/styles.
- Build time ~29–32 s for 3,006 pages (unchanged class).
- Gross comment removal ≈328 KB across 3,006 pages offsets part of the
  question-page growth in net dist totals.

## Leakage scan

Public output contains no iteration markers in HTML comments (0 found).
Internal audit IDs (e.g. AUD60-14) remain only in source-code comments
and internal reports, per existing convention; no new internal strings
were added to rendered output. (Pre-existing user-facing "Iteration 61"
scope note on the Compare page is visible copy, not a comment marker,
and was left untouched as out of scope.)
