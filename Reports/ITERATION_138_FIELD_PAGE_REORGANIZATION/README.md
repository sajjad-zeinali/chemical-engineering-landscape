# Iteration 138 — Field Page Educational-First Reorganization (F-02 + F-10)

**Status:** **F-02 FULLY RESOLVED; F-10 FULLY RESOLVED for §A/§C prose (with documented retained-ID exceptions).**
**Baseline:** `HEAD = b5ae9a1`, `CONTENT-RELEASE-1.12`.
**Date:** 2026-12-25. No commit, push, publish or deploy.

## Initial Git state

- `HEAD`: `b5ae9a1`; no tracked modifications other than the preserved I137 repair.
- `M Site/src/pages/questions/index.astro` (I137, 10+/10-: removed raw TypeScript from inline `<script define:vars>`).
- 326 untracked paths = 318 pre-existing + 8 Iteration 136 reports + 1 Iteration 137 report.
- `Site/src/content/fields/` is gitignored (`.gitignore:58`); its 67 Markdown documents are working-tree files, not Git-tracked. All 67 were preserved; no file deleted or renamed.

## Exact files changed

1. `Site/src/pages/fields/[id].astro` — Part A (F-02 template reorder; 44 lines moved/edited).
2. All 67 Markdown documents `Site/src/content/fields/FLD-*.md` — Part B (F-10 grounded ID→name prose replacements in §A and §C only; CRLF line endings preserved).
3. `Reports/ITERATION_138_FIELD_PAGE_REORGANIZATION/README.md` — this report.

Preserved unchanged: `Site/src/pages/questions/index.astro` (I137), all `Site/src/data/*`, taxonomies, question/faculty/publication records, components, styles, build config, CI and dependencies.

## Template reorganization (F-02)

**Before** (`fields/[id].astro` lines 163–215): H1 + lede + shortlist → 204 px "Start here" panel pointing to `#field-document` → **1,213 px "Explore this field's records"** panel → **401 px "Educational explanations connected to this field"** panel → `#field-document` (§A–§I). On FLD-RE-01, §A started at y=1,477 px desktop / y=2,547 px mobile (390 px).

**After:**
1. Domain line + documentation badge, H1, lede, shortlist toggle (unchanged).
2. Compact one-line `Start here — read the overview (§A) below. [Print / save field summary]` (`<p class="small muted no-print">`, same `window.print()` action, still adjacent to the document). The literal "Start here" wording was retained to satisfy the existing `Scripts/validate_website.py` EM-01 assertion without weakening checks.
3. `<section class="field-doc" id="field-document">` immediately follows (all §A–§I sections in original order, no scientific text hidden).
4. `<details class="panel info">` "Educational explanations connected to this field (N)" (anchor `#educational-connections-heading` moved to `<summary>`; collapsed by default).
5. `<details class="panel field-guide" id="explore-records" aria-labelledby="explore-records-heading">` "Explore this field's records" (existing 8-column record grid unchanged; `#explore-records` anchor preserved on the `<details>`).

No scientific content removed; records and learning aids stay accessible via native disclosures after the educational document. Print CSS already sets `details { break-inside: avoid; }`, so printing focuses on the educational narrative.

## Content changes (F-10)

Grounded replacement method (not blind global substitution) applied only to ordinary prose lines in §A and §C:
- Name lookup built from authoritative `Site/src/data/fields.json`, `domains.json`, `topics.json`, `vocab.json`.
- Each backticked or bare ID in a prose sentence replaced with its human-readable name; where the ID was linkified by `Site/src/plugins/linkify-ids.mjs`, replaced with `[Human name](exact-original-route)` (e.g. `` `FLD-TF-04` `` → `[Reaction Kinetics and Catalysis Fundamentals](../FLD-TF-04/)`), preserving the exact destination.
- Citation markers `[CLM-*]`, `[SRC-*]`, `[QST-*]`, Markdown link targets `(...)`, frontmatter, headings and table rows (`|`) were explicitly protected; no claims, citations, boundaries, assumptions or limitations were rewritten.
- Adjacent duplicated names removed (28 `name ([name](route))` collapses; dedupe of `[Name](route) Name` patterns), avoiding awkward repetition.
- **812 prose replacements** across all 67 documents: §A 580, §C 232 (395 FLD backticks + 120 FLD bare + 41 SUB + 20 DOM + 8 MTH + 2 APP in §A; 177 TOP + 38 TOP bare + 7 FLD + 2 DOM + 1 SUB in §C).

**Representative before/after examples:**
- FLD-RE-01 §A: ``the integrating field of `DOM-RE`; kinetics itself is treated in `FLD-TF-04`, multiphase hydrodynamics in `FLD-TF-01`…`` → `the integrating field of Reaction Engineering and Catalysis; kinetics itself is treated in [Reaction Kinetics and Catalysis Fundamentals](../FLD-TF-04/), multiphase hydrodynamics in [Fluid Mechanics and Multiphase Flow](../FLD-TF-01/)…`
- FLD-RE-01 §A out of scope: ``(`FLD-TF-04`, `FLD-RE-02`), … (`DOM-SE`), … (`FLD-PS-04`, `FLD-PS-03`)`` → `([Reaction Kinetics and Catalysis Fundamentals](../FLD-TF-04/), [Heterogeneous Catalysis and Catalytic Reactors](../FLD-RE-02/)), … (Separation Processes and Unit Operations), …`
- FLD-SE-01 §A: ``Distillation sits in `DOM-SE` but depends directly on `FLD-TF-03` (phase equilibria), `FLD-TF-02`…`` → `Distillation sits in Separation Processes and Unit Operations but depends directly on [Thermodynamics and Statistical Mechanics](../FLD-TF-03/) (phase equilibria), [Heat and Mass Transfer](../FLD-TF-02/)…`
- FLD-BI-01 §C: `` `TOP-BI-01` oxygen transfer and kLa, `TOP-BI-02` scale-up/scale-down…`` → `[Oxygen transfer and kLa in bioreactors](../../topics/TOP-BI-01/) oxygen transfer and kLa, [Bioreactor scale-up and scale-down](../../topics/TOP-BI-02/) scale-up/scale-down…`
- FLD-EN-01 §A: ``HER/ORR/OER (`SUB-EN-01-01`), PEM/fuel cells (`SUB-EN-01-02`)…`` → `[HER/ORR/OER](../../subfields/SUB-EN-01-01/), [PEM/fuel cells](../../subfields/SUB-EN-01-02/)…`

## Before / after ID counts (67 documents)

Counted as prose-visible IDs **excluding** bracketed citation markers `[CLM-*]`/`[SRC-*]`/`[QST-*]` and Markdown link targets `](...)` (link URLs legitimately contain IDs):

| Scope | Before | After | Change |
| --- | ---: | ---: | ---: |
| §A (Overview and scope) | 635 | **49** | −586 (−92.3%) |
| §C (Subfields and research topics) | 964 | **738** | −226 (−23.4%) |
| All sections (§A–§I + preamble) | 3,402 | **2,590** | −812 (−23.9%) |

Retained IDs are deliberate traceability exceptions:
- **§A (49):** 48 FLD + 1 QST — overwhelmingly shorthand/compound forms that cannot be safely expanded without altering meaning (`FLD-MA-*`, `FLD-MA-03/05`, `FLD-RE-02/07`, `FLD-BI-01/02`), plus one backticked `QST-EN-26` whose human name is a full question sentence.
- **§C (738):** 301 SUB + 377 QST + 56 TOP + 4 FLD — table traceability keys (`SUB-*` ID column), question IDs (statements are long specialist sentences, not short names), and explicit Markdown link labels kept intact to preserve original links.
- **§§B, D–I:** untouched by design; they retain IDs in evidence/claim/source/literature references for traceability.

## Scientific integrity review

- Grounded names were taken strictly from `Site/src/data`; no new explanatory content authored, no claim wording, equation, assumption, boundary, status or relationship changed.
- All 67 frontmatter blocks match `fields.json` (`id`, `title`, `domain`), and all 67 documents retain `## A.`–`## I.` in original order.
- Baseline snapshot of `Site/dist/fields/*/index.html` taken **before** edits vs rebuilt output: all **67 pages** have identical A–I `<h2>` headings and identical `CLM-*` claim ID sets (0 differences).
- Static internal links checked across the rebuilt site: **164,943 links, 0 broken** (`Scripts/validate_navigation_integrity.py`), confirming every new `[Name](route)` link resolves.
- All 67 built field pages contain "Start here", "Print / save field summary", and `#explore-records`; `#field-document` precedes `#explore-records` in output; "Start here" occurs once per page (no duplication).

## Desktop / mobile UX results

Playwright on the local production build of `Site/dist`, six fields (`FLD-RE-01`, `FLD-BI-01`, `FLD-SE-01`, `FLD-TF-01`, `FLD-EM-01`, `FLD-PI-08`):

**Desktop 1280×900** — H1 at y=124 px; §A at y=386–415 px; first two §A paragraphs end at y=713–866 px (both inside one 900 px viewport after the heading). Before: §A at y=1,477 px. Record disclosure starts at y=5,676–9,258 px, collapsed by default; 0 console errors; no horizontal overflow; shortlist and print/save controls present; all four anchors (`#field-document`, `#explore-records`, `#educational-connections-heading`, `#open-questions`) resolve.

**Mobile 390×844** — H1 at y=354–401 px (header/nav chrome), §A at y=627–797 px (before: 2,547 px); first §A paragraph ends by y=920–1,287 px (within ~1 viewport after H1 for 5 of 6 fields; FLD-EM-01's opening paragraph is longer), second paragraph ends by y=1,202–1,594 px (~1.5–2 viewports) — no artificial truncation of scientific orientation. `scrollWidth=375 ≤ 390` (no horizontal overflow) for all six.

**Disclosure controls (FLD-RE-01):** clicking `#explore-records` summary opens it (`open=true`, 5 subfield links visible); clicking the educational explanations summary opens it (`open=true`, 5 educational links visible); direct `#explore-records` anchor resolves to the `<details>` element. 0 console errors.

## Build, validator and regression results

| Check | Result |
| --- | --- |
| `npm.cmd run build` (incl. `prebuild` payload guard: 57 files) | **PASS** — 3,022 pages built in 26.60 s; Astro emitted `glob-loader` duplicate frontmatter-id warnings (pre-existing content-collection behavior; frontmatter untouched) |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 164,943 static internal links, 0 broken; 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed |
| `python Scripts/validate_website.py` | **1 expected checksum error** — `Derived website files changed: Site/src/data/meta.json, Site/src/content/fields/FLD-*.md (67 files)`. F-10 necessarily changes the 67 derived field documents guarded by `website-data-manifest.json`; `meta.json` mismatch is pre-existing (Windows CRLF checkout vs manifest SHA-256, documented in I137). All other checks passed (67 field pages, 101 faculty, 22 trends, 248 topics, 66 methods, 218 publications, 0 broken links, "Start here" assertion satisfied). The validator-rewritten `Reports/WEBSITE_VALIDATION_REPORT.md` was restored byte-for-byte to committed content; no check was weakened. |
| I137 regression `/questions/?field=FLD-RE-01` | **PASS** — `3 of 406 questions shown`, 3 visible, 0 console errors |
| Unrelated page console errors | 0 across sampled field, taxonomy, faculty, compare, search, explore, evidence, guides and question pages |

## Remaining limitations

- `Site/src/content/fields/` is **gitignored**; the F-10 prose edits exist only in the working tree and would be lost if those generated/authored Markdown files are regenerated from an upstream source (updating the generator is outside this iteration's authorized scope).
- `website-data-manifest.json` checksums were not updated (outside scope), so `validate_website.py` reports the expected derived-file checksum mismatches.
- Retained IDs listed above (shorthand ranges, table keys, question IDs, citations) still show codes by design for traceability; F-10 did not touch §§B, D–I.
- On mobile, header/nav chrome still places H1 at y≈354–401 px, so the second long §A paragraph may require ~1.5–2 screens; no educational text was cut to force a shorter viewport.
- Local build verified; no deployment to GitHub Pages performed.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications (2):
  - `M Site/src/pages/fields/[id].astro` — F-02 (20 insertions, 24 deletions).
  - `M Site/src/pages/questions/index.astro` — **I137 preserved** (10 insertions, 10 deletions).
  - `Reports/WEBSITE_VALIDATION_REPORT.md` is clean/restored.
- Untracked paths: **328** = 318 pre-existing + 8 Iteration 136 + 1 Iteration 137 + 1 Iteration 138 report (`Reports/ITERATION_138_FIELD_PAGE_REORGANIZATION/README.md`). `git status --porcelain -uall` shows 330 total lines (2 modified + 328 untracked).
- No `git clean`, `git reset`, `git restore`, force operations or history rewriting used; local validation HTTP server stopped and temporary helper scripts removed.

**Stop condition:** F-02 and F-10 implemented and validated. Await explicit owner approval before commit, push, deployment or I139.
