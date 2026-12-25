# Iteration 148 — F-08: Simplify Method and Technology Relationship Inventories

**Status:** **F-08 COMPLETE (presentation only).** Field-page method lists now show the first 5 relationships in existing register order with the remainder behind a native "Show all" disclosure; no relationship, link, count or ordering changed, and no relevance ranking is claimed. Technology lists share the same code path (dormant in current data: maximum 4 per field).
**Baseline:** `HEAD = b5ae9a1`; I137–I147 preserved. No commit, push or deploy.

## Initial Git state

- `HEAD = b5ae9a1f394bb6498fe366f09f510f2825cb2da9`; 26 modified tracked files (I137–I147); 363 `git status --porcelain -uall` lines.

## Audit findings

- **Where the inventories live:** `Site/src/pages/fields/[id].astro`, Methods and Technologies blocks inside the I138-collapsed `#explore-records` disclosure (lines 190–199 pre-change). Both rendered the complete registered list with short scope phrases; neighbouring blocks already had preview patterns (Research topics: first 8 + link; Researchers: first 5 + "full evidence table below"; Trends: builder-truncated with "Showing X of Y").
- **Data and ordering:** lists come from builder-generated `field_guides.json` (`Scripts/build_website_data.py:1179-1192`): order-preserving dedupe of `uses_method` / `employs_technology` relations in **`relations.jsonl` register order** per field. Row counts equal the displayed registered counts on all 67 fields (verified).
- **Inventory sizes:** methods — max 11/field, mean 5.5, 35 fields >5, 8 fields >8, 0 fields with none; technologies — max 4/field, mean 1.6, 16 fields with none. Totals: 370 method + 108 technology relations (matching the release register).
- **Relevance signals:** none defensible. Relation `confidence` is uniformly `DOCUMENTED` for all 370 + 108 rows; there is no tier, score, usage-count or ordering metadata distinguishing relevance. Evidence lists exist but converting them to a ranking would invent a relevance algorithm.
- **Document mentions** ("Also named in §D/§E", max 5/3 per field) are a separate, already-labelled paragraph and are not part of the registered inventories; left unchanged.

## Prioritization decision and rationale

**No prioritization:** existing ordering/metadata does not support ranking, so the neutral branch applies. The first 5 items are shown **in unchanged register order**, explicitly labelled "(not a relevance ranking)", with the remainder in a compact native `<details>` disclosure ("Show all N registered methods/technologies"). Total counts remain visible in the block label. The identical logic guards both inventories; technologies never trigger it in this release (max 4), so their presentation is byte-for-byte the previous behaviour.

## Exact files changed

1. `Site/src/pages/fields/[id].astro` — three hunks only: (a) Iteration-148 frontmatter comment; (b) Methods block: `slice(0, 5)` visible list + conditional `<details>` disclosure with `slice(5)` when `> 5`; (c) Technologies block: identical guarded logic. Item markup (link + short scope phrase), count labels, §D/§E mention paragraphs, anchors (`#explore-records`, `#open-questions`) and all other blocks unchanged. This file already carried I138/I145 hunks, which are untouched.
2. `Reports/ITERATION_148_F08_RELATIONSHIP_INVENTORIES/README.md` — this report.

No canonical data, builder, generated data (`field_guides.json` not regenerated), or any other page was changed.

## Before / after presentation

**Before** (any field, e.g. FLD-EN-01): "11 registered:" followed by all 11 method links with scope phrases inside the collapsed records panel.

**After** (FLD-EN-01, verified in browser):

```
11 registered — first 5 in register order (not a relevance ranking):
• [first 5 method links with scope phrases]
▸ Show all 11 registered methods        ← native disclosure, 6 further links when opened
```

Fields with ≤5 methods render exactly as before ("N registered:" + full list, no disclosure). Technologies render exactly as before on every field in this release (≤4).

## Relationship preservation counts

Scripted check over **all 67 built field pages** against `field_guides.json` (registered `<ul>` lists inside `#explore-records`): method and technology link **sequences identical in count and order** to the source data on every field (370 method + 108 technology links preserved); visible subset equals `slice(0, 5)`; disclosure present iff methods > 5 (35 fields); "(not a relevance ranking)" note present iff > 5. Navigation validator link total unchanged at 132,120 (no link added or removed).

## Build, regression, navigation, and browser validation

| Check | Result |
| --- | --- |
| Production build (`npm.cmd run build`) | **PASS** — 3,022 pages |
| `validate_navigation_integrity.py` | **PASS** — 132,120 static links, 0 broken; 3,019 search records, 0 broken |
| `regression_current.py` | **PASS** — 27/27 (incl. R00b release integrity, R09 derived field-document set) |
| Representative field pages (browser) | Short: FLD-SE-01 (4 methods/2 techs — all visible, no disclosure). Medium: FLD-TF-01 (6 methods — 5 visible + 1 in disclosure; 3 techs). Long: FLD-EN-01 (11 methods — 5 visible + 6 in disclosure, label "Show all 11 registered methods"; 4 techs). Zero-technology: FLD-RE-06 ("None registered for this field." unchanged) |
| Disclosure interaction | Keyboard: summary focused + Enter opens the disclosure (desktop). Touch/click: tap opens it at 390px. Native `<details>` semantics, no custom JS |
| Layouts | Desktop 1280×900 and mobile 390×844: no horizontal overflow (`scrollWidth` 375 ≤ 390 on mobile) on representative pages |
| Console | **0 errors** on all visited pages (served under the correct app base path) |

## I137–I147 preservation checks

- **I137/I145 (questions):** question pages/Explorer untouched by I148 (diff is pre-existing I137/I145 hunks only); `#open-questions` anchor verified present on representative field pages; I145 status note still renders under that heading.
- **I138 hierarchy:** `#field-document` still precedes the collapsed `#explore-records` panel (verified by DOM position on FLD-EN-01); all I138 anchors preserved.
- **I140 determinism:** builder and generated inputs untouched (no diff to `build_website_data.py` beyond its pre-existing I143 state; `field_guides.json` unchanged) — slicing is template-only over the same deterministic data, and regression R09 passes.
- **I141 navigation/Taxonomy:** navigation validator PASS; taxonomy file/code untouched by I148.
- **I142 faculty:** faculty pages/code untouched; regression R06/R06b PASS.
- **I143 hygiene:** built FLD-EN-01 page scanned — 0 Persian-script characters; new wording is plain English with no internal codes or IDs beyond existing counts.
- **I144 Compare:** compare page/script untouched by I148; regression PASS.
- **I146/I147 semantics:** canonical docs (`STATUS_SEMANTICS.md` Stage 18, `DATA_DICTIONARY.md` §3, manifest pair, `meta.json`) untouched by I148 (their diffs are the I147 ones); R00b PASS confirms the I147 hashes still verify.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); no commit, push, staging or deployment; no force/reset/clean operations.
- Tracked modifications: **26** (the pre-existing I137–I147 set; I148's hunks are inside the already-modified `Site/src/pages/fields/[id].astro`, so the count is unchanged).
- Total `git status --porcelain -uall` lines: **364** (26 modified + 338 untracked, the last being this report). All unrelated untracked files preserved.
- Local validation server (temp junction root, PID-tracked) stopped and verified exited; temp files removed.

**Stop condition:** F-08 implemented and validated. Await explicit approval before commit, push, deployment, or F-09.
