# 01 — Real User Journey Audit

Evidence base: live site at `b5ae9a1` / `CONTENT-RELEASE-1.12`, inspected with HTTP retrieval and Playwright (desktop 1280×900, mobile 390×844), cross-checked against `Site/src`. Paths use the deployed `/chemical-engineering-landscape/` prefix; shortened below to `/...`.

## Scenario 1 — Exploration (little prior knowledge; wants an overview)

**Shortest path:** `/` → "Browse research fields →" → `/taxonomy/` → domain card, e.g. `/domains/DOM-SE/` → field, e.g. `/fields/FLD-SE-01/`.

**What works:** Home explicitly states the purpose ("written for students… no prior knowledge of this site is assumed"), offers four task cards, and lists all nine domains with three example fields each. `/taxonomy/` explains the domain/field/subfield hierarchy and gives a one-line scope for each of 67 fields.

**Observed friction:**
- `/taxonomy/` renders 9,298 px and 17,362 characters of main text, prefixed by a long "How this hierarchy works — and what it does not claim" note about `COMPLETE`/`PARTIAL`, registered method counts, and `DOM-*` IDs. The word "domain" is introduced together with database coverage caveats before any plain-language orientation to chemical engineering.
- Domain cards on `/` show `01 · DOM-TF`, `02 · DOM-RE`, etc.; `/taxonomy/` jump list shows `(DOM-TF)` etc. These identifiers carry no meaning for a beginner.
- Home task card `04 · Evidence — Inspect, verify and export evidence` has the same visual weight as "Discover a research field", steering an ordinary undergraduate toward internal verification before understanding.
- Guides (the educational layer's entry point: worked examples, comparisons, pathways) is not in the primary nav (`Site/src/layouts/BaseLayout.astro` lines 18–29); it appears only in the 19-link footer and in a home panel after the task cards.

**Verdict:** Task completable, but weak first-10-second orientation. **Presentation / IA problem**, not a missing feature.

## Scenario 2 — Understanding (opens a field; wants problems, applications, questions, methods, real research)

**Shortest path:** `/taxonomy/` → `/fields/FLD-RE-01/` → "New to this field? Start with the document below" (`#field-document`) → §A–§I → "Open research questions (3)" → method or faculty links.

**What works:** §A Overview and scope is genuinely orienting ("connects reaction kinetics, transport and flow patterns to the performance of a vessel…"), §B gives foundations with assumptions, §C subfields/topics, §D methods, §E technologies, §F industrial applications, §G open problems vs known limitations, §H recent developments, §I learning pathway. All 67 field documents share this A–I structure.

**Observed friction:**
- The "Start here" panel (`Site/src/pages/fields/[id].astro` lines 163–167) sends the reader to `#field-document`, but places a 1,213 px "Explore this field's records" panel and a 401 px "Educational explanations connected to this field" panel *before* the document. On FLD-RE-01 desktop, §A starts at y = 1,477 px; at 390 px mobile width, §A starts at y = 2,547 px (about three screens), with the H1 at y = 354 px and total page height 15,613 px.
- Before the narrative, the student sees "Domains: … Documentation complete", "5 registered", "registered · promoted · with caveats", `MTH-030`, `FLD-RE-02/FLD-TF-04`, and "Also named in §D of the document (mentions, not registered relations)".
- §A–§I itself contains a median 148 record-ID mentions per field (61 of 67 fields ≥100; FLD-PI-08 has 331), so plain-language reading is repeatedly interrupted by `FLD-*`, `CLM-*`, `SRC-*`, `QST-*` codes.
- "Print / save field summary" prints the entire ~9,000 px page, not a summary.

**Verdict:** Task completable and content-rich, but the educational narrative is **misplaced and over-annotated**. **Reordering / simplification problem**, not insufficient content.

## Scenario 3 — Comparison (uncertain between two fields; wants differences and overlaps)

**Shortest path:** `/fields/FLD-RE-01/` → "Add to shortlist" → `/fields/FLD-BI-01/` → "Add to shortlist" → `/compare/` (or a shared `/compare/?ids=FLD-RE-01,FLD-BI-01`). Alternatively `/explore/` → "Related fields" / "Start from a problem you care about".

**What works:** Shortlist persists locally (max 6), shareable via `?ids=`, and Compare renders 13 substantive rows: place, §A scope excerpt, status, methods, technologies, topics, questions, §F applications excerpt, connected researchers, evidence, sources, related fields, trend signals, limitations. It explicitly avoids rankings and states that missing values are coverage facts.

**Observed friction:**
- There is no plain-language synthesis of *how the two fields differ* or *what they share*. Shared registered records (e.g. `reactor experimentation`, `fluidized/spouted bed`, `pharmaceutical manufacturing` in the RE-01 vs BI-01 comparison) appear in parallel cells without being highlighted as overlap.
- Every cell carries record type badges, `FLD-*` IDs, "cell-kind" provenance labels ("Opening of the field document (§A), excerpt…", "From §F of the field document"), and evidence-status explanations. The table answers "what is recorded" more readily than "which direction fits my interests".
- Requires a two-page shortlist setup before any comparison; there is no direct field-to-field comparison link (this is a presentation choice, not necessarily a needed feature).

**Verdict:** Capable but under-explained. **Presentation problem**, with minor content synthesis opportunity from already-registered data.

## Scenario 4 — Direction selection (broad interest → plausible specific research direction)

**Shortest path:** `/fields/FLD-RE-01/` → "Research Question Explorer →" (`/questions/?field=FLD-RE-01`) → question page, e.g. `/questions/QST-RE-02/` → topic `/topics/TOP-RE-01/` or parent field → faculty link.

**What breaks (P0):** `/questions/?field=FLD-RE-01` does **not filter**. Playwright reports `Unexpected identifier 'as'`; `Site/dist/questions/index.html` contains untranspiled TypeScript (`const q = document.getElementById('q') as HTMLInputElement;`) inside the inline `<script define:vars={{ fieldIndex }}>` from `Site/src/pages/questions/index.astro` line 145. All 406 questions are displayed (`#field` has one empty option; page height 58,794 px). The student cannot isolate the 3 questions registered for Reactor Design and Analysis without manually scanning ~400 specialist questions.

**Additional friction even after repair:**
- A "Registered question" is wording recorded against a topic, not a validated research gap (`Open` = 244, `Partly addressed` = 162 = documentation status). The explorer states this in a four-bullet legend, and question pages repeat it, but the wording "Open" still reads like a thesis invitation.
- Question pages provide a contextual term gloss and 1–3 registered sources (often a textbook chapter; QST-RE-02 has 1 S3 chapter and 0 claims on its topic), not an explanation of why the question matters or what methods a student could use; methods shown are parent-field-level.
- **No researcher is linked to any individual question** in this release (0 of 406; only 5 faculty–topic mappings across 101 faculty and 248 topics). Question pages state this explicitly.

**Verdict:** **Fundamental failure of the core journey** caused by a broken existing filter (REPAIR), compounded by presentation of `Open` status. Not a missing-feature problem; no recommendation engine needed.

## Scenario 5 — Professor discovery (AUT, UT, SUT; credible research evidence)

**Shortest path:** `/fields/FLD-SE-01/` → "All researchers for this field →" (`/faculty/?field=FLD-SE-01`, 4 researchers) or collapsed "Researchers connected to this field" table → `/faculty/AUT-005/` → linked publication `/publications/PUB-.../`.

**What works:** Filtering by field, university, tier, confidence, attribution and publication coverage works live (Distillation returns UT-009, AUT-005, AUT-010, AUT-025). Faculty profiles tie each field mapping to a tier, confidence, "In plain terms" signal basis, linked publications with years and DOI status, and (for 5 researchers) topic-level supporting publications. Explicit disclaimers prevent inferring supervision, endorsement or institutional approval.

**Observed friction:**
- `/faculty/?field=FLD-SE-01` cards show *global* tier counts ("4 primary · 2 secondary · 2 occasional") and the first three field names in array order, not the tier or evidence for the *selected* field (Distillation). The student must open each profile to see why that professor matched.
- Profile pages (`Site/src/pages/faculty/[id].astro`) open with ID badges, four large tier-count tiles, and four dense "Scope and evidence notes" paragraphs (including confidence-capping policy), before the field tables. There is no 1–2 sentence plain-language statement of what the researcher's recorded work is about.
- 7 AUT rank strings contain unrendered Persian verification notes (e.g. `Professor (تأییدشده توسط فهرست رسمی)؛ ریاست دانشکده نامشخص…`); publication pages reproduce raw Persian triage notes. These appear in English student-facing UI.
- Evidence depth is limited and honestly disclosed: 101 faculty (UT 42, SUT 31, AUT 28), 218 sampled publications, 6 faculty with no linked publication, 106 of 147 primary links resting on one publication-title hit, 123 of 218 publications lacking a real DOI.

**Verdict:** Task completable with credible, well-qualified evidence, but **the relevance explanation is hidden behind audit tables**. Presentation/data-depth problem, not a missing page or rankings gap.

## Journey summary

| Scenario | Completable now? | Primary blocker type |
| --- | --- | --- |
| 1. Exploration | Yes | IA / terminology density |
| 2. Understanding | Yes | Page hierarchy / ID density |
| 3. Comparison | Yes, partially | Missing difference/overlap synthesis |
| 4. Direction selection | **No (filter broken)** | **P0 functional repair** + presentation of question status |
| 5. Professor discovery | Yes, partially | Relevance presentation + internal-note leakage |
