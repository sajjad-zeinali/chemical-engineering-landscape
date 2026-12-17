# Final QA Report — Stage 6.1 Editorial Polish

**Date:** 2026-12-13 · **Verdict:** `PASS_WITH_QUALIFICATIONS`

## 1. Build and validators

| Check | Result |
|---|---|
| `python Scripts/build_website_data.py` | 133/133 release checksums + manifest self-hash verified; 92 derived files including new `field_citations.json` |
| `cmd /c npm.cmd run build` | **1,658** static pages, 0 errors |
| `verify_freeze_checksums.py` (isolated) | 109 verified, 0 problems |
| `validate_phase1.py` (isolated) | 0 errors, 0 warnings; 67 docs, 516 sources, 1,000 claims; 63 COMPLETE / 4 PARTIAL |
| `validate_phase2.py` (isolated) | 0 errors, 0 warnings; 101 faculty, 488 links |
| `validate_phase3.py` (isolated) | 0 errors, 0 warnings, 7 accepted exceptions |
| CONTENT-RELEASE-1.2 validation | 133/133 files and self-hash verified; release unchanged |
| Website data validation | 92/92 derived files verified |
| `validate_website.py` (isolated) | 0 errors, 0 warnings; 1,658 pages, 30,286 internal links, 0 broken |
| Stage 6 `regression_1_2.py` | **22/22 PASS** |
| Stage 6 `final_validation.py` | **13/13 PASS** |
| Route audit | **1,658/1,658 HTTP 200**, 0 render-error markers, 0 duplicate routes |

Validators that write reports were run in `<project-root>/AppData\Local\Temp\opencode\stage6_isolated\` with the final `dist` copied in.

## 2. Browser QA (real headless Chrome via temporary playwright-core)

- **29 page visits:** one field page from each of the nine domains (`FLD-TF-01`, `FLD-RE-01`, `FLD-SE-01`, `FLD-PS-01`, `FLD-MA-01`, `FLD-BI-01`, `FLD-EN-01`, `FLD-PI-01`, `FLD-EM-01`), plus a PARTIAL field, uncertain-authorship publication, unsupported trend, faculty profile, overview, evidence, search and 404.
- **Interactions (4):** author search (2 results), taxonomy URL-filter restore (1 field in `DOM-SE` with PARTIAL), evidence DOI filter (136 rows), and clicking a reference link from a field page to the filtered claim in the Evidence Explorer.
- **Responsive (12 checks):** desktop 1440×900, tablet 820×1180, mobile 390×844 on overview, field, faculty and evidence pages. **0 horizontal overflow**.
- **Console errors 0; failed non-icon requests 0.**
- **29 screenshots** in `screenshots/`.
- Field pages tested all show the new **References in this document** panel. Equations (KaTeX) render on the tested field pages; tables and badges remain intact.

## 3. Citation and marker scan

- Source documents: 5,668 inline markers.
- Built site, all 1,658 HTML pages, excluding collapsed reference panels: **96 occurrences on 2 pages** (`FLD-EN-07`, `FLD-EN-08`), all inside malformed display-math blocks inherited from the release-derived documents. The previously isolated `MTH-053` occurrence was removed at display.
- Browser narrative scan on 29 representative pages: **0** inline markers.
- On the 13 field pages visited, reference panels were present and their links resolved to claim, source or question records.

## 4. Editorial QA

- No duplicated paragraphs or newly broken wording were introduced; templates were reviewed individually rather than by global replacement.
- Terminology, status wording, navigation labels and empty states match `EDITORIAL_STYLE_GUIDE.md`.
- Limitations, qualification labels and uncertainty statements remain visible: PARTIAL fields, unverified attribution, qualified/partially supported claims, DOI states, `UNSUPPORTED` trend, co-author notes and coverage facts.
- No `.env`, credential or secret file was opened; no backend, tracking or authentication was added.

## 5. Safeguard confirmation

| Constraint | Status |
|---|---|
| CONTENT-RELEASE-1.2 unchanged | Yes — 133/133 checksums |
| Phase 3 freeze / other releases / parent project unchanged | Yes |
| Scientific claims, numbers, equations, classifications, mappings, statuses unchanged | Yes |
| Routes, search, filters, evidence panels, responsive behaviour preserved | Yes — verified |
| No deployment or publication | Yes |

## 6. Remaining limitations

1. `FLD-EN-07` and `FLD-EN-08` retain malformed math rendering and 96 visible marker tokens; editing equations is outside this stage.
2. KaTeX/emphasis artefacts in four other field documents are inherited from the release and unchanged.
3. The 67 field documents were not line-edited; presentation was changed instead.
4. Browser QA covered representative pages, not every one of the 1,658 routes by eye.

## 7. Readiness

The site is ready for **final human acceptance review**. It is not approved for public deployment; no deployment or publication was performed.

**Verdict: `PASS_WITH_QUALIFICATIONS`.**
