# 03 — Field Comparison & Direction Selection Audit

Evidence: live `/explore/` (with `FLD-SE-01` selection), `/compare/?ids=FLD-RE-01,FLD-BI-01`, `/questions/?field=FLD-RE-01`, `/questions/QST-RE-02/`, `/topics/TOP-RE-01/`, `/guides/` (C-1…C-8, LP-1…LP-6, WE-1…WE-7), plus `Site/src/scripts/compare.ts`, `Site/src/pages/questions/index.astro`, `Site/src/pages/explore/index.astro`.

## 1. Explore: what it actually does

Live test: choose "Fields" → `Distillation (FLD-SE-01)` → "Start exploring →" (`/explore/?path=FLD-SE-01`). The page renders grouped steps with honest "why linked" captions: 5 subfields, 3 topics, 4 registered methods, 2 technologies, 1 document-named technology ("no registered employs_technology relation in this release"), 1 industrial process, 9 related fields, 4 faculty, with "Open canonical page →" and "← Back one step".

- **Strength:** No new relations invented; every step explains its evidence basis. The staged `<select>` picker avoids dumping ~1,000 options in the visible control (74 options total in HTML; option groups hidden except the chosen type).
- **Weakness:** Captions are written for an evidence auditor ("Registered in the other field's cross-references as a related field", "Tier PRIMARY; confidence Medium"), not for a student deciding between directions. `DOM-*` / `FLD-*` IDs are displayed beside names.
- **Direction-selection value:** Good for following existing links; weak for *reasoning* about which of two fields fits better.

## 2. Compare: realistic field comparison (Reactor Design and Analysis vs Biochemical Engineering and Bioreactors)

Live `/compare/?ids=FLD-RE-01,FLD-BI-01` renders 13 rows from `Site/src/scripts/compare.ts` lines 540–557:

| Dimension | What is shown | Educational usefulness |
| --- | --- | --- |
| Place in collection | Research field badge, domain name, "A field is a documented area…" | Low value; repeats type boilerplate in each column |
| What it covers | §A excerpt (~2 sentences) + short scope with `FLD-*` IDs + "cell-kind" label | **High value** — best scientific comparison content |
| Documentation or question status | `Documentation complete` + "not more important" | Low student value; internal coverage status |
| Methods | Registered methods with truncated definitions | **High value**, but truncated mid-sentence and ID-heavy |
| Technologies | Shared `fluidized/spouted bed` appears in both; BI-01 also has heat exchanger and microfluidic chip | Overlap visible only by eye; not called out |
| Research topics / questions | 2 vs 5 topics, 3 vs 7+ questions with status badges | **High value** for direction selection |
| Applications / where it appears | Both list `pharmaceutical manufacturing` + §F excerpt | Shared application not highlighted as overlap |
| Connected researchers | 2 links (1 secondary, 1 occasional) vs 7 links (2 primary, 4 secondary, 1 occasional) | Useful signal, but tiers and "not supervision" caveat dominate |
| Evidence / Sources / Related fields / Trends / Limitations | Claim counts, source titles, related field names, §G limitation excerpt | Useful as verification support; dense and register-driven |

**Scientific meaningfulness:** Differences *are* present in meaningful terms (§A object of study: reactor as physical system vs living-cell bioreactor with sterility/oxygen transfer; §F applications; §G limitations: RTD non-uniqueness vs oxygen-solubility ceiling and scale-up criteria conflict). Overlap is present in registered data (`reactor experimentation`, `fluidized/spouted bed`, `heat exchanger`, `pharmaceutical manufacturing`, `Process Control and Dynamics` as related field).

**What is missing:** No synthesized prose answering "How do these two differ, and where do they overlap?" The table is a record-by-record matrix where each cell is tagged with provenance (`Opening of the field document (§A), excerpt`, `From §F of the field document`, `Registered — method relations`), `FLD-*` IDs repeat in headers and mobile cell headings, and identical cells are deduplicated with "+N matching cell(s)" reference notation. A student must do the reasoning unaided.

**Comparison of methods (existing Guides) is stronger than comparison of fields:** C-1…C-8 explicitly state criteria and refuse invalid rankings (e.g. C-4 "stages, not substitutes", C-7 "by phase pair and driving force, not by ranking"). This is the model for honest scientific comparison; field Compare lacks the equivalent short synthesis.

## 3. Direction selection: Question Explorer failure (P0)

Reproducible test:
1. Open `/fields/FLD-RE-01/`, click "Research Question Explorer →" → `/questions/?field=FLD-RE-01`.
2. Playwright console: `Unexpected identifier 'as'` (1 error, 0 warnings).
3. `Site/dist/questions/index.html` line 3 contains raw TypeScript: `const q = document.getElementById('q') as HTMLInputElement;` inside `<script>(function(){const fieldIndex = …})();</script>`, sourced from `Site/src/pages/questions/index.astro` line 145 (`<script define:vars={{ fieldIndex }}>`).
4. Result: `#field` has 1 option (`""`), `#count` is empty, all **406** `.question-item` cards are visible, document height **58,794 px**. The 3 questions actually registered for FLD-RE-01 are effectively unfindable via the promoted link.

This is a **repair of a broken existing capability**, not a missing feature. The source script already implements `restore()` (lines 194–202), `apply()` (170–186) and `syncUrl()` (187–193); the deployed inline script never executes.

Other index pages (`taxonomy`, `faculty`, `trends`, `evidence`, `explore`, `compare`, `search`) produced **0 console errors**; faculty URL filtering was verified live (`?field=FLD-SE-01` → 4 visible cards). The defect is isolated to `questions/index.astro`.

## 4. Is the direction-selection content sufficient?

- **Sufficient in structure:** 67 fields → 248 topics → 406 questions, each tied to 1–3 sources and a parent field with methods, technologies and researchers. A student can narrow "I like separation" → Distillation → "Intensified and thermally coupled column configurations" → 3 questions on dividing-wall columns → relevant methods (CFD, pinch analysis, TEA).
- **Weak in educational framing:**
  - Question wording is specialist-level and assumes prior coursework; no "why this matters" or "what a master's project might look like" text exists.
  - `Open` (244) and `Partly addressed` (162) describe **how far this collection documents an answer**, not whether the scientific problem is unsolved. This is disclosed, but repeated disclaimers compete with the actual questions.
  - 0 of 406 questions have a direct researcher link; only 5 faculty–topic mappings exist across 101 faculty and 248 topics (`Site/src/data/faculty_topics.json`). Direction → professor cannot be made at question level without new evidence curation.
  - Several questions rest on a single textbook/chapter source (e.g. QST-RE-02: 1 S3 chapter, 0 claims on its topic), so "Open" can reflect a documentation gap rather than a research frontier.

## 5. Diagnosis and action scope

- **Existing capabilities sufficient but poorly presented:** Compare (needs a 2–3 line difference/overlap synthesis at the top, fewer IDs/cell-kind tags), Explore (plain-language link captions), Research Question Explorer (broken filter repair + honest inline status framing).
- **Substantive content gaps:** plain-language framing of why each question matters; question-/topic-level faculty evidence (5 mappings). These are **evidence/curation gaps**, not UI gaps.
- **No recommendation engine required.** A reasoned choice is achievable through the existing field → topic → question → Compare → faculty chain once the P0 filter is repaired and the presentation is simplified.
