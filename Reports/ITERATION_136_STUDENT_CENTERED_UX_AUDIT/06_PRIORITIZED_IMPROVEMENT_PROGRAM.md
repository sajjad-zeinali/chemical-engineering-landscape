# 06 — Prioritized Improvement Program

Actions use only REMOVE, MERGE, REWRITE, REORDER, SIMPLIFY, REPAIR, RETAIN. All items are **existing-page changes or repairs**; none adds a page, dashboard, recommendation engine or new capability. Do not implement before owner approval.

*Column shorthand:* **Cx/Risk** = estimated implementation complexity and regression risk; **Product cx** = whether the action reduces or increases product complexity; **Verify** = concrete success check.

## P0 — Fundamental failure of the core student journey

### 1. Content quality / interaction — F-01
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/questions/index.astro` (line 145 `<script define:vars={{ fieldIndex }}>`), built `Site/dist/questions/index.html`, live `/questions/` and every `?field=FLD-*` link from field pages |
| **Observed problem** | Research Question Explorer filtering is completely non-functional on the published site |
| **Evidence** | Live `/questions/?field=FLD-RE-01`: console `Unexpected identifier 'as'`; `#field` has 1 empty option; all **406** question cards visible; height 58,794 px. `Site/dist/questions/index.html` line 3 ships raw TypeScript `as HTMLInputElement`; other 9 checked pages had 0 console errors |
| **Expected benefit** | Restores the primary direction-selection step: 3–10 field-specific questions shown immediately instead of 406 |
| **Action** | **REPAIR** — remove TypeScript annotations from the inline script (or move it to a processed script module); keep existing `restore()` / `apply()` / `syncUrl()` logic unchanged |
| **Cx/Risk** | Low / Low (one script block; no data or taxonomy change) |
| **Product cx** | **Reduces** (existing broken interaction starts working; no new UI) |
| **Verify** | Zero console errors on `/questions/`; `?field=FLD-RE-01` shows exactly 3 of 406; domain, status, method, tech and text filters work; filter state round-trips in URL |

## P1 — Major educational or UX weaknesses affecting many users

### 2. Information architecture — F-02
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/fields/[id].astro` lines 163–215 ("Start here", "Explore this field's records", "Educational explanations connected to this field", `#field-document`) |
| **Observed problem** | The educational narrative is buried below ~1,600 px of database lists, contradicting the "Start here" instruction |
| **Evidence** | FLD-RE-01 desktop §A at y=1,477 px; mobile 390 px §A at y=2,547 px, H1 at y=354 px, total height 15,613 px; records panel alone 1,213 px |
| **Expected benefit** | An undergraduate sees what the field is about immediately, then chooses whether to inspect records or continue reading §A–§I |
| **Action** | **REORDER + SIMPLIFY** — place a short plain-language §A orientation directly after the lede/shortlist button; move "Explore this field's records" into a collapsed disclosure or below §A; collapse "Educational explanations connected to this field"; keep "Print / save field summary" scoped to the narrative |
| **Cx/Risk** | Low–Medium / Low (template order only; all anchors and IDs preserved) |
| **Product cx** | **Reduces** (shorter first screen; fewer competing panels) |
| **Verify** | On mobile and desktop, the first two §A paragraphs are visible within one screen of the H1; all record panels remain reachable; `#field-document`, `#open-questions` and shortlist links still resolve |

### 3. Navigation and interaction — F-03
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/layouts/BaseLayout.astro` lines 18–39 (header nav, footer nav), `Site/src/pages/index.astro` lines 55–85 (task cards) |
| **Observed problem** | Audit-oriented sections outrank student educational entry points; Guides hidden in footer; Evidence Explorer co-equal with exploration on home |
| **Evidence** | Header: `Institutions`, `Evidence`, `About` present; `Guides` and `Shortlist & compare` absent as text labels. Home card `04 · Evidence — Inspect, verify and export evidence` alongside `01 Discover`, `02 Researchers`, `03 Thesis questions` |
| **Expected benefit** | First-choice paths match the five student scenarios; evidence remains one click away in footer/claim links |
| **Action** | **REORDER / REMOVE** — swap `Institutions` for `Guides` in header (or merge Institutions/Evidence/Datasets into one footer "Evidence & data" group); label the Shortlist link; replace or drop home card 04 |
| **Cx/Risk** | Low / Low (link labels and order only; active-nav match array updated) |
| **Product cx** | **Reduces** (10 header links → 9–10 student-relevant links; simpler task grid) |
| **Verify** | `Guides` reachable from header on every page; `Evidence`, `Datasets`, `Institutions` still reachable from footer; no broken `aria-current` states |

### 4. Faculty data/evidence + presentation — F-04
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/faculty/index.astro` lines 60–83, `Site/src/pages/faculty/[id].astro` lines 111–174 |
| **Observed problem** | No plain-language answer to "what does this researcher study and why did they match my field?"; filtered cards show global tier counts instead of the selected field's tier |
| **Evidence** | `/faculty/?field=FLD-SE-01` shows 4 professors with "4 primary · 2 secondary · 2 occasional" and first 3 fields in array order, not Distillation's tier; `/faculty/SUT-018/` opens with 4 stat tiles + 4 evidence-policy paragraphs before 6-column tables |
| **Expected benefit** | Student can judge relevance in seconds, then verify via unchanged evidence tables and publications |
| **Action** | **REWRITE + REORDER** — add 1–2 sentence plain-language summary derived strictly from recorded field mappings and publication titles (no new inference); on filtered cards show the matched field's tier and one supporting publication; move evidence-policy notes below the summary |
| **Cx/Risk** | Medium / Medium (must not overstate thin single-title-hit primaries; preserve every caveat) |
| **Product cx** | **Reduces** (front-loads one summary, removes repeated policy prose from top of 101 profiles) |
| **Verify** | Sample profiles (SUT-018, AUT-005, UT-031) show accurate summaries traceable to existing signals; `?field=FLD-SE-01` cards display Distillation tier; original tier/confidence/attribution tables intact |

### 5. Unnecessary complexity and clutter — F-05
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/data/faculty.json` (`rank` for AUT-016, AUT-017, AUT-018, AUT-020, AUT-021, AUT-025, AUT-027); `Site/src/pages/publications/[id].astro` ("Research topic (as recorded in the source)"); `Site/src/pages/guides/index.astro` (release line, literal `**`) |
| **Observed problem** | Internal Persian verification/triage notes and stale release metadata leak into English student-facing pages |
| **Evidence** | `/faculty/` cards show `Professor (تأییدشده توسط فهرست رسمی)؛ ریاست دانشکده نامشخص (دو صفحه رسمی متناقض)` (AUT-020); `/publications/PUB-0111/` shows raw `اعلامی… [Confirmed] … تحول… [Supported]`; `/guides/` states canonical release 1.11 while footer states 1.12 |
| **Expected benefit** | Clean English student presentation while preserving full provenance for internal QA |
| **Action** | **REPAIR + SIMPLIFY** — display normalized English ranks; move Persian/source-triage notes into collapsed "Source wording / audit note" disclosures or downloads; fix guides release string and literal `**` |
| **Cx/Risk** | Low / Low (presentation and one metadata string; no claim or record changes) |
| **Product cx** | **Reduces** |
| **Verify** | English rank text on `/faculty/` and profiles; raw notes still inspectable in a disclosure or data export; guides footer/index agree on `CONTENT-RELEASE-1.12` |

### 6. Navigation and interaction — F-06
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/scripts/compare.ts` lines 284–310, 512–557 (rows, headers, cell labels) |
| **Observed problem** | Compare displays parallel record matrices without explaining scientific differences or overlaps, and annotates every cell with IDs and provenance codes |
| **Evidence** | Live `/compare/?ids=FLD-RE-01,FLD-BI-01`: 13 rows; both columns share `reactor experimentation`, `fluidized/spouted bed`, `pharmaceutical manufacturing`, yet overlap is never called out; every cell carries `FLD-*`, badge, "cell-kind" label |
| **Expected benefit** | Supports a reasoned choice between fields using already-registered data, without rankings |
| **Action** | **REORDER + SIMPLIFY + REWRITE** — add a short "How they differ / Where they overlap" lead derived only from §A, §F, shared methods/technologies/applications and related-field links; move IDs and cell-kind provenance into a collapse; drop low-value "Place in the collection" boilerplate row |
| **Cx/Risk** | Medium / Medium (synthesis must be rule-derived from registered data, not invented) |
| **Product cx** | **Reduces** (fewer repeated tags; clearer top-of-table answer) |
| **Verify** | Two-field comparison surfaces shared records and distinct objects of study in plain language; no new claims, no ranking; all 13 original dimensions remain accessible |

## P2 — Meaningful improvements to clarity, usefulness or simplicity

### 7. Content quality — F-07
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/questions/index.astro`, `Site/src/pages/questions/[id].astro` (406 question records in `Site/src/data/questions.json`) |
| **Observed problem** | "Open" / "Partly addressed" is a collection-documentation status, yet reads like a thesis invitation; questions assume specialist vocabulary with no "why it matters" bridge |
| **Evidence** | Explorer legend (244 Open / 162 Partly addressed); `/questions/QST-RE-02/` has 1 S3 textbook chapter, 0 topic claims, 0 direct researcher links |
| **Expected benefit** | Students can distinguish a documented gap from an open scientific problem and form a realistic master's-direction question |
| **Action** | **REWRITE + REORDER** — replace the four-bullet legend with one short inline status line per card/question; add a 1–2 sentence plain-language context derived from the existing topic/field text where recorded; do not upgrade status labels |
| **Cx/Risk** | Medium / Medium (406 questions; only existing wording may be reused, no new scientific claims) |
| **Product cx** | **Reduces** (removes repeated disclaimer blocks) |
| **Verify** | Status meaning visible in context; no claim status changed; no question presented as a validated research gap |

### 8. Unnecessary complexity and clutter — F-08
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/methods/[id].astro`, `Site/src/pages/technologies/[id].astro` |
| **Observed problem** | Educational/vocabulary explanation is followed by 25–32 field registrations, doc-only mentions, topic lists and sources, burying the "next step" |
| **Evidence** | `/methods/MTH-030/`: "In plain terms", worked example WE-2 and LP-3 pathway, then ~32 registered fields; `/methods/MTH-001/`: vocabulary explanation then 25 registered fields + 3 doc-only mentions + 8 topics |
| **Expected benefit** | Method explanations remain prominent; full relation honesty preserved on demand |
| **Action** | **REORDER + SIMPLIFY** — collapse relation inventories ("Fields that register this method", "Also named in field documents", "Research topics in those fields", "Sources recorded in the vocabulary") into clearly labelled disclosures; keep top 3–5 field links visible |
| **Cx/Risk** | Low / Low |
| **Product cx** | **Reduces** |
| **Verify** | Educational/vocabulary explanation plus a few field links visible above the fold; all registered/document-derived lists still present and searchable |

### 9. Information architecture — F-09
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/subfields/[id].astro` (301 pages; 69 with direct claims in `claims.json`, ~232 without), `Site/src/pages/subfields/index.astro` |
| **Observed problem** | ~232 thin subfield pages add "No direct claims" plus parent-field lists rather than teaching anything new; `/subfields/` duplicates `/taxonomy/` |
| **Evidence** | `/subfields/SUB-SE-01-02/`: one-line scope from Distillation §C, no direct claims, then parent-field topics/methods/technologies/researchers/publications; claims by target prefix: 147 `SUB` claims across 69 subfields |
| **Expected benefit** | Preserves all subfield names, scopes and evidence while removing ~233 low-value routes |
| **Action** | **MERGE / RETAIN SELECTIVELY** — fold the ~232 zero-claim subfield names and §C scopes into field §C and the search/shortlist index; retain the 69 subfields with direct claims and their evidence pages; retire `/subfields/` as a standalone index |
| **Cx/Risk** | Medium / Medium (URL/shortlist/backlink handling must be verified; redirects or retained IDs required) |
| **Product cx** | **Reduces** (301 subfield pages → 69 evidence-backed pages) |
| **Verify** | Every subfield name remains in field §C and search; all 69 direct-claim subfield pages resolve; no broken links in internal QA navigation checks |

### 10. Content quality — F-10
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/pages/fields/[id].astro` + 67 documents in `Site/src/content/fields/` |
| **Observed problem** | Median 148 record-ID mentions per field document (61/67 ≥100; max 331); taxonomy boundary notes and cross-references use ID shorthand before names |
| **Evidence** | FLD-RE-01 §A cites `DOM-RE`, `FLD-TF-04`, `FLD-TF-01`, `FLD-PS-01`/`FLD-PS-03` in opening paragraphs; FLD-SE-01 §C table starts with `SUB-SE-01-01`; `/taxonomy/` cards show `FLD-*` and `DOM-*` |
| **Expected benefit** | Scientific meaning readable in plain language first; IDs remain available in links and evidence tables |
| **Action** | **SIMPLIFY + REORDER** — prefer human-readable entity names in §A/§C prose with IDs in link targets or collapsed evidence rows; keep IDs visible in claim/source/evidence tables |
| **Cx/Risk** | Medium / Medium (67 markdown docs; must not alter scientific statements or relation targets) |
| **Product cx** | **Reduces** |
| **Verify** | ID counts in §A drop substantially while all links, relations and claim citations resolve; scientific text diff contains no claim changes |

### 11. Information architecture — F-12
| Field | Detail |
| --- | --- |
| **Affected** | `Site/src/layouts/BaseLayout.astro` footer (19 links), `Site/src/pages/evidence/index.astro` (top-level verification-depth narrative), `Site/src/pages/taxonomy/index.astro` ("Domain method counts above are registered relation counts…") |
| **Observed problem** | Internal QA vocabulary appears in early reading paths and in every page footer |
| **Evidence** | `/evidence/` foregrounds "922 (92%) rest on registry metadata only"; `/taxonomy/` opens with hierarchy/coverage caveats; footer repeats 10 header links + 9 more on all ~3,022 pages |
| **Expected benefit** | Student-first hierarchy; internal verification still accessible where needed |
| **Action** | **REORDER / SIMPLIFY** — group footer links into 3–4 labelled clusters; move taxonomy methodology note into a disclosure; keep evidence depth disclosures on Evidence/Methodology/claim pages |
| **Cx/Risk** | Low / Low |
| **Product cx** | **Reduces** |
| **Verify** | All existing routes remain reachable; no loss of claim statuses, depths or contradiction records |

## P3 — Minor polish / low-impact inconsistency

| ID | Affected | Observed problem | Action | Cx/Risk | Product cx | Verify |
| --- | --- | --- | --- | --- | --- | --- |
| F-13 | `Site/src/pages/fields/[id].astro` line 166 | "Print / save field summary" prints the entire ~9,000 px page | **SIMPLIFY** (print CSS limited to narrative §A–§I) | Low / Low | Reduces | Print preview shows narrative without full record tables |
| F-14 | `Site/src/pages/trends/[id].astro`, `/explore/` captions | Relation-register phrasing ("no registered employs_technology relation in this release", `TRD-*`) in student paths | **SIMPLIFY** wording, keep honest caveat | Low / Low | Reduces | Captions remain accurate and shorter |
| F-15 | `Site/src/pages/domains/[id].astro`, `/` domain cards | `DOM-*` identifiers shown before domain names | **REORDER** (name first, ID in link/collapsed metadata) | Low / Low | Reduces | Domain names precede codes on home/taxonomy/domain pages |

## 8. Genuine capability gaps — do NOT auto-convert into features

1. **Question-/topic-level faculty evidence:** 0 of 406 questions linked to researchers; only 5 faculty–topic mappings across 101 faculty and 248 topics. Improving this requires **new curated evidence**, not a UI feature. Until then, field-level evidence is the honest limit.
2. **Faculty publication completeness and supervision availability:** 218 sampled publications, 6 faculty without linked publications, 123/218 without real DOIs, 106/147 primary links resting on one title hit; no supervision, vacancy or funding data is recorded. UI cannot invent these; retain explicit disclaimers.
3. **Automated "which field fits me" matching:** deliberately absent and **unnecessary**. Existing Compare + Guides + repaired Question Explorer + plain-language orientation suffice for reasoned choice.

## Retain unchanged (high educational value)

- All 67 A–I field documents' scientific substance, boundary statements, assumptions, limitations and learning pathways.
- Educational Layer 1.2: 28 promoted entries, 16 clearly labelled fragment drafts, 8 worked examples with illustrative-value labels, 8 scoped method comparisons including refused rankings, 6 concept pathways.
- Honest evidence architecture: tier/confidence/attribution labels, claim statuses, verification-depth disclosure, 16 documented contradictions/gaps, refusal to rank universities/professors/fields.
- Three-university scope (AUT, UT, SUT), search index functionality, local shortlist/sharing, and mobile layout without horizontal overflow.
