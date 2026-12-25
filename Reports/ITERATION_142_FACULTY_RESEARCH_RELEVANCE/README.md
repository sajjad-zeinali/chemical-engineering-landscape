# Iteration 142 — Faculty Research Relevance (F-04)

**Status:** **F-04 COMPLETE** — evidence-grounded, student-friendly relevance summaries implemented without new relationships, tiers, scores or supervision claims.
**Baseline:** `HEAD = b5ae9a1`, `CONTENT-RELEASE-1.12`; I137, I138, I140 and I141 preserved. No commit, push, publish or deploy.

## Initial Git state

- `HEAD`: `b5ae9a1`; 337 `git status --porcelain -uall` lines = 6 modified (`Scripts/build_website_data.py` I140, `BaseLayout.astro` I141, `fields/[id].astro` I138, `index.astro` I141, `questions/index.astro` I137, `taxonomy/index.astro` I141) + 331 untracked (318 pre-existing + 13 iteration reports).
- No `.env*`, credentials or secrets inspected.

## Data and architecture findings

Canonical sources (all checksum-verified release-derived data; none modified):
- `Site/src/data/faculty.json` — 101 faculty, 488 field mappings (`primary_fields`, `secondary_fields`, `occasional_fields`) with `signals` (publication-title hits, core/declared-area flags, evidence rows), `rationale`, `evidence` (`PUB-*` IDs), `evidence_strength`, `confidence`/`display_confidence`, `attribution_status`.
- `Site/src/data/links.json` — canonical 488 faculty–field link table.
- `Site/src/data/pubs.json` (218 publications: title, year, journal, `authorship_status`, DOI), `publinks.json` (234 active/co-author links), `faculty_topics.json` (only 5 governed faculty–topic mappings across 101 faculty / 248 topics).
- `Site/src/lib/publicLabels.ts` — canonical tier labels (`PRIMARY` → "Primary research connection", `SECONDARY` → "Secondary research connection", `OCCASIONAL` → "Occasional research connection"), evidence-strength labels and authorship status labels.
- `Methodology` `#faculty-tiers` documents tier semantics: primary = recorded publication-title match (usually with area corroboration; some rest on a single title hit); secondary = distinct supporting declared/core-area line; occasional = declared or limited evidence. Confidence is a separate axis, capped where a primary rests on one title hit.

**Evidence sufficiency:** 90 of 101 faculty have at least one tier mapping with a linked publication record (70 with `AUTHORSHIP_VERIFIED`, 20 with qualified authorship); 11 have no publication evidence at all. Topic-level faculty mappings (5) are too sparse for general topic summaries, so representative **publication titles** plus **field names** are the grounded specificity source. Every displayed summary uses existing structured relationships and evidence only; the existing three-tier system was reused, not extended.

## Exact files changed

1. `Site/src/pages/faculty/[id].astro` (78 lines) — "Research relevance at a glance" summary panel derived from recorded mappings, signals and representative publication.
2. `Site/src/pages/faculty/index.astro` (37 lines) — matched-field relevance line on filtered researcher cards.
3. `Reports/ITERATION_142_FACULTY_RESEARCH_RELEVANCE/README.md` — this report.

No changes to canonical data, publication records, tiers, rankings, institutional scope, field/question/comparison templates, navigation or Builder logic.

## Presentation changes and examples

**Profile (`faculty/[id].astro`):** H1 and rank/department remain prominent; directly beneath, a compact `Research relevance at a glance` panel states:
- the **existing** `tierLabel()` for the strongest publication-backed mapping, naming **only the fields actually grounded by that representative publication** (max 2, human-readable names);
- a plain-language evidence basis from recorded `signals` and `rationale` (e.g. "based on 1 recorded publication-title match, with area corroboration");
- one linked representative publication with year plus a concise explanation of why it supports the connection (title-based match with bibliographic authorship check, explicit authorship qualification, or recorded supporting evidence);
- an explicit caveat that this does not indicate current projects, supervision availability or endorsement.

For the 11 faculty without publication evidence, the panel states the strongest declared-tier connection and: *"No publication is recorded as direct evidence for this connection in this collection; it rests on declared or corroborating area sources. This is a coverage fact, not evidence of no research interest."*

**Filtered listing (`faculty/index.astro`):** when a field filter is active, each visible card shows the recorded tier for that specific field plus one linked publication title (or "No linked publication as direct evidence"); unfiltered view unchanged.

**Before:** global tier counts (`3 primary · 0 secondary · 2 occasional`) and first three fields in stored order, no plain-language relevance statement on cards; profile opened with ID badges, four count tiles and four dense evidence-policy paragraphs before mapping tables.
**After (representative examples):**

| Case | Rendered summary (excerpt) | Underlying evidence |
| --- | --- | --- |
| SUT-018 Farhad Khorasheh | *Primary research connection to Porous and Framework Materials and Adsorption and Swing Processes — based on 1 recorded publication-title match, with area corroboration. Representative supporting publication: Equilibrium and Kinetic Insights into… CO2, CH4, and N2 Adsorption on Cation-Exchanged X and Y Faujasite Zeolites (2023).* | `PRIMARY` mappings FLD-MA-04 / FLD-SE-04, `DIRECT_PRIMARY`, `PUB-0111` (`AUTHORSHIP_VERIFIED`), 1 title hit + core/declared corroboration |
| AUT-005 Ali Kargari | *Primary research connection to Molecular and Multiscale Simulation Engineering and Adsorption and Swing Processes — based on 2 recorded publication-title matches, with area corroboration.* Representative pub: *CO2/N2/CH4 adsorption on pseudo-boehmite… DFT simulation (2026).* | 2 title hits, `PUB-0149` grounded in both fields |
| UT-031 Omid Tavakoli | *Primary research connection to AI-Driven Chemical Engineering and Renewable Energy and Bioenergy — based on 1 recorded publication-title match…* Representative pub: *Species- and reactor-aware machine learning… microalgal biomass productivity (2027).* | `PUB-0059` (`AUTHORSHIP_VERIFIED`, online-first year qualified on publication page) |
| SUT-001 Mohammad Jafar Abdekhodaie | *Secondary research connection to Pharmaceutical Engineering and Drug Delivery and Biomedical Engineering, Biomaterials and Tissue Engineering — with area corroboration. No publication is recorded as direct evidence… coverage fact, not evidence of no research interest.* | `SECONDARY` declared/core area, 0 linked publications |
| Filtered `/faculty/?field=FLD-SE-01` | e.g. *Primary research connection · 3D-CFD simulation of hollow fiber direct contact membrane distillation module* | Recorded Distillation tier + mapped publication title |

## Evidence and tier semantics

- Reused only the canonical three tiers; no numerical scores, stars, rankings, competitive labels or new tiering methodology.
- Direct documented relationship (publication-title match, `DIRECT_PRIMARY`) is shown as `Primary research connection`; declared/core-area corroboration as `Secondary research connection`; declaration/limited evidence as `Occasional research connection`.
- Representative publication attribution status is always qualified: verified authorship is explicitly "checked against a bibliographic record, not full text"; non-verified authorship uses the canonical `statusLabel()` wording and points to the publication record.
- Publication history is explicitly described as recorded research evidence, **not** supervision availability; 0 supervision/accepting-student claims across all 101 profiles (programmatic check).

## Cases where evidence was insufficient

- **11 faculty** with no linked publication evidence: no representative publication displayed; honest coverage note retained (e.g. SUT-001, UT-035, SUT-007, SUT-012, SUT-016, SUT-030).
- **20 faculty** with publication-backed mappings whose authorship is qualified: representative publication shown with explicit authorship qualification rather than treated as verified.
- No faculty interests were inferred from department, reputation or unpublished sources; no canonical content amendment or new governance decision was required.

## Validation results

| Check | Result |
| --- | --- |
| `npm.cmd run build` (incl. 57-file payload guard) | **PASS** — 3,022 pages |
| All 101 faculty profiles (static audit) | **PASS** — 101/101 have summary panel; 90 representative publication links all grounded in that faculty's mapping evidence; 11 honest coverage notes; 0 invalid pub IDs; 0 supervision claims |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 131,802 static internal links, 0 broken; 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed |
| `python Scripts/validate_website.py` | **1 pre-existing error**: `Derived website files changed: Site/src/data/meta.json` (Windows CRLF checkout vs builder-generated manifest, documented I137–I141). All other checks passed: 101 faculty, 67 field pages, 131,828 links, 0 broken. Validator-rewritten report restored to committed bytes. |
| I137 Question Explorer | **PASS** — `/questions/?field=FLD-RE-01` → `3 of 406`, 0 console errors |
| I138/I140 field content + F-10 | **PASS** — FLD-RE-01 `#field-document` before `#explore-records`, human-readable F-10 prose intact (no Builder run in I142, so generated docs unchanged) |
| I141 navigation/Home/Footer/Taxonomy | **PASS** — Guides in header, labelled Shortlist & Compare, 4 footer groups, comparison Home card |
| Browser (desktop 1280 px, mobile 390 px) | **PASS** — profile summary and representative `PUB-0111` link resolve to publication page naming Khorasheh; field-filtered index shows 4 Distillation cards with tier + publication evidence; `scrollWidth=375 ≤ 390` on faculty/profile/home/taxonomy; 0 console errors |

## Remaining limitations

- Summaries are only as specific as recorded publication titles and field names; with just 5 governed faculty–topic mappings, topic-level research descriptions are not available at scale.
- 106 of 147 primary links rest on a single publication-title hit; the summary's signal count and cited methodology make this visible, but students should still inspect the evidence tables.
- Internal Persian rank/triage notes on 7 AUT profiles and publication pages remain (F-05 scope, not authorized here).
- Local build verified; no deployment to GitHub Pages.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications (8): `Scripts/build_website_data.py` (I140), `Site/src/layouts/BaseLayout.astro` (I141), `Site/src/pages/faculty/[id].astro` (I142), `Site/src/pages/faculty/index.astro` (I142), `Site/src/pages/fields/[id].astro` (I138), `Site/src/pages/index.astro` (I141), `Site/src/pages/questions/index.astro` (I137), `Site/src/pages/taxonomy/index.astro` (I141). `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` clean/restored.
- Untracked paths: **332** = 318 pre-existing + 14 iteration reports (I136–I142). `git status --porcelain -uall` shows 340 lines (8 modified + 332 untracked).
- No `git clean`, `git reset`, `git restore`, force operations or history rewriting used; local validation HTTP server stopped and temporary helper removed.

**Stop condition:** F-04 implemented and validated. Await explicit approval before commit, push, deployment or any subsequent iteration (F-05 not started).
