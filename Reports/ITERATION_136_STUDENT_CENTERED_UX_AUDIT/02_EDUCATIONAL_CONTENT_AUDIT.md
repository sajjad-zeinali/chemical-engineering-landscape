# 02 — Educational Effectiveness by Page Type & Field Understanding

Representative live pages inspected: `/`, `/taxonomy/`, `/domains/DOM-SE/`, `/fields/FLD-RE-01/`, `/fields/FLD-SE-01/`, `/subfields/SUB-SE-01-02/`, `/topics/TOP-RE-01/`, `/questions/QST-RE-02/`, `/questions/?field=FLD-RE-01`, `/methods/MTH-030/`, `/methods/MTH-001/`, `/applications/`, `/faculty/`, `/faculty/SUT-018/`, `/publications/PUB-0111/`, `/trends/TRD-0001/`, `/guides/`, `/guides/lp-3/`, `/evidence/`, `/claims/CLM-SE00001/`, `/search/`. Systemic checks covered all 67 field documents in `Site/src/content/fields/`, `Site/src/data/field_guides.json`, `educational-layer-1.2.json`, `faculty.json`, `links.json` and `pubs.json`.

## 1. Page-type assessment

| Page type | What an undergraduate should learn | What it actually teaches | Understandable cold? | Concrete examples / relations / next step | Metadata burden | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **Home + nav** | What the discipline map covers; where to start | Purpose, 4 task cards, Guides panel, counts, 9 domain cards, "How to read this site" | Mostly yes, but "curated collection / evidence policy" appears early | Domain cards list 3 example fields; task cards link to real paths | High: `DOM-*` IDs, release IDs, 9 counters, Evidence card co-equal with exploration | Reorder / simplify |
| **Domains** | How a group of fields hangs together | Domain intro + field cards with one-line scopes and coverage counts | Yes | Example fields named; links to fields | Moderate: `DOM-*` ID, registered method/topic/researcher counts | Retain with lighter counts |
| **Fields** (67) | What the field is, its problems, methods, applications, open questions, subareas, real research, thesis-level work | Consistent A–I document (median 1,986 words; 1,235–2,844) plus record lists, claims, questions, researchers | **Yes in §A**, but §A is buried 1,477 px (desktop) / 2,547 px (mobile) below lists; ID-dense throughout | §C–§I give subfields, methods with limits, applications by maturity stratum, 3–10 questions, textbook→recent literature pathway | **Very high**: median 148 ID mentions/doc; "registered vs document-derived"; claim-status panels; 6-column researcher table | Strong content, weak placement — reorder / simplify |
| **Subfields** (301) | What the subarea specifically covers | One-line scope from parent §C; 69/301 have direct claims; the other ~232 show "No direct claims" + parent-field lists | Not standalone | Parent topics, methods, researchers, publications (labelled as context) | High for a mostly navigational page | Merge / retire zero-claim pages |
| **Topics** (248) | A named object of study within a field | One-sentence description, parent field, 1–3 questions, supporting sources | Yes | Questions and sources linked; no standalone claim set | Low–moderate (`TOP-*`, `FLD-*`, DOI status) | Retain |
| **Research questions** (406) | Which specific unresolved problems exist and why they matter | Specialist expert-level question wording, status (Open / Partly addressed), 1–3 registered sources, contextual term glosses, parent-field methods and researchers | **No for most beginners**: assumes prior vocabulary (e.g. "segregation and maximum-mixedness bounds…") | Sources linked, but no explanation of why the question matters; no question-level researcher links (0/406) | Very high: 4-bullet status legend, source tiers, "not a validated gap" disclaimers | Rewrite framing / repair filter |
| **Methods** (66) & **Technologies** (14) | What the method/device is, how it is used, assumptions, limits, where it appears | Strong "In plain terms" + worked examples + concept pathways for 28 promoted entries; solid vocabulary explanation (how/purpose/limits/prerequisites) for the rest; 16 fragment drafts labelled honestly | Yes — best educational layer on the site | WE-1…WE-7 illustrative worked examples; C-1…C-8 scoped comparisons; LP-1…LP-6 pathways | High in lower half: 25–32 field registrations, doc-only mentions, topic lists, sources | Retain explanation; collapse inventories |
| **Applications** (9) | Which fields address a real-world problem | Plain-language definition + fields recorded as serving it + search link | Yes | e.g. "green hydrogen" → 9 fields; "water reuse" → 2 fields | Moderate (`APP-*`, taxonomy Rule 3 references) | Valuable problem-first entry; retain |
| **Faculty profiles** (101) | Who works in what, and the evidence for it | Tier tables, confidence/attribution badges, "In plain terms" signal basis, publication list, links to public profiles | Evidence understandable; relevance is not summarized in plain language | 2–8 publication links typically; 5 profiles have topic-level mappings | **Very high**: 6-column tables, confidence-capping policy, "Audit detail" disclosures, ID badges | Add plain-language orientation; keep evidence |
| **Publications** (218) | Which paper supports a researcher-field link; authorship confidence | Title, year, journal, DOI, authorship status, BibTeX, mapped-field context | Yes | Crossref authorship link; field links clearly labelled as researcher mappings, not paper classification | High: raw Persian source triage notes reproduced untranslated; "About this record's year" for 6 online-first 2027 papers | Repair note leakage |
| **Trends** (22) | Qualitative direction of research, with support strength | One-sentence signal, maturity/support labels, limitation note, related fields/topics/sources | Yes, with caveats | Sources and affected topics linked | Moderate (`TRD-*`, `DOM-*`, support-level disclaimers) | Retain; low student priority |
| **Guides** (22 + 44 entries) | Method comparisons, worked examples, concept order | Index links to 8 worked examples, 8 scoped method comparisons, 6 concept pathways, 28 promoted + 16 draft explanations | Yes | Illustrative numbers clearly labelled; refused comparisons explained | Moderate; index has stale `CONTENT-RELEASE-1.11` line and literal `**` artifacts | Promote into primary nav; repair stale text |
| **Explore, Search, Compare** | Navigate from interest to related records and reasoned choices | Explore: relationship steps with "why linked" lines. Search: 3,019-record local index, grouped results. Compare: 13-row side-by-side table | Explore/Search yes; Compare explains records rather than differences | Live `clean water` → 60 shown of 77, top result FLD-EN-07; live Compare RE-01 vs BI-01 → 13 rows | High: relation-register wording, IDs in every cell | Retain capability; simplify presentation |
| **Claims / Sources / Evidence** | Trace evidence status and provenance | Honest claim statuses, source tiers, verification-depth disclosure ("922 of 1005 = registry metadata only"), 16 documented contradictions/gaps | Understandable to an audit reader; heavy for an undergraduate | Sources and contradictions linked | **Dominant internal QA vocabulary** | Keep accessible; demote from main student path |

## 2. Is scientific explanation understandable without prior specialist knowledge?

- **Strong:** Field §A openings, method/technology "In plain terms" explanations, worked examples (WE-2 Thiele modulus, WE-3 Langmuir→breakthrough, WE-6 pinch targeting, WE-7 factorial interaction), scoped comparisons (C-4 "stages, not substitutes", C-7 "by phase pair, not ranking"), and explicit distinction between open questions and known engineering limitations.
- **Weak:** Research questions (406), threshold-free jargon outside the 51-entry glossary (capped at 8 popovers on markdown pages / 2 per template block), and taxonomy boundary notes written in ID shorthand ("catalytic pellet internals are FLD-RE-02/FLD-TF-04").
- **Numbers as teaching devices:** Worked-example values are explicitly labelled illustrative, not experimental — a genuine educational strength.

## 3. Relationships explained vs merely listed?

- Field documents explain relationships in prose (§A boundaries, §B mechanism→consequence, §D method limits, §F maturity strata, §G open vs established). Compare and Explore list registered relations with honest "why linked" captions but do **not** synthesize cross-field differences or overlaps in prose.
- Method pages list 25–32 fields with truncated scope phrases; co-occurrence is not explained as a conceptual dependency (guides explicitly state this).

## 4. Field-understanding test across materially different areas

Tested fields: `FLD-RE-01` (Reactor Design and Analysis), `FLD-SE-01` (Distillation), `FLD-TF-03` (Thermodynamics), `FLD-BI-01` (Biochemical Engineering and Bioreactors), `FLD-EM-01` (AI-Driven Chemical Engineering), `FLD-PI-08` (Minerals Processing and Bulk Chemicals), plus the four `PARTIAL` fields (`FLD-BI-07`, `FLD-EN-08`, `FLD-RE-05`, `FLD-SE-07`) and shortest/longest documents (`FLD-EN-04`, `FLD-PI-08`).

| Question an undergraduate must answer | Support in current content |
| --- | --- |
| What is this field about? | **Yes** — §A defines object of study in all 67 fields. |
| What problems does it solve? | **Yes** — §A objectives + §F applications + §G limitations. |
| Why does it matter? | **Mostly** — §A/§F give industrial context; `PARTIAL` fields explicitly flag missing cost/market data rather than inventing it. |
| What does actual research look like? | **Yes** — §C topics, §G open questions, §H recent developments with dated literature strata, §I pathway. |
| Major subareas? | **Yes** — §C table with 3–6 indicative subfields and status in literature. |
| Common methods and technologies? | **Yes, unevenly presented** — §D/§E with assumptions and limits; relation registers and prose sometimes disagree (site labels both), which can confuse a beginner. |
| How it differs from nearby fields? | **Yes in §A boundaries**, often in ID shorthand; Explore/Compare do not give a prose side-by-side difference. |
| What might a master's student work on? | **Partially** — §G questions are specialist-level and status means documentation coverage, not thesis readiness; no plain-language "what a thesis here could involve" bridge. |

**Classification:**
- **Explained well:** FLD-RE-01, FLD-SE-01, FLD-TF-03, FLD-BI-01, FLD-EM-01 — clear object/boundary, concrete examples, assumptions and open questions.
- **Only taxonomy/listing:** **None.** All 67 fields have full A–I documents; `PARTIAL` (4 fields) denotes evidence gaps (e.g. FLD-SE-07 no post-2014 centrifugation/cyclone/evaporation sources), not missing narrative.
- **Excessive detail before orientation:** All field pages, because the records panel precedes §A; §B of the most mathematical fields (e.g. FLD-SE-01 McCabe–Thiele/Rayleigh equations) assumes second-year transport/thermo background before a plain-language "why this matters" bridge.
- **Duplicated / fragmented explanations:** Short scope phrase appears in `fields.json`, taxonomy cards, field-page lede, "Explore this field's records", §A, Compare §A excerpt and Search — consistent, but visually repeated within a single field page.
- **Missing cross-field context:** Cross-references are present (§A, "Cross-references and evidence", Related records) but expressed as relation codes and IDs, not as a short "if you like X, look at Y because…" explanation.

## 5. Consistent minimum educational standard (recommended, without homogenizing fields)

Retain the existing A–I depth where evidence supports it, and require every field page to surface, **before database lists**:
1. Two to four plain-language sentences: what is studied, what problem it solves, and a concrete everyday/industrial example.
2. One plain-language boundary sentence naming the nearest neighbouring fields (using names, with IDs only in links).
3. Direct paths to (a) 3–5 representative research questions, (b) 2–3 common methods, (c) mapped researchers with their evidence tier.
Keep §B–§I for scientific depth, and allow `PARTIAL` fields to state their evidence limits without artificial padding.
