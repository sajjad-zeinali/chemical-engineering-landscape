# 07 — Validation and rendered-page inspection

## Record-level
- Field-by-field diff vs pre-I75 backup: **only `description`** changed, on 247 records; IDs/names/field/question/source relationships byte-identical. TOP-PI-35 verified unchanged.
- Leakage sweep: 0 descriptions contain CLM-/SRC- tokens or "evidence gap" audit language; 0 "Objects of study:" stubs remain.
- Lengths: changed descriptions min 197 / median 357 / max 610 chars (PI-37 light edit 210).

## Cross-topic
Sibling clusters reviewed during authoring (see §05); no two descriptions interchangeable (spot-verified BI/SE/EN/MA clusters); shared concepts (kLa, FBA family, D/z, AF4, MPC) defined consistently with I74 method records and not redefined divergently.

## Website
| Check | Result |
|---|---|
| Builder release gate (125 files, after topics.json manifest amendment) | PASS |
| Astro build | PASS 3,005 pages |
| `validate_website.py` | 0 errors, 0 warnings (3,006 pages, 160,863 links) |
| `regression_current.py` | PASS |
| `validate_term_glosses.py` | PASS (70 glosses; topic texts introduce no new gloss terms requiring inventory change) |
| Dist sampling (9 domains: TF-17, RE-06, SE-13, PS-07, MA-24, BI-32, EN-24, PI-37, EM-09) | Enriched lede present, no meta leakage |
| Playwright rendered | Desktop TOP-SE-13: lede + parent field + questions + supporting sources all present. Mobile 390px TOP-BI-01: readable, problem clause + TOP-BI-34 contrast visible. Local-serve CSS subpath caveat as I73/I74 (unstyled screenshots; DOM/layout verified) |

Determinism: builder rerun behaviour unchanged (additive data-only change; manifest gate re-verified each run).
