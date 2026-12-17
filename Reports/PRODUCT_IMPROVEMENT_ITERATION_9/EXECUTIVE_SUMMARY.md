# Executive Summary — Iteration 9: User Experience & Content Usability

**Project:** Chemical Engineering Research Landscape
**Iteration:** 9 (UX & content usability; no scientific-data changes)
**Date:** 2026-12-17
**Data baseline:** `CONTENT-RELEASE-1.5` (unchanged; verified intact)
**Stack:** unchanged (Astro 5 static site, no new dependencies)

---

## Headline result

The site already had strong content (Iteration 8 closed the scientific review) and a working
discovery layer, but a first-time student still had to learn the site's internal vocabulary
before it became usable. Iteration 9 removed that friction in the shared templates —
navigation, search landing, field-page order, breadcrumbs, page titles, and researcher
cards — without touching any authoritative data.

**Verdict: `PASS_WITH_QUALIFICATIONS`** — all Iteration 9 usability objectives were
implemented and browser-validated; the remaining qualifications are inherited
data/presentation boundaries documented in `REMAINING_LIMITATIONS.md`.

## What was actually wrong (evidence, not opinion)

1. **Search landing flooded visitors.** Opening `/search/` with no query rendered 200 result
   cards ("200 shown of 2959"); the intended "Ready to explore" guidance was unreachable
   code. Confirmed in headless Chromium before the fix.
2. **The same destination had two or three names.** Header "People" vs footer "Researchers"
   vs page "Faculty Explorer"; header "Search" vs page "Research Explorer"; footer "Guided
   Discovery" vs header "Explore". A newcomer cannot tell whether these are different places.
3. **Field pages buried the field.** The explanatory document sat below a stats strip, a long
   "Quick orientation" panel (full topic descriptions in narrow columns), a limitations
   panel, and an evidence panel — a student had to scroll past ~12,000 px of metadata
   (measured) before the educational content began.
4. **Researchers were identified by field codes.** Faculty cards showed `FLD-EM-06 · FLD-EN-02…`
   instead of field names, and field names were not searchable there.
5. **Guided discovery started from an 853-option dropdown** with no way to filter it.
6. **Topic/question pages were orphaned from their field** in breadcrumbs (routed via
   "Evidence"), and browser-tab titles led with internal IDs (`FLD-TF-01 — …`).
7. **The About page named the wrong release** ("records inside CONTENT-RELEASE-1.2", stale
   since Release 1.5).

## What changed (21 template/CSS files; zero data files)

- **One name per destination** everywhere (header, footer, titles, cross-links):
  Overview · Explore · Fields · Researchers · Evidence · Search · About.
- **Search landing is calm:** guidance + three worked examples; typing, browsing by
  type/domain, and deep links (`?type=field` → 67 fields) all still work; a 1-character
  query now shows "Keep typing" instead of 200 cards; `autofocus` removed so keyboard
  order starts at the skip link.
- **Field pages teach first:** Contents ("On this page") → field document → stats →
  orientation panels → evidence → limitations. Topic descriptions in the orientation
  panel are truncated; questions there are now links.
- **Fields page** gained a "Jump to a domain" index (all 9 domains, anchor-linked);
  **homepage domain cards** now name three example fields each so domains are
  distinguishable before clicking; hero states the audience (students and early-career
  researchers).
- **Topic/question breadcrumbs** now run Fields → Domain → Field → Topic, so a visitor
  always knows where they are; question pages use the question itself as the heading.
- **Page titles lead with names**, not IDs (history/tabs/bookmarks become scannable).
- **Researchers cards show field names** and are searchable by field name
  ("Fluid Mechanics" → 10 professors, verified in-browser).
- **Explore starting points are filterable** ("polymer" → 29 of 853 shown, verified).
- **Evidence Explorer** opens its plain-language legend and tells newcomers where to start;
  its status/DOI filter dropdowns now show human labels alongside codes.
- **About** reads the release dynamically from `meta.json` (1.5), removing the stale string.
- Touch target for filter-dismiss chips raised 24 px → 36 px.

## Validation (real Chromium, not just source reading)

- Production build: **2,960 pages, 0 errors**; project validator **0 errors / 0 warnings /
  96,385 internal links**; site-wide math scan **0 KaTeX errors, 0 raw `$$`**.
- Headless Chrome (CDP device emulation) at 390 px / 768 px / 1280 px: no horizontal
  overflow on homepage, fields, or field pages; search/explore/faculty interactions
  exercised end-to-end (see `VALIDATION_RESULTS.md`).
- First Tab on the homepage lands on the skip link with a visible 2 px outline.
- Release 1.5 manifest re-verified (133 files, 0 mismatches); validator confirms frozen
  files 90/90 and derived site data 95/95 — **no scientific data was modified**
  (the data builder was not re-run; only templates changed).

## What this iteration deliberately did not do

No data edits, no new dependencies, no visual redesign, no new features beyond filtering
the existing Explore list. Subfield prose gaps, inline ID codes inside field documents,
and title-only status hints remain as documented limitations (they are data-level or
require component-level work beyond this iteration's low-risk template scope).
