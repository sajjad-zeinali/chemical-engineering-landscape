# Iteration 141 — Student-First Navigation & Taxonomy Simplification (F-03 + F-12)

**Status:** **F-03 and F-12 COMPLETE.** No commit, push, publish or deploy.
**Baseline:** `HEAD = b5ae9a1`, `CONTENT-RELEASE-1.12`; I137, I138 and I140 preserved.

## Initial Git state

- `HEAD`: `b5ae9a1`; 333 `git status --porcelain -uall` lines = 3 modified (`Scripts/build_website_data.py` I140, `Site/src/pages/fields/[id].astro` I138, `Site/src/pages/questions/index.astro` I137) + 330 untracked (318 pre-existing + 8 I136 + 1 I137 + 1 I138 + 1 I139 + 1 I140).
- `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` were clean at `HEAD`.

## Exact files changed

1. `Site/src/layouts/BaseLayout.astro` — F-03 header, F-12 clustered footer (62 lines changed).
2. `Site/src/pages/index.astro` — F-03 Home task card 04 (10 lines changed).
3. `Site/src/pages/taxonomy/index.astro` — F-12 taxonomy presentation (23 lines changed).
4. `Reports/ITERATION_141_STUDENT_FIRST_NAVIGATION/README.md` — this report.

No changes to Builder logic, canonical content, taxonomy data, field/question/comparison/faculty templates, CSS, CI or dependencies.

## Before / after header navigation

**Before (10 links):** Overview · Explore · Fields · Researchers · Research questions · Trends · Institutions · Evidence · Search · About + shortlist chip labelled "Shortlist" (sr-only description).

**After (6 nav links + clearly labelled shortlist chip; 7 student tasks total):**
`Overview` · `Explore` · `Fields` · `Guides` · `Questions` · `Researchers` + `Shortlist & Compare 0` (existing shortlist chip, now with visible text and `aria-current="page"` on `/compare/`).

- **Guides** is directly accessible from the header on every page.
- **Shortlist & Compare** has a clear student-facing label; no duplicate compare link in `nav`.
- **Evidence**, **Institutions**, **Trends**, **About** and **Search** were removed from primary nav; Evidence, Datasets and Institutions remain in the footer and via contextual links (e.g. `/evidence/` from claim/status panels, `/datasets/` from home secondary line, `/institutions/` from footer).
- Active-navigation matching updated consistently: `Explore` matches `explore/`; `Fields` retains its broad match array (`taxonomy/`, `fields/`, `domains/`, `subfields/`, `topics/`, `methods/`, `technologies/`, `applications/`, `processes/`); `Guides`, `Questions`, `Researchers` (`faculty/`, `publications/`) match their routes; `Overview` and `Shortlist & Compare` match their exact base paths.

## Home task-card changes

`04 · Evidence — Inspect, verify and export evidence` (→ `/evidence/`) was **replaced** by an existing student destination, not a new page:

`04 · Compare — Compare research directions` (→ `/compare/`): *"Shortlist fields, topics or questions as you browse, then compare their scope, methods, applications and mapped researchers side by side. No rankings or recommendations."*

The four primary cards now read: 01 Discover a research field, 02 Find researchers in a field, 03 Identify research questions, 04 Compare research directions. Evidence access remains in the footer (`Evidence Explorer`, `Datasets & exports`, `Methodology`) and contextual links; the home "More about this collection" / "How to read this site" panels retain the evidence policy.

## Footer grouping (F-12)

Flat 19-link footer replaced by 4 compact clusters containing the other 12 original footer routes (the remaining 7 original routes are in the header; every original destination remains reachable, 0 footer duplicates):

| Group | Destinations |
| --- | --- |
| **Explore more** | Domains, Application areas, Industrial processes, Research trends, Search everything |
| **Methods & technologies** | Methods, Technologies |
| **Evidence & data** | Evidence Explorer, Institutional coverage, Datasets & exports, Methodology |
| **About** | About & limitations |

Clusters render as a responsive `auto-fit` grid via inline styles in `BaseLayout.astro` (no CSS file change). No full copy of the header navigation appears in the footer.

## Taxonomy presentation changes (F-12)

- Opening lede now states the hierarchy only (9 domains, 67 fields, 301 indicative subfields; domain/field relationship and what a field page explains); the `COMPLETE`/`PARTIAL` caveat was moved out of the lede.
- "Jump to a domain" moved above the methodology section and now shows domain names without `(DOM-*)` prefixes.
- The former always-open `How this hierarchy works — and what it does not claim` panel became a native `<details class="panel info">` disclosure titled **"About this taxonomy — methodology and coverage notes"**, containing all original caveats plus the relocated COMPLETE/PARTIAL explanation and the collection-counts note.
- Domain headings now put the human-readable name first with `DOM-*` secondary; repeated "These counts describe…" caveat removed from all 9 domain summaries (retained in the disclosure).
- All filters, field cards, badges, shortlist toggles, domain/field/subfield data and routes are unchanged.

## Desktop / mobile validation (Playwright, local production build)

**Desktop 1280×900:** header and 4 footer groups rendered identically on 9 representative pages (`/`, `/taxonomy/`, `/guides/`, `/questions/`, `/faculty/`, `/compare/`, `/evidence/`, `/institutions/`, `/datasets/`). `aria-current="page"` verified on the matching header item for each primary destination and on the Shortlist & Compare chip for `/compare/`; no spurious active states. Guides present in header on all pages; Evidence/Datasets/Institutions reachable via footer. 0 console errors; 0 horizontal overflow.
**Home:** 4 task cards verified (student tasks only; no `/evidence/` card).
**Taxonomy:** "Jump to a domain" appears immediately after the H1/lede, with the methodology disclosure collapsed by default directly after it; all 9 domain sections and 67 shortlist toggles present; native disclosure opens via keyboard/summary click and shows COMPLETE/PARTIAL, registered-method and three-university caveats.

**Mobile 390×844:** 5 pages (`/`, `/taxonomy/`, `/guides/`, `/compare/`, `/evidence/`) — `scrollWidth=375 ≤ 390` (no horizontal overflow); header height 190 px, H1 at y=228–257 px (improved from ~354 px before header simplification); shortlist chip and Guides visible; 4 footer groups render; 0 console errors.

## Build and regression results

| Check | Result |
| --- | --- |
| `npm.cmd run build` (incl. `prebuild` 57-file guard) | **PASS** — 3,022 pages generated |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 131,712 static internal links, 0 broken (fewer links than I140's 164,943 due to removed header/footer duplication across 3,022 pages); 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed |
| `python Scripts/validate_website.py` | **1 pre-existing error** when `Site/src/data/meta.json` is kept at `HEAD` bytes: `Derived website files changed: Site/src/data/meta.json` (Windows CRLF checkout vs builder-generated manifest, documented I137–I140). All other checks passed: 67 field pages, 101 faculty, 22 trends, 248 topics, 66 methods, 218 publications, 131,738 internal links, 0 broken, Evidence Explorer within size budget. Validator-rewritten report restored to committed bytes. |
| F-10 reproducibility (I140) | **PASS** — ran `python Scripts/build_website_data.py`; all 67 generated field Markdown files byte-identical to I140 baseline (0 diffs); canonical release gate verified 125 files |
| I137 Question Explorer | **PASS** — `/questions/?field=FLD-RE-01` → `3 of 406 questions shown`, 0 console errors |
| I138 field-page structure | **PASS** — FLD-RE-01 `#field-document` precedes `#explore-records`, §A at y=415 px, human-readable prose present |

## Remaining limitations

- `validate_website.py` retains the single pre-existing `meta.json` checksum mismatch when `meta.json` is kept at committed bytes; running `build_website_data.py` updates that tracked bootstrap file (restored here to preserve authorized scope).
- Header navigation removes Search, Trends, About and Evidence from primary chrome; they remain in the footer and contextual links, so no route is lost but those destinations require one more click from the header.
- Taxonomy `COMPLETE`/`PARTIAL` badges and field-card IDs remain in the hierarchy cards (data presentation unchanged); only the opening methodology narrative is now collapsed.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications (6): `Scripts/build_website_data.py` (I140), `Site/src/layouts/BaseLayout.astro` (I141), `Site/src/pages/fields/[id].astro` (I138), `Site/src/pages/index.astro` (I141), `Site/src/pages/questions/index.astro` (I137), `Site/src/pages/taxonomy/index.astro` (I141). `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` clean/restored.
- Untracked paths: **331** = 318 pre-existing + 8 I136 + 1 I137 + 1 I138 + 1 I139 + 1 I140 + 1 I141 report. `git status --porcelain -uall` shows 337 lines (6 modified + 331 untracked).
- No `git clean`, `git reset`, `git restore`, force operations or history rewriting used; local validation HTTP server stopped and temporary helper files removed.

**Stop condition:** F-03 and F-12 implemented and validated. Await explicit approval before commit, push, deployment or any subsequent iteration (F-04 not started).
