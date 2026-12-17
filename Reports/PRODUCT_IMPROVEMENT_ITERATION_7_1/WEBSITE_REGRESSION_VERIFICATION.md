# Website Regression Verification

**Project:** Chemical Engineering Research Landscape
**Build inspected:** `Site/dist/` (fresh `astro build`, 2,960 static pages, 0 errors, completed 2026-12-17)
**Source inspected:** `Site/astro.config.mjs`, `Site/src/plugins/normalize-math.mjs`, `Site/src/data/meta.json`
**Date:** 2026-12-17
**Verification method:** Inspection of built field/topic/question pages; release tracking in `meta.json`; source-reference check on built topic/question pages; equation/heading-ID presence on FLD-EN-07/08; canonical-link and navigation check; full-field-page scan for `<pre>`/`katex-error`.

---

## 1. Site uses Release 1.3

Evidence: `Site/src/data/meta.json` — `release_id: "CONTENT-RELEASE-1.3"`, `data_source: "Data/Releases/CONTENT-RELEASE-1.3/"`, counts matching the release (248 topics, 406 questions, 585 relations, 516 sources, 1000 claims). Built pages render `Data: CONTENT-RELEASE-1.3` in the header and `data release CONTENT-RELEASE-1.3` in the footer. Subscribed data (`topics.json`, `questions.json`) is the 1.3 version (21 dangling references removed). Verified: built topic page TOP-MA-01 no longer references removed SRC-MA0001 (now cites valid SRC-MA0003, SRC-MA0004); none of the six removed source IDs appears in sampled built topic/question pages.

## 2. Both affected mathematics pages

FLD-EN-07 and FLD-EN-08 do **not** render correctly — see `MATHEMATICS_RENDERING_VERIFICATION.md`. First equation of each multi-line block lost; post-block sections trapped in `<pre>` as raw text; section C–I heading IDs absent; anchor navigation broken. This is the one website defect.

## 3. Corrected topic and question pages no longer reference nonexistent sources

Verified at the data level (21 references removed from 1.3 `topics.json`/`questions.json`; six IDs absent from `sources.json`) and at the built-site level (sampled topic/question pages reference only valid sources; no removed ID found). No replacement sources were fabricated.

## 4. Canonical links and navigation

- Primary navigation present in built pages (Overview, Explore, Fields, People, Evidence, Search, About) with `aria-label="Primary navigation"`.
- Breadcrumbs present on field pages (Home → Taxonomy → Domain → Field).
- Breadcrumb and field/topic links resolve to registered IDs (spot-checked: FLD-SE-05, MTH-*, TEC-*, APP-*, topic pages).
- **HTML `<link rel="canonical">` tags were NOT found** on FLD-EN-07/08. This is a pre-existing site design characteristic, not a regression introduced by Iteration 7 (the site relies on data-source provenance banners rather than HTML canonical links). Navigation remains functional.
- Cross-references table present on field pages; relation types match link targets (e.g. `uses_method` → MTH-*, `related_to` → FLD-*).

## 5. Regressions introduced by plugin or release migration

Full-field-page scan (all 67 field pages):
- `katex-error` spans: 0 on all pages.
- `<pre>` containing KaTeX math (defective pattern): exactly 2 pages — FLD-EN-07 and FLD-EN-08 (the pre-existing defect the plugin was meant to fix; it remains unfixed).
- All other 65 field pages render correctly with legitimate code-block `<pre>` tags only; topic pages have 0 `<pre>` tags.
- No new regression on unrelated pages: navigation, breadcrumbs, cross-references, claims, sources, and evidence sections all intact.

## 6. Build output corresponds to current source and release

A fresh `astro build` completed (2,960 pages, 0 errors, ~27 s). The freshly built FLD-EN-07/08 output is byte-identical in defect pattern to the pre-existing `dist` (same `<pre>` trapping, same missing equations), confirming the `dist` was built from the current source/plugin and is not stale.

## Findings

| # | Severity | Affected file/page/record | Evidence | Consequence | Recommended next action |
|---|---|---|---|---|---|
| W-01 | Critical | `Site/dist/fields/FLD-EN-08/index.html` (and FLD-EN-07) | Fresh build; section-heading ID absence; `<pre>` trapping | Two field pages' main scientific content not rendered as formatted HTML; users see broken/partial content | Fix `normalize-math.mjs`; re-build; re-verify |
| W-02 | Info | Built site (all pages) | Inspection of `<link rel="canonical">` | No HTML canonical links; not a regression, pre-existing design | No action (design choice) or add canonical links if required by policy |
| W-03 | Info | `Site/src/data/meta.json` | `release_id: CONTENT-RELEASE-1.3` | Site authoritatively tracks release 1.3 | None |

**Website regression safety verdict: `PASS_WITH_QUALIFICATIONS`** — no new regressions on unrelated pages; the only defect (W-01) is the pre-existing math-rendering failure on FLD-EN-07/08 that Iteration 7 reported as fixed. Navigation, canonical/provenance references, and the release-1.3 migration are sound.
