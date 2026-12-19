# Validation and Regression Results

| Suite | Result |
|---|---|
| `validate_faculty_topic_register.py` (F01–F14) | **14/14 PASS** — incl. new F12 duplicate fixture (PUB-0165/0166 counted once; AUT-009 provisional+inactive), F13 no active mapping double-counts a duplicate group, F14 no shared real DOI across IDs |
| `validate_question_researcher_relevance.py` (I66) | **11/11 PASS** |
| `regression_current.py` (22 invariants) | **22/22 PASS** |
| `validate_navigation_integrity.py` | **OK** — 0 broken (links 160,212 → 160,234 with new governed links) |
| `validate_website.py` | **0 errors, 0 warnings** (3,007 pages) |
| `verify_freeze_checksums.py` | **PASS** — canonical `Data/` untouched (diff empty) |
| Builder determinism | Two consecutive full builds **byte-identical (3,118 files, 0 differing)**; register builder deterministic; 0 HTML comments; 0 duplicate hint IDs |
| Search goldens (CFD/PSE/emissions) | Unchanged shards; navigation validator resolved all search records; no search code touched in I69 |
| Compare / shortlist | Untouched code paths; builds + link integrity green |
| Browser (Playwright, local dist) | Desktop + 390px mobile verified: UT-004 faculty “Recorded topics” (TOP-PI-29, 2 supporting links, basis line, ceiling disclaimer); QST-PI-031 level-2 group listing both UT-005 and UT-004. Local base-path asset 404s noted; DOM/content unaffected |

## Targeted regression tests added (Workstream 6 list mapping)

1. Confirmed duplicate IDs — F12 (PUB-0165/0166 fixture). ✔
2. Same DOI/other IDs — F14 (no shared real DOI anywhere in supporting universe; detector found none). ✔
3. Different DOI, identical paper — G1 classified CONFIRMED on title/authors/journal despite placeholder DOI on one record; independence collapse enforced by F06/F13. ✔
4. Distinct papers, similar titles — G3/G4 classified LIKELY with per-group evidence; not collapsed in counts (conservative). ✔
5. Ambiguous siblings — queue records inactive; F10 asserts non-presentation. ✔
6. Abstract provenance — admissible-admissible count 0 found (policy in `02_…`); nothing promoted on abstracts. ✔
7. Historical-only — all supporting publications 2025–2027; rule recorded, no downgrade triggered. ✔
8. Provisional/review-only — 13 provisional + 6 review all `active=false`, absent from public sections (F03/F10 + AUT-009 faculty-page absence verified). ✔
9. Invalid references — F05 (faculty/topic/field/publication/active-link integrity). ✔
10. Question-level inference — template disclaimers + I66 V11 wording scan; topic mappings never render as question work. ✔

## Counts vs I68 baseline

Active 4 → **5** · Provisional 11 → **13** · Review 6 → **6** (+2 preserved
UT-004 siblings outside register) · Rejected 5 → **5** · Insufficient 1 → **1** ·
Duplicate groups: **1 confirmed + 3 likely** · Mappings with changed independent
support after dedup analysis: **1** (AUT-009, already collapsed in I68; fixture-locked
in I69) · Admissible abstracts: **0** · Questions with level-2 context: **7** (same
pages, PI-29 pages now list 2 researchers).
