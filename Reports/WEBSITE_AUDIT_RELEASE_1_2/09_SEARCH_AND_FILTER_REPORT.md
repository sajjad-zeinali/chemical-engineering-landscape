# 09 — Search, Filters and Navigation (Stage F)

**Date:** 2026-12-12 · **Artifact:** `08_INTERACTION_TEST_MATRIX.csv` (38 executed browser interactions).
**Method:** real headless Chrome via `playwright-core` driving the local Astro preview at `/che-research-landscape/`. Raw observations: `_working/browser_results.json`.

## 1. Global search

Search is client-side over the 1,658-record index regenerated from CONTENT-RELEASE-1.2. Results are grouped by entity type with per-group counts, and each result shows its canonical ID. The index now includes publication authors, authorship status, DOI status, field status and trend classification.

| Query class | Example query | Observed |
|---|---|---|
| Domain name | `Separation Processes` | 12 results across domain (1), field (9), source (2) |
| Field name | `Membrane Separations` | 1 result → `FLD-SE-05` |
| Faculty name | `Mostoufi` | 7 results (faculty 1, publication 6) |
| Publication title | `recurrence CFD` | 1 result → `PUB-0001` |
| Publication author | `Shariatifar` | 2 publication results (author indexing works) |
| Source title | `Bioreactor scale-up` | 3 results (topic 1, source 2) |
| Topic label | `Oxygen transfer and kLa` | 1 result → `TOP-BI-01` |
| Method | `CFD` | 22 results across six entity types |
| Technology | `fluidized/spouted bed` | 1 result → `TEC-001` |
| Trend title | `Electrochemical and multiphase` | 1 result → `TRD-0001` |
| ID | `PUB-0113` | 1 result → the publication page |
| Case-insensitive | `mostoufi` | same 7 results as `Mostoufi` |
| Special characters | `kLa`, `fluidized/spouted bed` | 12 and 1 results respectively |
| Long string | full 77-character source title | 1 result → `SRC-BI0001` |
| Empty result | `zzzznotfound` | explicit "No matching records" empty state |

Entity-type filter restricted `Mostoufi` to 6 publication results; the status filter restricted `Separation` to the single PARTIAL field. `?q=hydrogel&type=field` restored query and type on load. Reset cleared query, type, status and URL. Filter changes use `replaceState` so URLs are shareable without flooding history; browser back from Faculty returned to Taxonomy correctly.

## 2. Filters

| Filter | Observed | Independent check from release data |
|---|---|---|
| Taxonomy domain `DOM-SE` | 9 fields | 9 fields in domain |
| Taxonomy status `PARTIAL` within `DOM-SE` | 1 field = `FLD-SE-07` | canonical status |
| Taxonomy combined (PARTIAL + `membrane`) | 0 fields | correct given constraints |
| Taxonomy URL `?domain=DOM-SE&status=PARTIAL` | controls restored, 1 field | — |
| Faculty university `AUT` | 28 professors | 28 AUT faculty records |
| Faculty tier `PRIMARY` | 75 professors | 75 faculty with ≥1 PRIMARY array entry |
| Faculty field `FLD-SE-05` | 19 professors | 19 faculty linked to that field |
| Faculty combined `AUT` + `PRIMARY` | 25, URL persisted | 25 AUT faculty with PRIMARY |
| Trend domain `DOM-BI` | 3 signals | 3 in trend register |
| Trend dimension `enabling method` | 3 signals | canonical dimension count |
| Trend maturity `emerging` | 7 signals | canonical maturity labels |
| Trend support `WEAKLY_SUPPORTED` | 4 signals | 4 in `AUDIT_OVERLAY` |
| Evidence entity-type `sources` | 516 rows, only sources section visible | 516 sources |
| Evidence status `PARTIALLY_SUPPORTED` | 291 rows | 291 in overlay |
| Evidence DOI `DOI_NOT_AVAILABLE` | 136 rows | 136 sources |
| Evidence show-all (sources) | 516 rows visible, button disabled/labelled | no silent truncation |
| Mobile faculty filter `SUT` | 31 professors, no horizontal overflow | 31 SUT faculty |

All interactive controls performed a visible state change; none was inert or decorative. Empty-result states showed an explicit count and explanation. Mobile controls were full-width and operable.

## 3. Defects fixed in this stage

- URL-query persistence was absent on taxonomy, faculty, trends and evidence filters. Added read-on-load / write-on-change / `popstate` handling to each page; verified by `?domain=DOM-SE&status=PARTIAL` restore and `?uni=AUT&tier=PRIMARY` persistence.
- An earlier run used two non-existent smoke-test IDs (`TOP-BI00001`, `QST-BI00001`); the test data was corrected to canonical `TOP-BI-01` / `QST-BI-01`. This was a test error, not a website defect.

## 4. Verdict

Search and filter behaviour **PASS**: all required query classes, entity-type distinctions, facet filters, empty states, case handling, special/long strings, URL persistence, reset, back/forward and mobile operation were exercised in a real browser with the expected results.
