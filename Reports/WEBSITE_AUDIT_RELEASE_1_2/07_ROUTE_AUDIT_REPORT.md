# 07 — Route and Entity Coverage Audit (Stage E)

**Date:** 2026-12-12 · **Artifact:** `06_ROUTE_COVERAGE.csv` (one row per generated HTML route).
**Method:** every generated `.html` file was enumerated, fetched over HTTP from the local Astro preview server (`http://localhost:4321/che-research-landscape/…`), and checked for status, title, entity ID in title/body, missing-data/render-error markers and internal-link count.

## 1. Recalculated route inventory — 1,658 routes

| Category | Routes | Expected from release | Result |
|---|---|---|---|
| Home / overview | 1 | 1 | OK |
| Taxonomy explorer index | 1 | 1 | OK |
| Field detail pages | 67 | 67 fields | OK |
| Faculty explorer index | 1 | 1 | OK |
| Faculty detail pages | 101 | 101 faculty | OK |
| Institutional coverage | 1 | 1 | OK |
| Trends explorer index | 1 | 1 | OK |
| Trend detail pages | 22 | 22 trend signals | OK |
| Evidence explorer | 1 | 1 | OK |
| Source detail pages | 516 | 516 sources | OK |
| Publication detail pages | 219 | 219 publications | OK |
| Topic detail pages | 248 | 248 topics | OK |
| Research-question detail pages | 406 | 406 questions | OK |
| Method detail pages | 56 | 56 methods | OK |
| Technology detail pages | 14 | 14 technologies | OK |
| Search, About, 404 | 3 | 3 | OK |
| **Total** | **1,658** | recalculated, not assumed | **OK** |

The previous total of 1,658 pages was **not** assumed; it was recomputed from entity counts (1 + 1 + 67 + 1 + 101 + 1 + 1 + 22 + 1 + 516 + 219 + 248 + 406 + 56 + 14 + 3 = 1,658) and matched against the built output.

There is no separately routable contradiction/evidence-gap detail page in this implementation; all 30 issues are rendered in full on the Evidence Explorer (`/evidence/#issues`) with their IDs, conflicting records, resolution and sources. Relation detail pages are likewise not separately routable; typed relations are displayed on field pages and in the Evidence Explorer, satisfying the "where supported" clause.

## 2. Per-route checks

- **HTTP success:** 1,658 / 1,658 returned HTTP 200.
- **Title:** every route has a non-empty `<title>`; entity detail titles include the canonical entity ID (faculty titles were updated to `Name (ID) — Faculty Profile` so the ID is machine-verifiable).
- **Entity ID:** for all 1,644 entity detail routes the route ID appears in both title and body; no duplicate canonical route was found (the 1,658 route strings are unique).
- **Render errors:** no route contains `Source document could not be rendered`, `Internal Server Error`, `getStaticPaths error`, `="undefined"`, `>undefined<` or a word-boundary `NaN`.
- **Internal links:** `validate_website.py` checked 26,384 internal links with 0 broken after the final build.

## 3. Defects found and corrected during this stage

1. **Institutional coverage bars showed `[object Object]` and `width:NaN%`** because release 1.2's `institution_coverage.json` replaced the numeric field map with four scalar counts. Root cause: page expected a number but received an object. Fix: derive `fieldCount = Object.keys(fields).length` from the release-derived map in the page; regenerate and re-verify. The route-audit `NaN` check now passes.
2. **Evidence/field/source pages rendered `[object Object]` as claim status** because `AUDIT_OVERLAY.claim_audit_status` values are objects `{audit_status, verification_depth, findings}`. Fix: generator now emits a normalised `claim_audit_status` code map plus `claim_audit_status_raw`; all display pages consume the code map. Verified 0 occurrences of `[object Object]` in the built site.
3. **Faculty detail titles omitted the canonical ID.** Fixed as described above.

## 4. Long pages and truncation

The Evidence Explorer and field pages contain long evidence tables. Each truncated section states an explicit count and provides a working **Show all remaining …** button; browser testing confirmed the sources section expands from the initial view to all 516 rows and the button state changes to "All records shown". Field pages show up to 80 linked claims with an explicit count and a search link; source pages show up to 80 claims with an explicit count and a search link. No record is silently hidden.

## 5. Verdict

Route coverage **PASS**: 1,658/1,658 routes functional, unique, correctly titled and free of render-error markers; all required entity routes present.
