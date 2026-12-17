# Implementation Report — Product Improvement Iteration 2

**Date:** 2026-12-14
**Verdict:** `PASS_WITH_QUALIFICATIONS`

## 1. Scope and safeguards

Work was confined to the website project (`Scripts/build_website_data.py`, `Site/`) and this report directory. The authoritative release `Data/Releases/CONTENT-RELEASE-1.2/` was read only; its 133 file checksums and self-hash were verified before and after generation. Freeze checksums (109/109), all Phase 1–3 validators and the 22 release regression checks still pass. No database, backend, external service, tracking, authentication, new dependency or deployment was introduced. No Git repository exists in this workspace, so provenance is recorded with SHA-256 hashes in `CHANGE_MANIFEST.json`.

## 2. What was built

The former "Search" page is now a **Research Explorer** at the same `/search/` route, with the visible navigation label renamed. All existing query parameters (`q`, `type`, `status`) are still accepted; `status` is treated as a legacy alias for evidence status.

### Searchable categories (12, all verified in-browser)

| Category | Records | Canonical destination |
|---|---|---|
| Domain | 9 | `taxonomy/#<id>` |
| Field | 67 | `fields/<id>/` |
| Subfield | 301 | Parent `fields/<id>/` (no subfield route exists) |
| Research topic | 248 | `topics/<id>/` |
| Research question | 406 | `questions/<id>/` |
| Researcher (faculty) | 101 | `faculty/<id>/` |
| Publication | 219 | `publications/<id>/` |
| Research trend | 22 | `trends/<id>/` |
| Scientific claim | 1,000 | `evidence/?q=<id>&entity=claims` (no claim detail route) |
| Source / reference | 516 | `sources/<id>/` |
| Method | 56 | `methods/<id>/` |
| Technology | 14 | `technologies/<id>/` |

Earlier search indexed 1,658 records and omitted claims and subfields entirely. The unified index contains 2,959 records.

### Search behaviour

- Case-insensitive, punctuation- and hyphen-tolerant normalisation; partial substring matching.
- Multi-term queries require every term to appear somewhere in the record, then rank exact title > title-start > title-contains > context > body > ID.
- Exact identifier queries (e.g. `FLD-SE-01`, `CLM-SE00004`) receive a large boost; IDs are never rendered as the primary result title.
- Results are grouped by entity type with visible per-group counts, a total count, and an explicit truncation note after 200 shown records.
- Distinct empty states: ready-to-explore, keep-typing, no-matches (with a reset action), and index-unavailable.
- Filter-only browsing is supported: choosing a type or domain without typing returns records.

### Facets

Basic controls: query, record type, research domain. Progressive disclosure: "Advanced filters" contains institution, evidence status, confidence level, publication authorship status and DOI status. Advanced controls are hidden automatically when the selected record type has no such metadata. Active filters appear as removable chips via the Iteration 1 `filter-ui.ts` layer; Reset and chip "Clear all" clear everything.

### Shareable URL state

Keys: `q`, `type`, `domain`, `uni`, `evidence`, `confidence`, `authorship`, `doi`. Text typing is debounced (350 ms) before `history.pushState`; select changes push immediately; initial load uses `replaceState`. `popstate` restores all controls and re-renders. Unknown values are ignored gracefully (selects fall back to empty); the legacy `status` parameter maps to `evidence`.

### Discovery and evidence integration

Validated relationships are shown inside each result card (sources, fields, researchers, publications, topics, claims, trends) and as restrained "Continue exploring" panels on field, faculty, trend and source detail pages. Claim results link to sources; source results link to claims; field results link to the existing faculty explorer filter. Statuses are shown verbatim with code and human label. Placeholder/unverified DOIs are never turned into links. PUB-0113 retains "Attribution unverified — no active researcher link is shown"; TRD-0009 retains `UNSUPPORTED`; partially supported claims are not upgraded; evidence-gap claims are labelled as such. The Evidence Explorer remains standalone and now links to the Research Explorer.

## 3. Defects found and fixed during QA

1. Chips were not rendered for state restored from a URL, because the page set select values without notifying the shared chip layer. The explorer now dispatches synchronising events while its own handlers are suppressed.
2. The domain facet read a singular `domain` key after the index had switched to plural `domains`, so domain filtering silently matched nothing. Fixed; combined-filter tests now pass.
3. Browser test expectations were corrected for a method query that matched no method and for a filter removal that legitimately left one result; no product change was needed for those two cases.

## 4. Testing summary

| Check | Result |
|---|---|
| `python Scripts/build_website_data.py` | 133/133 release checksums verified; 2,959 index records |
| `npm run build` | Complete; 1,658 pages, 0 errors |
| `verify_freeze_checksums.py` | 109 verified, 0 problems |
| `validate_website.py` | 0 errors, 0 warnings; 1,658 pages; 31,770 internal links, 0 broken |
| `regression_1_2.py` | 22/22 pass |
| `validate_phase1.py` / `phase2` / `phase3` | 0 errors, 0 warnings each |
| Headless Chrome visits | 9/9 HTTP 200; 0 console errors; 0 failed non-icon requests |
| Searchable categories | 12/12 pass |
| Functional checks | 36/36 pass (filters, chips, URL, Back/Forward, negatives, canonical navigation, discovery links) |
| Responsive overflow | 9/9 at 1440×900, 820×1180, 390×844 |

`astro check` was not run: it still requires installing `@astrojs/check` and `typescript`, which the no-new-dependencies rule excludes. Astro's build already type-transformed the new script successfully.

## 5. Limitations and deferred work

- Result display is capped at 200 records with an explicit note; very broad queries do not render every match.
- Subfield results open the parent field page, not a dedicated subfield anchor; claim results open the Evidence Explorer rather than a claim detail page. Neither route exists today.
- Filter-only search does not yet show facet counts per option; it only hides inapplicable facets.
- All field→publication discovery is a labelled two-hop derivation via mapped researchers, not a direct authoritative link.
- No saved searches, personalisation, semantic/AI ranking, public API or backend. Iteration 3 has not been started and nothing was deployed.
