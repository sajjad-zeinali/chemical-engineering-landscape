# Iteration 143 — Public Provenance & Metadata Hygiene (F-05)

**Status:** **F-05 COMPLETE** — accidental Persian/internal workflow leakage and stale release references removed from public HTML; scientific evidence and provenance preserved. No commit, push, publish or deploy.

## Initial Git state

- `HEAD`: `b5ae9a1`; 340 `git status --porcelain -uall` lines = 8 modified tracked (I137–I142) + 332 untracked (318 pre-existing + 14 iteration reports I136–I142).
- `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` clean at `HEAD`.

## Audit search scope and coverage

- **Templates/components:** all files under `Site/src/pages/` and `Site/src/components/`, plus `Site/src/lib/publicLabels.ts`.
- **Generated public HTML:** all **3,022** `Site/dist/**/index.html` pages scanned for Persian Unicode (`U+0600–U+06FF`, including Arabic comma/semicolon) and specific internal/stale strings; representative pages from Home, Fields, Questions, Faculty profiles/listing, Publications, Compare, Evidence, Datasets, Guides, Taxonomy and shared header/footer inspected in Playwright.
- **Derived JSON/CSV:** `Site/src/data/*.json`, `Site/public/downloads/*`.
- **Canonical release:** `Data/Releases/CONTENT-RELEASE-1.12/` (read-only, hashed 127 files before/after).
- **Internal reports/governance:** `Reports/**`, `CONTRIBUTING.md`, `DATA_AND_WEBSITE_ARCHITECTURE.md`, `RESEARCH_METHODOLOGY.md`, `Scripts/**` — left intact.

### Findings classification

| Class | Finding | Extent | Action |
| --- | --- | --- | --- |
| **Remove** | Persian workflow notes embedded in derived `faculty.json.rank` (e.g. `Professor (تأییدشده توسط فهرست رسمی)؛ ریاست دانشکده نامشخص…`) | 7 AUT faculty profiles + listing cards (348 Persian chars) | Builder presentation sanitisation of derived `files["faculty"]` rank; English academic rank retained |
| **Remove** | Persian triage labels (`اصلی:`, `اعلامی:`, `عملی:`, `تحول:`, `نکته:`, `[Confirmed]`, `[Supported]`, Persian-only topic notes) in derived `pubs.json.research_topic_source` | 212 of 218 publication pages + publication download payloads (13,060 Persian chars) | Builder presentation sanitisation keeps only grounded English topic phrases; template hides row when empty and drops "(source wording, reproduced untranslated)" |
| **Remove** | Stale `CONTENT-RELEASE-1.11` in Guides index footer note | 1 page | Updated to `meta.release_id` (`CONTENT-RELEASE-1.12`) |
| **Rewrite** | `Audit detail (recorded notes)` disclosure summary | 488 faculty mapping rows | Renamed `Evidence signals and basis` (content unchanged) |
| **Rewrite** | `Educational Layer 1.2 public package v1.2.0`, "transferred from the audited Educational-Layer-1.2 under the public integration contract…" | 66 method/technology pages, 23 guide pages, 1 guides index | Plain attribution "Educational Layer 1.2" + release via `meta.release_id` |
| **Rewrite** | `Correction/clarification applied in this package` and literal `**` formatting artifacts in refused-comparison list | Guides index (4 + list) | Plainer wording; `**` stripped at render |
| **Retain** | `PHASE3-FREEZE-2026-12-12`, `CONTENT-RELEASE-1.12`, verification-depth disclosure ("922 of 1005 claims rest on registry metadata only"), claim statuses, DOI/authorship statuses, citation and source links, contradiction/gap register, `Q2`/`Rule 3` taxonomy notes, record IDs in tables | Site-wide | Necessary for evidence transparency; untouched |
| **Investigate** | Remaining Persian provenance text in **downloadable dataset exports** (`claims.csv/json`, `questions.csv/json`, `sources.csv`, `trends.csv/json`, `publications.bib`, `taxonomy.json`, `faculty-field-links.csv/json`) | 13 tracked download files | Not changed: downloads are explicit dataset exports for advanced/inspection use, and canonical source text must stay inspectable. Requires owner decision if full download sanitisation is desired. |

## Exact files changed

1. `Scripts/build_website_data.py` (127 lines total diff incl. I140) — added F-05 presentation-only hygiene in the existing derived-data stage after `_sanitise_fields`: `_f05_public_topic()` and rank stripping for `files["pubs"]` / `files["faculty"]`. Canonical release files untouched.
2. `Site/src/pages/publications/[id].astro` — row label "Research topics recorded in the source", conditional row, removed untranslated-wording note, updated Research context sentence.
3. `Site/src/pages/faculty/[id].astro` — "Evidence signals and basis" disclosure label (I142 summary preserved).
4. `Site/src/pages/guides/index.astro` — stale release fix, plain attribution, `**` cleanup, correction-note wording.
5. `Site/src/components/EducationalPanel.astro` and `Site/src/pages/guides/[slug].astro` — plain "Educational Layer 1.2" attribution.
6. **Builder-generated tracked download payloads** (not hand-edited): `Site/public/downloads/publications.csv`, `Site/public/downloads/publications.json` — regenerated from sanitised derived data so publication downloads match public HTML (0 Persian remaining).
7. `Reports/ITERATION_143_PUBLIC_PROVENANCE_HYGIENE/README.md` — this report.

## Before / after examples

| Page | Before | After |
| --- | --- | --- |
| `/faculty/AUT-020/` lede | `Professor (تأییدشده توسط فهرست رسمی)؛ ریاست دانشکده نامشخص (دو صفحه رسمی متناقض) · Chemical Engineering` | `Professor · Chemical Engineering` |
| `/faculty/SUT-018/` disclosure | `Audit detail (recorded notes)` | `Evidence signals and basis` |
| `/publications/PUB-0111/` metadata | `Research topic (as recorded in the source): اعلامی: سینتیک؛ کاتالیست ناهمگن… [Confirmed] — U-SUT-01… (source wording, reproduced untranslated)` | `Research topics recorded in the source: CO₂/CH₄/N₂ adsorption on faujasite + hydrothermal aging deactivation; adsorption equilibrium kinetic/deactivation modeling` |
| `/guides/` footer note | `Educational Layer 1.2 public package v1.2.0 … canonical data release … CONTENT-RELEASE-1.11` | `Educational Layer 1.2 … canonical data release … CONTENT-RELEASE-1.12` |
| `/methods/MTH-030/` attribution | `Educational Layer 1.2 public package v1.2.0.` | `Educational Layer 1.2.` |

## Provenance and evidence preservation checks

- Canonical release: **127 files hashed before/after, 0 differences**; builder checksum gate verified 125 manifest entries.
- All 218 publication pages retain DOI links, authorship statuses, `Authorship verification record ↗` links where recorded, BibTeX, source identifiers and research-context field links (e.g. PUB-0111 DOI `10.1021/acs.langmuir.3c01810` and Khorasheh link intact).
- Field/claim/source evidence links unchanged: 75 evidence links on FLD-RE-01, 66 on Evidence Explorer, 1 on QST-RE-02, 8 on AUT-020.
- Scientific caveats, verification-depth disclosure, contradictions and gaps untouched.

## Public-output leakage search results

| Search (3,022 `Site/dist/**/index.html` files) | Before F-05 | After F-05 |
| --- | ---: | ---: |
| Persian characters `U+0600–U+06FF` | 219 pages (7 faculty, 212 publications; 13,408 chars) | **0 pages** |
| `CONTENT-RELEASE-1.11` | 1 (Guides) | **0** |
| `source wording, reproduced untranslated` | 212 | **0** |
| `Audit detail (recorded notes)` | 488 | **0** |
| `Correction/clarification applied in this package` | 4 | **0** |
| `public package v` | 66 | **0** |
| `**` literal markers on Guides index | present | **0** |

Coverage statement: the site-wide absence claims above are supported by full enumeration of all 3,022 generated HTML pages with ripgrep plus representative browser inspection; downloadable dataset exports are a separate scope (see Investigate).

## Build and regression results

| Check | Result |
| --- | --- |
| `python Scripts/build_website_data.py` (twice) | **PASS** — 125 release files verified, 67 derived markdown, 3,019 search entries; 97 generated files (67 field docs + 29 data JSON + search-index.json) **byte-identical** across runs (F-10 deterministic and reproducible) |
| `npm.cmd run build` | **PASS** — 3,022 pages |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 131,802 static internal links, 0 broken; 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed |
| `python Scripts/validate_website.py` | **PASS on raw builder output** — 0 errors, 0 warnings (152/152 derived files verified). After restoring tracked `Site/src/data/meta.json` to `HEAD` bytes to preserve authorized scope, the only remaining error is the pre-existing Windows CRLF/manifest mismatch `Derived website files changed: Site/src/data/meta.json` (documented I137–I142). Validator-rewritten report restored to committed bytes. |
| I137 Question Explorer | **PASS** — `/questions/?field=FLD-RE-01` → `3 of 406` |
| I138/I140 field page + F-10 | **PASS** — `#field-document` before `#explore-records`, human-readable F-10 prose intact, no internal package jargon |
| I141 navigation/Home/Footer/Taxonomy | **PASS** — Guides in header, labelled Shortlist & Compare, 4 footer groups, compare Home card, `CONTENT-RELEASE-1.12` |
| I142 faculty relevance | **PASS** — AUT-020 clean English rank, "Research relevance at a glance" summary + publication link, "Evidence signals and basis" disclosure |
| Browser (12 representative desktop pages + 4 mobile 390 px pages) | **PASS** — 0 Persian/stale/internal-jargon strings in rendered body text, 0 horizontal overflow (`scrollWidth=375`), 0 console errors |

## Remaining limitations

- Downloadable dataset exports (`Site/public/downloads/claims.*`, `questions.*`, `sources.*`, `trends.*`, `publications.bib`, `faculty-field-links.*`, `taxonomy.json`) still contain original Persian/internal provenance strings by design (Investigate classification). Full download sanitisation would require an owner decision on provenance policy.
- Sanitised research-topic lines retain some punctuation artifacts from source triage notes (e.g. `; / (`), but are readable English and do not alter scientific claims.
- Running `build_website_data.py` on Windows updates tracked `Site/src/data/meta.json` (`generated` date + CRLF); it was restored to `HEAD` here, reproducing the pre-existing `validate_website.py` checksum mismatch when derived manifests reflect builder output.
- Local build verified; no deployment to GitHub Pages.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications (14): the 8 from I137–I142 plus `Scripts/build_website_data.py` (F-05 addition), `Site/src/components/EducationalPanel.astro`, `Site/src/pages/guides/index.astro`, `Site/src/pages/guides/[slug].astro`, `Site/src/pages/publications/[id].astro`, and builder-regenerated `Site/public/downloads/publications.csv` / `publications.json`. `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` clean/restored.
- Untracked paths: **333** = 318 pre-existing + 15 iteration reports (I136–I143). `git status --porcelain -uall` shows 347 lines (14 modified + 333 untracked).
- No `git clean`, `git reset`, `git restore`, force operations or history rewriting used; local validation HTTP server stopped and temporary helper files removed.

**Stop condition:** F-05 implemented and validated. Await explicit approval before commit, push, deployment or F-06; owner decision requested on the Investigate item (download-export provenance sanitisation).
