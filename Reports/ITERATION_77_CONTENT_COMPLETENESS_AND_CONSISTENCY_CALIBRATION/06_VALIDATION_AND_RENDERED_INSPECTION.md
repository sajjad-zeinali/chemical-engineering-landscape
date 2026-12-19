# 06 — Validation and rendered-page inspection

## Executed
| Check | Result |
|---|---|
| Builder release gate (125 files; amendments: trends, semantics) | PASS |
| Astro build ×2 (trend fix; faculty wording fix) | PASS 3,005 pages |
| `validate_website.py` | 0 errors, 0 warnings (3,006 pages) |
| `validate_term_glosses.py` | PASS 70 glosses |
| `regression_current.py` | **22/22 PASS exit 0** — after fixing R06b (see below) |
| Determinism | Builder rerun: identical SHA-256 for trends.json + vocab.json |
| Diff audits | Trends: only TRD-0017 fields changed (21/22 records identical); faculty wording: single limitation string |

## Regression incident found & fixed (honesty record)
Full regression run in I77 surfaced **R06b FAIL** ("High confidence" substring absent on UT-001 page) — traced to I73's faculty limitation rewrite (wording change, semantics intact). Previous iterations viewed only tail PASS lines, missing it. I77 restored the exact phrases ("recorded High confidence is displayed only…", "Medium confidence and Low confidence are not equivalent…") with identical meaning; rebuild → R06b PASS, 22/22. No other I73–76 regression detected.

## Rendered inspection
- Playwright desktop TRD-0017: new split-maturity label + assessment render; related enriched topics (I75) flow in correctly.
- Dist spot-greps confirm I73 (PS sources panel, display_confidence downloads ×15), I74 (MTH-053 definition), I75 (TOP-BI-01 lede), I76 (APP-001 definition, PS-01 scope) all intact post-I77.
- Local-serve CSS subpath caveat as prior iterations (DOM/a11y verified; styling not assessed locally).

Pre-existing `validate_phase3` single freeze-checksum item (I73-documented) not re-run/changed in I77 — unrelated frozen lineage.
