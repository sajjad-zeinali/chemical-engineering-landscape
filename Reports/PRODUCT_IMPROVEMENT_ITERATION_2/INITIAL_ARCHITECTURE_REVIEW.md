# Initial Architecture Review — Product Improvement Iteration 2

**Date:** 2026-12-14
**Status:** Pre-implementation review and plan. Written before any file was edited in this iteration.

## 1. State of the site

- No Git repository is present (`git status` reports "not a git repository"), so provenance is recorded with SHA-256 hashes in `CHANGE_MANIFEST.json` and the existing release/derived-data manifests.
- Iteration 1 delivered a shared design system in `Site/src/styles/global.css`, an additive active-filter chip layer in `Site/src/scripts/filter-ui.ts`, field-page "On this page" navigation, and a local rehype heading-ID plugin. These are reused, not replaced.
- The site remains Astro 5, `output: 'static'`, `base: '/che-research-landscape'`, no adapter, no backend.

## 2. What exists today

### Search
- `Site/src/pages/search/index.astro` fetches one prebuilt `Site/public/search-index.json` (1,658 records, ~678 KB) and filters it client-side.
- Query parameters `q`, `type`, `status` are written with `history.replaceState` and restored on load.
- Index types: source 516, question 406, topic 248, publication 219, faculty 101, field 67, method 56, trend 22, technology 14, domain 9.
- **Claims (1,000) and subfields (301) are not indexed at all.** Domain titles are rendered as `DOM-RE Reaction Engineering and Catalysis`, i.e. an internal ID leads the title. Relevance is a flat substring match; no ranking, grouping counts, or discovery links exist.

### Evidence Explorer
- `Site/src/pages/evidence/index.astro` renders independent, filterable sections for sources, claims, topics, questions, methods, technologies, relations, contradictions and sentinels, with status badges from `StatusBadge.astro` and `audit_semantics.json`.
- It already provides claim→source visibility, DOI statuses and qualification labels. It must remain usable on its own.

### Data available for relationships (all from the authoritative release)
- `links.json`: 488 validated faculty↔field links with tier and confidence.
- `publinks.json`: 234 publication↔faculty links; exactly one is `UNVERIFIED_ATTRIBUTION` / excluded from active statistics (PUB-0113 ↔ SUT-019).
- `relations.json`: 585 field-origin edges (`related_to`, `uses_method`, `serves_application`, `employs_technology`, `implemented_as`, `subset_of`) to FLD, MTH, TEC, TOP, SUB, APP and PRC targets.
- `claims.json`: 1,000 claims with `source_ids` (1,301 links; 16 claims deliberately have none) and targets FLD (839), SUB (143), TOP (18).
- `topics.json`: 248 topics with `field_id`, `question_ids` and `source_ids`.
- `trends.json`: 22 qualitative signals with `domain_id`, `field_ids` and `source_ids`.
- `sources.json`: 516 sources with `fields`, tier and DOI status.
- `audit_semantics.json`: claim status (693 qualified, 291 partial, 9 unverifiable, 7 unsupported), authorship status, trend classification (one `UNSUPPORTED`: TRD-0009).

## 3. Constraints that shape the design

- No new dependency: the explorer is plain TypeScript in an Astro `<script>`, using the existing `filter-ui.ts` chip layer.
- One prebuilt local index fetched once; no network search, no backend, no per-keystroke data loading.
- All status labels must preserve scientific qualifications; no upgrade of partial/unsupported/unverified records.
- Only routes that exist may be linked. There is **no** `/claims/`, `/subfields/`, `/apps/` or `/processes/` route, so claim results link to the canonical Evidence Explorer view and subfield results link to their parent field page.
- Field→publication is a **derived two-hop** relationship (field→faculty via `links.json`, faculty→publication via active `publinks.json`). It will be labelled as such wherever shown; no direct relationship is invented.

## 4. Implementation plan

1. **Extend the deterministic generator** `Scripts/build_website_data.py` so `search-index.json` gains claims and subfields plus compact filter/discovery fields (`domains`, `unis`, `evidence`, `confidence`, `authorship`, `doi`, `tier`, `rels`, `sub`, `href`). Keep ordering deterministic and cap text/relationship lists. Do not touch the release.
2. **Replace `Site/src/pages/search/index.astro` with the Research Explorer** at the same route (preserving `q`/`type`/`status` parameters and adding new ones). Implement: normalised partial matching, relevance ranking, grouped results with counts, status badges, discovery links, empty states, debounced `pushState` URL state, `popstate` restore, and Clear all.
3. **Reuse the design system**: add restrained result-card styles to `global.css`; keep `filter-ui.ts` unchanged except for `data-filter-label` attributes on controls; respect reduced motion and focus states.
4. **Add cross-links** using the existing `Related.astro` component on field, faculty, trend and source detail pages, pointing into validated Explorer queries. Add a reciprocal link from the Evidence Explorer to the Research Explorer. Rename only the visible navigation label from "Search" to "Research Explorer"; keep the `/search/` route.
5. **Document** index schema, relationship provenance, URL format, performance and test results in the seven required reports.
6. **Test**: regenerate data, build, run all validators and regression, then headless-browser tests for every entity category, partial/case-insensitive search, combined filters, individual chip removal, Clear all, URL persistence/refresh/Back/Forward, no-result states, evidence qualifications (PUB-0113, TRD-0009, partially supported claims), desktop/tablet/mobile overflow and console errors.

## 5. Deliberate non-goals

No accounts, bookmarks, saved searches, semantic/AI search, recommendations, public API, backend, external service or new routing framework. Iteration 3 is not started by this work.
