# 07 — Validation and rendered-page inspection

| Check | Result |
|---|---|
| Diff audit vs backups | fields.json: only `scope_design` on 34 fields; vocabularies.json: only PRC/APP records (definition + source_ids); all other records byte-identical |
| Builder release gate (125 files, after 3-file manifest amendment) | PASS |
| Astro build | PASS 3,005 pages |
| `validate_website.py` | 0 errors, 0 warnings (3,006 pages) |
| `validate_term_glosses.py` | PASS — 70 glosses unchanged (PRC/APP definitions correctly outside gloss collections) |
| `regression_current.py` | PASS |
| Dist inspection | Applications page: APP-001/002/007/008/009 definitions render; PS-01 + PI-08 new scope ledes present; DIF-C2 "candidate MTH addition" still present in MA-07 dist (preserved by design) |
| Playwright rendered | Desktop /applications/: definition cards + serving-field scope lines readable. Mobile 390px FLD-PS-01: new scope lede + Start-here structure intact. Local subpath-CSS caveat as prior iterations (unstyled screenshots; DOM verified) |

Scientific defensibility: every scope clause traces to the field's own §A boundary prose or taxonomy rules (Rule 3 EN-05, Rule 5 TF-01/PI-01, Q2 PI-08 — all pre-existing); PRC/APP definitions trace to mined field paragraphs/claims (§04 CSV sources). No validator regressions; no identifiers/classifications changed.
