# 05 — UX & Simplification Audit

Measured on the live published site (Playwright, desktop 1280×900 and mobile 390×844) and traced to `Site/src`.

## 1. Navigation hierarchy

**Primary header (`BaseLayout.astro` lines 18–29):** Overview · Explore · Fields · Researchers · Research questions · Trends · Institutions · Evidence · Search · About, plus a Shortlist counter linking to `/compare/`.
**Footer (`BaseLayout.astro` lines 30–39):** 19 links, including Guests of educational value: `Guides`, `Domains`, `Methods`, `Technologies`, `Applications`, `Industrial processes`, `Datasets & exports`, `Methodology`, `Shortlist & compare`.

**Observed problems:**
- `Guides` — the clearest student-facing educational entry point (worked examples, method comparisons, concept pathways) — is **absent from primary navigation**; `Institutions` and `Evidence` (internal/audit-oriented) occupy two of ten header slots.
- `Shortlist & compare` has no text label in the header (only "Shortlist 0" with sr-only text), so students may not discover comparison as a task.
- `Home` "What do you want to do?" gives card `04 · Evidence — Inspect, verify and export evidence` equal weight to exploration, researchers and thesis questions.
- Breadcrumbs on field pages are 4 levels (`Home / Fields / Domain / Field`); on question pages 5 levels ending in "Research question".

**Simplification:** Swap `Institutions` for `Guides` in header (or group `Institutions` + `Evidence` + `Datasets` under one "Evidence & data" footer label). Replace home card 04 with a student task or remove it (keeping the Evidence Explorer reachable from footer and from claim links). Preserves full evidence access; removes a false equivalence between auditing and learning.

## 2. Information density and page length (measured)

| Page | Desktop height | Mobile height (390 px) | Main text chars | Links in main | Notable density |
| --- | --- | --- | --- | --- | --- |
| `/` | 2,878 px | — | 5,670 | 25 | 4 task cards + 9 domain cards + 2 count panels |
| `/taxonomy/` | 9,298 px | — | 17,362 | 86 | 67 field cards with IDs, status badges, coverage counts |
| `/fields/FLD-RE-01/` | 8,965 px | 15,613 px | 18,647 | 192 | §A at y=1,477 desktop / y=2,547 mobile |
| `/explore/` | 1,274 px | — | 5,221 | 19 | 74 `<select>` options (staged; hidden groups) |
| `/faculty/` | 9,301 px | — | 30,129 | 102 | All 101 cards in DOM, hidden by JS when filtered; 7 filter controls |
| `/questions/?field=...` | 58,794 px (broken filter) | — | — | 406+ | All 406 questions visible |

**Field page before the educational narrative (FLD-RE-01, mobile 390 px):**
`h1Top = 354 px` → "Start here" panel 204 px → "Explore this field's records" panel **1,213 px** → "Educational explanations connected to this field" panel **401 px** → §A at **2,547 px**. No horizontal overflow (`scrollWidth 375 ≤ 390`); mobile CSS wraps `.mainnav` to ~138 px and maintains 44 px touch targets (`global.css` lines 388–410, 461–466). **Mobile layout is technically sound; content order is the problem.**

## 3. Repeated content and redundant routes

- **Short scope phrase repetition:** `fields.json` scope appears in `/taxonomy/` card, `/domains/[id]/` card, field-page lede, "Explore this field's records" (`Claims & evidence` link), §A short-scope note in Compare, and Search results. Within a single field page it appears at least twice (lede + §A excerpt/reference note).
- **301 subfield pages:** 69/301 have direct claims (`claims.json` target prefix `SUB`: 147 claims across 69 subfields); the remaining ~232 pages state "No direct claims for this subfield" and then repeat parent-field topics, methods, technologies, researchers and publications under a "Parent-field context — related, not direct evidence" heading. The same names and scopes already appear in field §C and `/subfields/`.
- **Standalone index duplication:** `/subfields/` repeats taxonomy's subfield lists; `/methods/`, `/technologies/`, `/applications/`, `/processes/` are mostly list views of vocabulary entries already reachable via `/taxonomy/` and `/search/`. `/topics/` adds one-sentence descriptions and question links — more useful than `/subfields/`.
- **Footer + header redundancy:** Overview, Explore, Fields, Researchers, Research questions, Trends, Institutions, Evidence, Search, About appear in both header and footer.

## 4. Badges, IDs, counters and internal QA leakage

- **Field documents:** 67/67 use identical A–I headings; median **148 record-ID mentions** per document (min 85, max 331 in FLD-PI-08), 61/67 ≥100. Example from FLD-RE-01 §A: "`FLD-TF-04`", "`FLD-TF-01`", "`FLD-PS-01`/`FLD-PS-03`", "`DOM-RE`" within two paragraphs.
- **Field page chrome:** `Documentation complete`, `5 registered:`, `mentions, not registered relations`, `registered · promoted · with caveats`, `Reviewed claim and its evidence status (13)`, "Across this release, 922 of 1005 claims rest on a bibliographic-metadata check only", `Related records (19 unique)`, correction-link URL with encoded release metadata.
- **Faculty cards/profiles:** `0 primary · 8 secondary · 1 occasional`; 6-column tables; confidence-capping policy printed in full on every profile; 7 Persian rank/provenance notes; raw Persian research-topic triage notes on publication pages.
- **Compare:** every cell includes a record type badge, `FLD-*` ID, and "cell-kind" provenance label; mobile repeats the record title + ID in every cell (`compare.ts` line 576).
- **Guides index:** states "the canonical data release behind the rest of this site is CONTENT-RELEASE-1.11" while footer/global release is `CONTENT-RELEASE-1.12`; "Comparisons deliberately not made" renders literal `**` markers in text; several "Correction/clarification applied in this package" notes lack explanation on the index.

## 5. Terminology and unexplained jargon

- Term gloss popovers exist (51 approved entries, capped at 8 per markdown page / 2 per template block; `TermGlossText.astro`, `plugins/gloss-terms.mjs`), and question pages add Tier-3 field-scoped contextual explanations (`tier3_contextual_explanations.json`).
- Still, 406 research questions and §B/§D field passages assume undergraduate-plus vocabulary (e.g. "maximum-mixedness bounds", "Thiele modulus", "MESH equations", "operando characterization", "Geldart group"). Plain-language orientation exists in field §A and promoted method pages, but is not consistently placed before technical detail.

## 6. Search discoverability and result usefulness

Live `/search/?q=clean+water` (index: 3,019 records) loads in browser and shows "60 shown of 77" grouped by type (Field 1, Subfield 2, Research topic 5, Research question 9, Publication 19, Claim 28, Source 12, Application 1). Top result is `FLD-EN-07 Water and Wastewater Engineering` with mapped fields, researchers, publications and shortlist toggle. Useful and functional; result cards still expose `Matches: title · domain / field context · description`, coverage badges and IDs. Some matches are semantically weak (e.g. `SUB-PI-02-02 low-salinity water` for "clean water"), which is inherent to keyword search, not a defect.

## 7. Remove / consolidate / reorder opportunities (value preserved vs clutter eliminated)

| Target | Action | Value preserved | Clutter eliminated | Complexity |
| --- | --- | --- | --- | --- |
| `fields/[id].astro` order | **REORDER + COLLAPSE**: place plain-language §A orientation right after lede; move "Explore this field's records" into a collapsed disclosure or below §A; collapse "Educational explanations connected to this field" | All record lists, guides, evidence, print/save | ~1,600 px of pre-narrative database chrome on mobile; misleading "Start here" detour | Low |
| `BaseLayout.astro` nav, `index.astro` card 04 | **REORDER / REMOVE**: promote Guides, demote Evidence/Institutions/Datasets into one footer group; replace or drop 04 Evidence card | Evidence Explorer still linked from footer and claim pages | Audit-first framing on the student's first screen; 19-link footer + 10-link header overlap | Low |
| `faculty/index.astro`, `faculty/[id].astro` | **REWRITE + REORDER**: 1–2 sentence plain-language summary from recorded signals/titles; show selected field's tier on filtered cards; move evidence notes below tables | Full tier/confidence/attribution tables, publication links, audit details | Audit policy prose before relevance; Persian notes in English rank lede | Low–medium |
| `compare.ts` | **REORDER + SIMPLIFY**: 2–3 line "How they differ / Where they overlap" lead derived from registered data; hide IDs and cell-kind provenance in a disclosure | 13-row comparison, dedup notes, shortlist links | Repeated IDs, provenance boilerplate, "Place in the collection" boilerplate | Medium |
| `methods/[id].astro`, `technologies/[id].astro` | **COLLAPSE**: put 25–32 field registration lists and topic lists into `<details>` after the educational/vocabulary explanation | Full relation honesty (registered vs named in documents) | 2–4 screens of ID-dense lists before/after the explanation | Low |
| ~232 zero-claim `subfields/[id].astro` pages | **MERGE / RETAIN SELECTIVELY**: fold one-line scopes into field §C + search index; keep 69 subfields with direct claims and their evidence pages | All subfield names, scopes, shortlist IDs, direct-claim evidence | ~232 "No direct claims + parent-field context" stub pages | Medium |
| `subfields/index.astro` | **MERGE / RETIRE**: link from `/taxonomy/` and field §C | Full subfield list and shortlist toggles become part of taxonomy/field pages | A duplicate list route | Low |
| `guides/index.astro` | **REPAIR**: fix stale 1.11 release string and literal `**` artifacts | All 44 educational entries and 22 guides | Inconsistent release metadata / broken formatting | Low |
| 51-entry term gloss + Tier-3 glosses | **RETAIN** | Just-in-time definitions without new pages | — | — |
| Shortlist/Compare mixed-record capability | **RETAIN**, simplify labels | Flexible comparison of fields, topics, questions, methods | — | — |

**General rule applied:** every proposed removal preserves the underlying scientific claim, record ID, link or evidence disclosure in a more appropriate location; no scientific depth or evidence is deleted.
