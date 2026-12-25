# 07 — Product-Level Verdict

Verdicts are evidence-based and qualitative by design; page count (~3,022), claim count (1,005) and relation count (893 registered field links) are not treated as educational success.

## Explicit answers to the ten product questions

1. **Can an ordinary undergraduate understand the major research areas using the current site?**
   **Partly.** All 9 domains and 67 fields have one-line scopes and a consistent A–I document with clear §A openings; all 67 have 3–10 registered research questions. But `/taxonomy/` (9,298 px) opens with hierarchy/ID/coverage caveats, home gives the Evidence Explorer equal prominence to field discovery, and field-page §A is buried below 1,200–1,600 px of record lists. The knowledge is present; the entry path is not student-first.

2. **Can they understand what research in those areas actually involves?**
   **Yes, once they reach the field document.** §A–§I cover foundations, subfields, methods with assumptions/limits, technologies, applications by maturity stratum, open problems vs established limitations, recent literature strata and a learning pathway. Educational Layer 1.2 adds 44 method/technology explanations, 8 illustrative worked examples, 8 scoped comparisons and 6 concept pathways. The barrier is placement, ID density (median 148 IDs per field document) and specialist wording in research questions — not lack of scientific explanation.

3. **Can they compare fields meaningfully?**
   **Partially.** Shortlist & Compare is substantive (13 rows including §A/§F excerpts, methods, topics, questions, researchers, evidence and limitations) and refuses rankings. But live `FLD-RE-01` vs `FLD-BI-01` shows no plain-language difference/overlap synthesis; shared records (`reactor experimentation`, `fluidized/spouted bed`, `pharmaceutical manufacturing`) are visible only by eye, amid IDs and cell-kind provenance tags.

4. **Can they narrow broad interests into plausible research directions?**
   **No — a P0 functional failure blocks this step.** The promoted "Research Question Explorer →" link (`/questions/?field=FLD-RE-01`) ships raw TypeScript in `Site/dist/questions/index.html`, producing `Unexpected identifier 'as'` in the browser; all 406 questions render (58,794 px) with no working filter (3 relevant questions for FLD-RE-01 are lost). Even after repair, question wording is specialist-level and `Open` means "undocumented in this collection", not "validated unsolved problem"; 0 of 406 questions link to researchers.

5. **Can they discover relevant professors at AUT, UT, and SUT using credible evidence?**
   **Yes at field level, with caveats; no at question level.** Field-filtered researcher discovery works live (e.g. Distillation → 4 professors), and profiles provide tier, confidence, attribution, plain-language signal basis, linked publications and explicit "not supervision/endorsement" warnings. However, cards do not show the matched field's tier, profiles lack a plain-language "what this researcher studies" summary, 7 AUT ranks and some publication notes leak Persian internal provenance into English UI, and evidence depth is limited (218 sampled publications; 106/147 primary links rest on one title hit).

6. **What currently prevents the site from achieving its purpose?**
   - **One P0 repair:** broken Question Explorer filter (`Site/src/pages/questions/index.astro`).
   - **Misplaced educational content:** field narratives start 1,477 px (desktop) / 2,547 px (mobile) below lists that contradict "Start here".
   - **Audit-first hierarchy:** header promotes Evidence/Institutions while Guides is footer-only; home card 04 promotes evidence export equally with field discovery.
   - **ID and internal-QA saturation:** median 148 ID mentions per field document; tier/confidence/cell-kind/coverage disclosures dominate student pages; Persian provenance leakage.
   - **Missing plain-language synthesis:** no difference/overlap prose in Compare, no plain-language researcher relevance summary, no "why this question matters" bridge.

7. **Which existing parts are valuable and should remain unchanged?**
   - The 67 A–I field documents' scientific substance, boundary discipline and honest distinction between open questions and established limitations.
   - Educational Layer 1.2: plain-language method explanations, clearly labelled illustrative worked examples, scoped method comparisons that refuse invalid rankings, and concept pathways.
   - Evidence integrity: tiers, confidence capping, claim statuses, verification-depth disclosure, 16 preserved contradictions/gaps, no rankings, three-university scope.
   - Local Search index (3,019 records, functional), shortlist/compare sharing, Explore's "why linked" captions, and mobile layout without horizontal overflow.

8. **What can be removed or simplified?**
   - Header `Institutions` (fold into footer with Evidence/Datasets), home `04 · Evidence` card, repeated "Place in the collection" Compare row, cell-kind/ID tags in Compare (move to disclosure), 19-link flat footer (cluster).
   - Long relation inventories on method/technology pages (collapse into disclosures).
   - ~232 zero-claim subfield pages + `/subfields/` index (fold names/scopes into field §C and search; retain the 69 direct-claim subfield pages).
   - Repeated evidence-policy prose at the top of all 101 faculty profiles; Persian rank/triage notes in English display (move to audit disclosures).
   - Domain `DOM-*` codes and `FLD-*` shorthand in prose (replace with names in links).
   Every removal preserves underlying names, links, scientific statements and evidence in a more suitable location.

9. **What is the smallest coherent improvement program that would materially improve the student experience?**
   Six actions in `06_PRIORITIZED_IMPROVEMENT_PROGRAM.md` (F-01…F-06), in order:
   1. **REPAIR** the Question Explorer inline script (P0; unblocks direction selection).
   2. **REORDER** field pages so plain-language §A precedes record lists (P1).
   3. **REORDER/REMOVE** header, footer and home task cards so Guides and student tasks lead (P1).
   4. **REWRITE/REORDER** faculty discovery: plain-language summary + matched-field tier on filtered cards + clean English display (P1).
   5. **REORDER/SIMPLIFY/REWRITE** Compare: short difference/overlap lead, hide IDs/provenance tags (P1).
   6. **SIMPLIFY/MERGE** relation inventories, ~232 zero-claim subfield pages, ID-heavy prose and Persian/audit leakage (P1–P2).
   This is a content-and-presentation program on existing pages; it does not add features or change taxonomy.

10. **Does the site need any genuinely new capability?**
    **No.** The five journeys are supported by existing pages once the Question Explorer is repaired and presentation is reordered. The only real gaps are **evidence/curation gaps**, not capability gaps: question-/topic-level faculty mappings (5 across 101 faculty/248 topics), complete publication coverage and supervision information (not recorded and not inferable). Adding a recommendation engine, new pages or dashboards would increase complexity without addressing the observed failure.

## Separate verdicts

| Dimension | Verdict | Basis |
| --- | --- | --- |
| **Educational effectiveness** | **Substantial content, poorly delivered; fails direction selection until P0 repair** | Strong A–I documents and Educational Layer 1.2 vs buried §A, ID density, broken Question Explorer filter |
| **Information architecture** | **Audit-first rather than student-first** | 10 header links incl. Evidence/Institutions, Guides footer-only, 19-link flat footer, ~232 thin subfield routes, Evidence co-equal home card |
| **UX simplicity** | **Weak; technically sound mobile layout** | No horizontal overflow at 390 px and 44 px touch targets, but 15,613 px field pages, §A at y=2,547 px, repeated IDs/badges/metadata |
| **Faculty discovery** | **Credible evidence, opaque relevance** | Honest tier/confidence/publication basis and working field filter vs no plain-language summary, no matched-field tier on cards, thin primary signals, Persian note leakage |
| **Overall fulfillment of primary product goal** | **Not yet fulfilled** | Steps 1, 2, 3, 5 are achievable with friction; step 4 is blocked by a P0 filter failure; systemic presentation changes are needed before the site reliably serves an ordinary undergraduate |

## Stop condition

Audit complete. No code, content, taxonomy, data, CI or documentation outside these eight reports was modified; no staging, commit or deployment was performed. Await owner review and approval of the improvement priorities before any implementation.
