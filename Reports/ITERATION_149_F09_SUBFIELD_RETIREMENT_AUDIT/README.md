# Iteration 149 — F-09: Subfield Page Value and Retirement Audit

**Status:** **AUDIT ONLY — no source, content, data, route or index changed.** Classification of all 232 zero-direct-claim subfield pages with exact IDs below; implementation requires owner approval.
**Baseline:** `HEAD = b5ae9a1`; I137–I148 preserved (26 tracked modifications at audit start).

## Initial Git state

- `HEAD = b5ae9a1f394bb6498fe366f09f510f2825cb2da9`; 26 modified tracked files; 364 `git status --porcelain -uall` lines.

## Inventory and methodology

**Universe:** 301 indicative subfields (`Site/src/data/fields.json` → `indicative_subfields`, 67 fields). **232 have zero direct claims** (`claims.json` target counts: 0×232, 1×27, 2×21, 3×11, 4×5, 5×5 → **69 claim-bearing**). All 232 were classified; the 69 claim-bearing pages are the comparison cohort (not classified for retirement — direct claims are standalone evidence by the template's own two-tier design).

**What a zero-claim page actually contains** (`Site/src/pages/subfields/[id].astro`): (1) name/ID/breadcrumb; (2) a scope panel with wording extracted verbatim from the parent field document's Section C by the builder (`Scripts/builder_text.py:445`, `subfield_scopes.json`) — every one of the 301 pages renders this panel (verified in `dist`: 301/301 scope panels, 232/232 no-direct-claims panels); (3) an honest "No direct claims" panel; (4) a parent-field context rail (first 6 topics, 6 methods, 6 technologies, 5 researchers, 4 publications of the *parent* — identical for every sibling); (5) sibling subfield links; (6) shortlist toggle. One page has additional hand-authored content (`SUB-PS-01-04`, template lines 75–80).

**Metrics recomputed by script for every subfield:** direct claim count; scope word count (Section-C wording with `[CLM/SRC/QST-…]` references stripped); Section-C line evidence tokens (`CLM-[A-Z0-9]+` occurrences anywhere in the subfield's §C line — bracketed *and* parenthesized forms; an early bracket-only count was caught and corrected during the audit); distinct incoming-link source pages in the built site, categorised (parent field page / subfields index / sibling pages / other field page / other page); search-index, sitemap, compare and shortlist support (code + generated indexes).

**Calibration against the 69 claim-bearing pages:** their scopes are also mostly short (34 pages ≤4 words, 31 pages 5–9, 4 pages 10–19, none ≥20) — so scope length alone does not indicate value; direct claims do. Conversely, the five longest scopes in the whole collection (28–37 words) all belong to zero-claim pages, and zero-claim §C lines carry claim tokens more often than claim-bearing ones (129/232 vs 44/69) — §C evidence discussion is therefore treated as a supporting, never decisive, signal. Educational Layer entries (44) reference no `SUB-` IDs in scope or application notes — no edu-linked unique content exists for any subfield page. Term glosses inside scope wording are a uniform minor benefit of retaining a page and were not used to differentiate.

**Known extraction artifact (affects interpretation, disclosed):** for table-style §C sections the builder's scope extraction can pick the maturity cell ("Established", "Active") instead of the descriptive cell (e.g. `SUB-SE-01-01`: §C row is `| SUB-SE-01-01 | binary/multicomponent | binary x–y analysis; … | Established |`, rendered page scope = "Established"). The descriptive text remains on the parent field page regardless; classification below concerns the *standalone page's* value, and §6 sequences any implementation so parent §C rows are preserved verbatim.

**Classification rules (zero-claim cohort only, applied mechanically, overrides noted):**

- **Retain** — hand-authored special panel (`SUB-PS-01-04`), **or** substantive scope ≥20 words, **or** editorial incoming link from another field's page (`SUB-PS-04-05`, `SUB-PS-06-04`).
- **Consolidate** — scope 5–19 words (non-Retain): a real scope phrase worth preserving, already present verbatim on the parent (§C); the standalone page adds only the duplicated rail, glosses and sibling navigation.
- **Retire** — scope ≤4 words **and** zero `CLM-` tokens in the §C line (non-Retain): rendered unique content is a fragment (20 are single maturity words) already superseded by the parent §C row; no §C evidence pointer.
- **Uncertain** — scope ≤4 words **with** ≥1 `CLM-` token in the §C line: evidence is discussed for this subfield in the parent synthesis, but the rendered scope fragment may understate it (extraction artifact risk) — editorial check of the parent row needed before any safe decision.

## Classification results (exact IDs)

**Retain — 8.**_meaningful standalone value despite zero direct claims:_

`SUB-PS-01-03, SUB-PS-01-04, SUB-PS-02-02, SUB-PS-03-03, SUB-PS-04-05, SUB-PS-05-02, SUB-PS-06-03, SUB-PS-06-04`

**Consolidate — 121.**_scope phrase 5–19 words; fold standalone page into parent (content already in parent §C):_

`SUB-BI-01-01, SUB-BI-01-02, SUB-BI-01-03, SUB-BI-01-04, SUB-BI-02-01, SUB-BI-02-02, SUB-BI-02-03, SUB-BI-02-04, SUB-BI-03-01, SUB-BI-03-02, SUB-BI-03-03, SUB-BI-03-04, SUB-BI-04-01, SUB-BI-04-02, SUB-BI-04-03, SUB-BI-04-04, SUB-BI-05-01, SUB-BI-05-02, SUB-BI-05-03, SUB-BI-05-04, SUB-BI-05-05, SUB-BI-06-01, SUB-BI-06-02, SUB-BI-06-03, SUB-BI-06-04, SUB-BI-06-05, SUB-BI-07-01, SUB-BI-07-02, SUB-BI-07-03, SUB-BI-07-04, SUB-BI-07-05, SUB-EM-01-02, SUB-EM-01-04, SUB-EM-01-05, SUB-EM-02-01, SUB-EM-02-04, SUB-EM-05-02, SUB-EM-05-04, SUB-EN-01-02, SUB-EN-01-04, SUB-EN-01-05, SUB-EN-02-02, SUB-EN-02-03, SUB-EN-02-04, SUB-EN-02-05, SUB-EN-03-01, SUB-EN-05-01, SUB-EN-05-02, SUB-EN-05-03, SUB-EN-06-04, SUB-EN-07-04, SUB-EN-07-05, SUB-EN-08-04, SUB-EN-09-02, SUB-EN-09-03, SUB-PI-01-01, SUB-PI-01-02, SUB-PI-01-04, SUB-PI-02-01, SUB-PI-02-02, SUB-PI-02-03, SUB-PI-02-04, SUB-PI-02-05, SUB-PI-03-02, SUB-PI-03-03, SUB-PI-04-01, SUB-PI-04-02, SUB-PI-04-03, SUB-PI-04-04, SUB-PI-04-05, SUB-PI-05-01, SUB-PI-05-02, SUB-PI-05-03, SUB-PI-06-01, SUB-PI-06-02, SUB-PI-06-03, SUB-PI-07-01, SUB-PI-07-02, SUB-PI-08-01, SUB-PS-01-01, SUB-PS-01-02, SUB-PS-02-01, SUB-PS-03-04, SUB-PS-04-02, SUB-PS-05-01, SUB-PS-05-03, SUB-PS-06-02, SUB-PS-07-03, SUB-RE-01-05, SUB-RE-02-01, SUB-RE-02-02, SUB-RE-02-03, SUB-RE-02-04, SUB-RE-03-01, SUB-RE-03-02, SUB-RE-03-03, SUB-RE-04-01, SUB-RE-04-02, SUB-RE-04-03, SUB-RE-05-02, SUB-RE-05-03, SUB-RE-06-01, SUB-RE-06-04, SUB-RE-07-02, SUB-RE-07-03, SUB-SE-06-03, SUB-SE-06-04, SUB-SE-08-04, SUB-SE-09-02, SUB-TF-01-02, SUB-TF-01-04, SUB-TF-01-05, SUB-TF-01-07, SUB-TF-02-01, SUB-TF-02-02, SUB-TF-02-03, SUB-TF-02-04, SUB-TF-04-01, SUB-TF-05-02, SUB-TF-05-03, SUB-TF-06-05`

Sensitivity note: 61 of the 121 are 5–9-word scopes whose §C lines carry claim tokens (47 have none; 13 are 10–19 words). An owner preferring a stricter evidentiary bar could move that 61-page subgroup to Uncertain without affecting the other groups.

**Retire — 51.**_≤4-word rendered scope, no §C claim tokens, purely templated incoming links:_

`SUB-EM-03-02, SUB-EM-04-01, SUB-EM-04-04, SUB-EM-06-04, SUB-EN-01-01, SUB-EN-01-03, SUB-EN-02-01, SUB-RE-05-04, SUB-SE-01-01, SUB-SE-01-02, SUB-SE-01-03, SUB-SE-01-04, SUB-SE-01-05, SUB-SE-02-01, SUB-SE-02-02, SUB-SE-02-03, SUB-SE-02-04, SUB-SE-03-01, SUB-SE-03-02, SUB-SE-03-03, SUB-SE-03-04, SUB-SE-04-01, SUB-SE-04-02, SUB-SE-04-03, SUB-SE-04-04, SUB-SE-05-01, SUB-SE-05-02, SUB-SE-05-03, SUB-SE-05-04, SUB-SE-05-05, SUB-SE-06-01, SUB-SE-06-02, SUB-SE-07-01, SUB-SE-07-02, SUB-SE-07-03, SUB-SE-07-04, SUB-SE-07-05, SUB-SE-07-06, SUB-SE-08-01, SUB-SE-08-02, SUB-SE-08-03, SUB-SE-08-05, SUB-SE-09-01, SUB-SE-09-03, SUB-SE-09-04, SUB-TF-01-01, SUB-TF-01-03, SUB-TF-01-06, SUB-TF-02-05, SUB-TF-03-01, SUB-TF-06-03`

**Uncertain — 52.**_≤4-word scope but §C line cites claim(s); editorial review of the parent row required:_

`SUB-EN-03-02, SUB-EN-03-03, SUB-EN-03-04, SUB-EN-04-01, SUB-EN-04-02, SUB-EN-04-03, SUB-EN-06-01, SUB-EN-06-02, SUB-EN-06-03, SUB-EN-06-05, SUB-EN-07-01, SUB-EN-07-02, SUB-EN-07-03, SUB-EN-08-01, SUB-EN-08-02, SUB-EN-08-03, SUB-EN-09-01, SUB-EN-09-04, SUB-PI-01-03, SUB-PI-01-05, SUB-PI-06-04, SUB-PI-07-03, SUB-PI-08-02, SUB-PI-08-04, SUB-PS-02-03, SUB-PS-02-04, SUB-PS-03-01, SUB-PS-03-02, SUB-PS-03-05, SUB-PS-04-01, SUB-PS-04-03, SUB-PS-04-04, SUB-PS-05-04, SUB-PS-06-01, SUB-PS-07-01, SUB-PS-07-02, SUB-PS-07-04, SUB-RE-01-01, SUB-RE-01-02, SUB-RE-01-03, SUB-RE-01-04, SUB-RE-04-04, SUB-RE-05-01, SUB-RE-05-05, SUB-RE-06-02, SUB-RE-06-03, SUB-RE-07-01, SUB-RE-07-04, SUB-RE-07-05, SUB-RE-07-06, SUB-SE-06-05, SUB-SE-09-05`

Counts check: 8 + 121 + 51 + 52 = **232**. Resulting page totals under full implementation: Retire-only → 250 subfield pages (301 − 51); Retire+Consolidate → 128 pages (69 claim-bearing + 8 Retain + 52 Uncertain, before any Uncertain decisions).

## Representative examples

| Page | Group | Evidence |
| --- | --- | --- |
| `SUB-PS-01-04` Process simulation | Retain | Zero claims, 11-word scope, but the template's only hand-authored special panel explains the FLD-PS-01/FLD-PS-02 simulation boundary — unique educational content invisible to claim counts. |
| `SUB-PS-05-02` relief systems | Retain | Longest scope in the collection (37 words): §C narrative registering CCPS/DIERS/API guidance (3 claim tokens) — substantive evidence discussion whose claims target the parent field. |
| `SUB-PS-04-05` RL for control | Retain | 5-word scope, but §C line cites 3 claims and FLD-PS-03's document links it editorially as out-of-scope boundary content — cross-field relevance no other zero-claim page has (with `SUB-PS-06-04`). |
| `SUB-BI-02-03` media | Consolidate | 10-word scope question ("How do medium and sterilisation choices affect yield and contamination?"), no §C claim tokens; phrase already lives in FLD-BI-02 §C. |
| `SUB-SE-06-03` precipitation | Consolidate | 5-word scope ("Supported by a 2021 review"), 1 §C claim token; standalone page adds only the duplicated rail (sensitivity subgroup — see above). |
| `SUB-SE-01-01` binary/multicomponent | Retire | Rendered scope is the single word "Established" (builder maturity-cell artifact; descriptive cell exists on parent §C row, no claim tokens). Standalone page adds name + duplicated rail only. |
| `SUB-PS-07-01` Soft sensors | Uncertain | Rendered scope "Strongly evidenced" (2 words), but its §C line parenthetically cites five claims (CLM-PS00079–83 shorthand) for this subfield's topic — extraction understates evidenced content; needs editorial check. |
| `SUB-TF-03-03` (contrast) | Claim-bearing (not in cohort) | 5 direct claims; 4-word scope — proves short scope ≠ low value when direct evidence exists, hence multi-signal rules. |

## Link and navigation impact

- **Incoming links (built site):** every zero-claim page is linked from its parent field page (records map), the `/subfields/` index, and every sibling subfield page — 5–9 distinct source pages each. Census totals: **1,827 href occurrences to zero-cohort pages from 327 built pages** (max 10 occurrences to any single page). Only two zero-claim pages have any non-templated incoming link (the Retain cross-field cases). Claim-bearing pages additionally receive claim-page links (7–12 distinct sources).
- **Indexed/discoverable surfaces:** all 232 zero-cohort pages are in the search index (`search-index/subfield.json`, 301 records), the sitemap (301 subfield URLs), the Compare type registry (301 subfields) and are shortlistable (shortlist code includes type `subfield`; toggle present on index and detail pages). Retirement without co-changes breaks all four surfaces.
- **Redirects:** no subfield redirect exists today (Astro `redirects` contains only `/fields/`; no `_redirects`/vercel config). Removing pages without redirects yields 404s from field pages, index, siblings, search results, sitemap-following crawlers, stored shortlists (client-side IDs) and shared Compare URLs (`?ids=SUB-…`) — the dominant implementation cost/risk, not the page deletion itself.
- **Discoverability trade-off:** an exact-name search currently lands on the short subfield page; after consolidation it would land on the long parent field page (§C anchor). Retain-group pages are precisely those where that landing value is substantive.

## Recommended implementation sequence (for owner approval; not performed)

1. **Decide rules and sensitivity subgroup first:** confirm Retain 8; confirm whether the 61-page 5–9-word-with-tokens Consolidate subgroup stays Consolidate or moves to Uncertain; confirm redirect policy (per-ID redirects to parent field §C anchor vs stub pages).
2. **Builder/template prerequisites (separate future iteration):** exclude retired/consolidated IDs from page generation, search shard, sitemap and compare registry; retarget field-records-map and sibling links; decide shortlist orphan handling (tolerate-and-drop vs redirect-follow).
3. **Pilot on one parent field** (e.g. FLD-SE, retire-heavy): implement, rebuild, run navigation integrity + regression + browser checks, verify §C rows (incl. descriptive cells behind maturity artifacts) remain intact on the parent.
4. **Roll out by category:** Retire (51) → Consolidate (121) → Uncertain (52) only after per-page editorial review of parent §C rows.
5. **Post-checks:** counts (pages/search/sitemap/compare = 301 − removed), zero broken links, shortlist/compare deep-link behaviour, and a link-census re-run matching this audit's method.

## Risks and unresolved decisions

- **Extraction artifact:** ≤4-word scopes partly reflect builder cell selection, not editorial thinness (notably FLD-SE tables). Parent §C content is unaffected in all groups, but the owner should endorse Retire for artifact pages knowing the descriptive text lives on the parent.
- **Sensitivity:** the 61-page Consolidate subgroup (5–9 words + §C claim tokens) is the closest judgement call; moving it to Uncertain would give Retain 8 / Consolidate 60 / Retire 51 / Uncertain 113.
- **No usage evidence:** the repository contains no traffic/search analytics; classification rests on content, evidence pointers and link structure only. Exact-name landing value cannot be quantified from repo data.
- **Stored user state:** shortlists (browser-local) and shared Compare URLs containing `SUB-` IDs cannot be censused; redirect/stub policy (decision 1) determines whether they degrade gracefully.
- **Unquantified external references:** inbound links from outside the site (syllabi, search engines via sitemap) are unknown; sitemap removal is part of any implementation.
- **Uncertain-group editorial load:** 52 parent-row reviews are required before those pages can move; do not bulk-decide them by metric alone.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); no tracked file modified by this audit (26 pre-existing modifications intact); canonical data, templates, indexes and sitemap untouched.
- Untracked addition: this report only (`git status --porcelain -uall` expected 365 lines = 26 modified + 339 untracked). Reproducible audit computations were run from temporary scripts outside the repository and removed afterwards; methodology above describes them exactly.

**Stop condition:** audit complete. Await owner approval before any consolidation or retirement implementation.
