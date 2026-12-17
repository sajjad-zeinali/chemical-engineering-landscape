# Implemented Improvements — Iteration 9

All changes are in site templates/CSS/JS under `Site/src/`. **No file under
`Data/Releases/` or `Site/src/data/` was modified**, and the data builder was not
re-run (validator confirms derived data 95/95 checksums unchanged). No dependencies
added. 21 files edited, listed at the end.

## By theme

### 1. Navigation & naming (B3)
`BaseLayout.astro`: header "People"→"Researchers"; footer labels aligned to the header
(Guided Discovery→Explore, Fields & taxonomy→Fields, Evidence Explorer→Evidence,
About & limitations→About). Page titles/H1s/crumbs aligned: Taxonomy Explorer→Fields /
"Research fields"; Faculty Explorer→Researchers; Research Explorer→Search (title, H1,
crumb, and every "open in the Research Explorer" link in trends/sources/faculty/explore).

### 2. Search landing & keyboard order (B1, B2, B12) — `search/index.astro`
- No-query/no-filter landing now renders the guidance state with three example buttons
  (polymer / heat transfer / enzyme) that run real searches.
- One-character queries render "Keep typing" (0 cards) instead of the whole index.
- Count line explains the state ("Type to search — or choose a record type or domain…").
- `autofocus` removed from the query input.
- Browse-by-filter behaviour preserved (`?type=field` → 67 results; verified).

### 3. Field-page hierarchy (B4) — `fields/[id].astro`
Re-sequenced blocks (see D2 in `INFORMATION_ARCHITECTURE_DECISIONS.md`): contents and
document first, stats after the document (label "Mapped faculty links"→"Mapped researcher
links"), orientation/evidence/limitations after. Orientation intro wording updated
(document is now *above*); topic descriptions truncate at 160 chars; orientation
questions are now links with the statement first and the ID demoted.

### 4. Fields page & homepage wayfinding (B10)
- `taxonomy/index.astro`: "Jump to a domain" index (9 anchor links) above the filters.
- `index.astro`: hero audience sentence; researcher stat sub "at three Iranian
  universities"; domain cards list three example field names; "field browser" wording
  retired ("Browse the fields", "see its fields").

### 5. Record-page context & titles (B7, B8)
- `topics/[id].astro`, `questions/[id].astro`: taxonomy breadcrumbs (Fields → domain →
  field → topic). Question H1 is now the statement (`.claim-statement` sizing); the
  duplicated lede was removed.
- Name/statement-first `<title>`s in fields, subfields, topics, questions, claims,
  sources, methods, technologies, publications, trends, faculty detail.

### 6. Researchers (B6) — `faculty/index.astro`, `faculty/[id].astro`
Cards show up to three field **names** (+N more) instead of IDs; field names join the
card search text; heading/intro now say Researchers / three Iranian universities and
warn that absence reflects coverage. Detail crumb/title aligned ("Researchers", person
name). Subfield page heading "Faculty mapped…"→"Researchers mapped in the parent field".

### 7. Guided discovery (B5) — `explore/index.astro`
"Filter starting points" text box above the entry select; live-hides non-matching
options/optgroups (hidden + display) and reports "N of 853 shown". Error-state wording
updated to the canonical labels.

### 8. Evidence Explorer (B11) — `evidence/index.astro`
Start-here guidance paragraph (field page → claim → contradictions); legend `<details>`
now opens by default; evidence/DOI filter options show human label + code.

### 9. Correctness & polish (B9, B13)
- `about/index.astro`: authority release and counts bound to `meta` (no more "1.2").
- `global.css`: chip dismiss buttons 24→36 px; `.domain-section` scroll-margin for
  anchor jumps under the sticky header; domain-index styles.
- `404.astro`: added "Browse research fields" route.

## Files changed (21)

```
Site/src/layouts/BaseLayout.astro
Site/src/styles/global.css
Site/src/pages/index.astro
Site/src/pages/search/index.astro
Site/src/pages/explore/index.astro
Site/src/pages/evidence/index.astro
Site/src/pages/taxonomy/index.astro
Site/src/pages/fields/[id].astro
Site/src/pages/subfields/[id].astro
Site/src/pages/topics/[id].astro
Site/src/pages/questions/[id].astro
Site/src/pages/claims/[id].astro
Site/src/pages/sources/[id].astro
Site/src/pages/methods/[id].astro
Site/src/pages/technologies/[id].astro
Site/src/pages/publications/[id].astro
Site/src/pages/trends/[id].astro
Site/src/pages/faculty/index.astro
Site/src/pages/faculty/[id].astro
Site/src/pages/about/index.astro
Site/src/pages/404.astro
```

(Layout + stylesheet + 19 page templates. No data or content files.)
