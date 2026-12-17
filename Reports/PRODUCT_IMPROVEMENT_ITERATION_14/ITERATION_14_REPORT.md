# Iteration 14 Report — Research Platform Transformation

**Date:** 2026-12-17 · **Data release (unchanged):** `CONTENT-RELEASE-1.7`
**Live site:** https://sajjad-zeinali.github.io/chemical-engineering-landscape/
**Deployment run:** https://github.com/sajjad-zeinali/chemical-engineering-landscape/actions/runs/50104386294 (success; build + deploy)

This is a website/product-layer iteration. No scientific records, claims,
verification statuses, historical releases or the Phase 3 freeze were
modified (`git diff` against the pre-iteration HEAD shows no changes under
`Data/` and no dependency changes in `Site/package.json` / `Site/package-lock.json`).

## What changed and why

### Performance (highest priority)

Baseline findings from the previous review were verified against the actual
build before changing anything: Evidence HTML was exactly 2,389,688 bytes
locally and live; the search index was a single 2,356,422-byte file fetched
eagerly on every Search page load; the discovery index was 3,469,787 bytes
fetched eagerly on every Explore load.

| Surface | Before | After | Notes |
|---|---|---|---|
| Evidence Explorer HTML | 2,389,688 B (gz 252,367) | **149,644 B (gz 23,334)** · −93.7% raw | Only the first page per section is server-rendered; `evidence-data/*.json` shards load on demand (“Show more” / filters). No record removed; section totals always stated. |
| Search initial payload | 2,356,422 B index downloaded on load | **2,488 B manifest** (gz 878) + 9,297 B page | Per-type shards load lazily: a typed search downloads only that shard (e.g. fields: 105,498 B raw / 23,556 B gz); an all-types query downloads all shards (1,689,736 B raw, −28.3%; gz 315,397 vs 337,537, −6.6% — pretty-printed JSON compresses well, so the main win is lazy loading and parse size). |
| Explore discovery index | 3,469,787 B on every load | **2,370,547 B** (−31.7% raw; gz 227,539 vs 240,477), fetched only when a trail starts or a `?path=` link is opened | Compact JSON; content unchanged. |
| Research Question Explorer page | — (new) | 481,677 B raw / 46,552 B gz | 406 server-rendered cards; acceptable for a listing destination, noted as a future pagination candidate. |

Index equivalence was proven mechanically: the combined shards were compared
record-for-record against the previous single-file index (2,959 records,
**0 content differences** excluding the dropped `href` field — proven exactly
derivable from `type + id` for all 2,959 records — and empty fields).
Budgets are now enforced in `Scripts/validate_website.py`
(Evidence HTML < 400 KB, search manifest < 50 KB, shard counts = manifest total).

Also fixed during this work, with evidence: the Search **institution filter
could never match** — it read a non-existent `uni` key while entries store
`unis`, so the select was populated only with “All institutions”. The manifest
facets (`uni` derived from `unis`) and the matcher now use the correct key.

### Discovery & navigation

- Homepage reorganised around the four visitor tasks (discover a field · find
  researchers · identify research questions · inspect/export evidence) with
  task cards before statistics; hero adds a thesis-question entry point.
- Primary navigation now includes **Research questions**, **Trends** and
  **Institutions** (previously footer-only), plus Datasets in the footer path.
- Explore: the single starting-point select (~1,000 options across six types)
  is replaced by a staged native picker (record type → text filter → record),
  keyboard-operable by construction, followed by the same validated-connection
  trail (domain → field → topic → question → researcher → publication → claim
  → source).
- Field pages now open with counts + a **Quick orientation** panel (subfields,
  topics, methods, technologies, questions, trend signals, mapped researchers,
  suggested exploration path) and a **Print / save as PDF** button, before the
  unchanged long-form scientific document (table of contents retained).
- Researcher index filters by university, field, tier, **confidence**,
  **attribution status** and **publication coverage** (all from the canonical
  link table), with URL-synced state; the tier filter now tests actual
  presence (a researcher with both PRIMARY and OCCASIONAL links matches both).
  Researcher pages expose recorded university-profile, Google Scholar and
  ORCID links where present (46 / 8 / 5 records), labelled “as recorded”;
  no contact details are published and the non-endorsement disclaimer is kept.

### Research questions & thesis discovery

New **Research Question Explorer** (`/questions/`) over all 406 questions:
text search, domain, (domain-dependent) field, status, and field
method/technology filters; each card links to the question, topic and field,
shows registered-source counts, topic claim counts and the number of
researchers mapped to the parent field. Cards and detail pages state plainly
that a **registered question is not a validated gap**, that `OPEN` /
`PARTLY_ADDRESSED` describe collection documentation rather than novelty,
that methods/technologies are field-level relations, and that field-mapped
researchers are not a supervision recommendation. Question detail pages gained
field methods/technologies, topic claims and mapped-researcher sections.

### Evidence utilities, exports and feedback

- Publication pages: copy-ready **BibTeX** generated only from recorded
  metadata (authors split on the recorded `;` separator; DOI only where
  `REAL_DOI`; recorded authorship status preserved in the entry `note`).
  Source pages: plain-text citation from recorded fields (verified DOI link
  only where `REAL_DOI`).
- **Datasets & exports** (`/datasets/`): build-generated CSV/JSON/BibTeX
  downloads (taxonomy, sources, claims incl. audit-overlay status column,
  questions, publications + `.bib` with 215 titled records, faculty–field
  links, trends) with licence/attribution guidance (CC0 data / CC BY prose /
  MIT code; underlying publications stay with their publishers).
- **“Report a correction”** links on field, researcher, publication, source,
  claim, question and topic pages prefill a GitHub issue with record ID, page
  URL and release. `CONTRIBUTING.md` documents the review path (verify against
  sources → accepted corrections ship only in a new checksummed release;
  published releases/freeze never edited; no fixed cadence promised);
  `CHANGELOG.md` records this iteration; the About page summarises the policy.

### SEO, metadata, accessibility

- Canonical URLs from the configured `site` + base path (verified live),
  unique titles/descriptions (existing per-page props), Open Graph/Twitter
  tags, `theme-color`, `noindex` branded 404.
- Dependency-free `sitemap.xml` endpoint (**2,961 URLs**, all on the deployed
  domain, generated from the same data as the pages) and `robots.txt` pointing
  at it; conservative JSON-LD only (WebSite + SearchAction and Dataset on the
  home page; BreadcrumbList derived from actual crumbs). No unsupported claims.
- New controls are labelled native elements with `aria-live` counts, visible
  focus (existing `:focus-visible`), skip link retained, print stylesheet
  added. **No WCAG conformance claim is made**: no manual screen-reader
  (e.g. NVDA) session has been completed yet — that remains the next
  accessibility step (see limitations).

## Validation (targeted, this iteration)

- Builder checksum gate: `CONTENT-RELEASE-1.7` **133/133 files verified** before
  generating anything (also in CI).
- Production build: **2,962 pages** (local + CI).
- `Scripts/validate_website.py`: **116,777 internal links checked, 0 broken**;
  route completeness, shard counts, sitemap domain/uniqueness, robots pointer,
  homepage canonical, and performance budgets pass.
  - One **pre-existing** error remains, unchanged by this iteration (present at
    the pre-iteration HEAD and in the previous successful CI run
    50091536250): the frozen provenance file
    `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` does not match its
    freeze-manifest SHA-256 (committed LF blob, 19,210 B, vs manifest CRLF-era
    expectation, 19,644 B). Its parsed JSON is identical to the Release 1.7
    copy, and the website’s authoritative Release 1.7 gate passes. Simple
    CRLF restoration does **not** reproduce the manifest hash, so no byte
    guessing was attempted and neither the freeze nor the validator’s semantics
    were altered; resolving this needs an owner decision (see Next iteration).
- Local preview smoke test (Astro preview): all new routes, shards and
  downloads returned 200; unknown paths return 404.
- **Live verification after deployment: 17/17 checks passed** (homepage tasks +
  canonical + JSON-LD, Evidence size/mode, sitemap/robots, 406 question cards,
  datasets/BibTeX counts, manifest/facets, per-page BibTeX/correction/orientation/
  profile links, 404).

## Commits & deployment

- `d4da005` perf: shard and paginate search/evidence payloads
- `d934d5f` feat(platform): question explorer, guided discovery, SEO and evidence utilities
- `f45fcb8` docs: Iteration 14 guides, changelog and refreshed validation report
- plus this report commit.
- Push note: the first `git push` attempts failed with HTTP 401 because the
  `gh` credential’s auto-refresh revoked the in-flight token copy between the
  advertisement GET and the receive-pack POST (diagnosed via trace; curl probes
  confirmed the token itself was valid). The push succeeded using a one-shot
  static credential helper returning a single captured token for the whole
  operation; no credential was stored or printed.

## Implemented / partial / deferred

**Implemented:** paginated Evidence (shards), lazy sharded Search (+ institution-filter fix), lazy compact discovery index, performance budgets in CI validation, sitemap/robots/canonical/OG/JSON-LD/noindex-404, primary-nav completion, task-oriented homepage, staged Explore picker, field quick-orientation + print, extended researcher filters + recorded profile links, Research Question Explorer + enriched question pages, BibTeX/citation copying, CSV/JSON/BibTeX downloads page, correction links + CONTRIBUTING/CHANGELOG/About policy, print stylesheet.

**Partially implemented:** Search still downloads all shards (1.69 MB raw) for an
unfiltered-type query (cached thereafter; typed searches stay small);
Explore still fetches one 2.37 MB discovery file on first trail start
(per-type discovery shards deferred); Questions Explorer is one
server-rendered 482 KB page rather than paginated shards; accessibility
improved for new components but without a manual screen-reader pass.

**Deferred:** full Persian/English bilingual interface (architecture below);
binary/segmented search index or server-side search (static hosting);
per-type discovery shards; manual NVDA/JAWS session and any WCAG claim;
owner decision on the pre-existing frozen-file checksum mismatch.

### Future bilingual architecture (deferred, by design)

The data layer is already language-neutral (stable IDs, English release
vocabulary). A sound future implementation is locale routing
(`/` English, `/fa/` Persian) driven by per-locale string catalogs for UI
chrome only, with `lang` attributes, hreflang pairs and localized
sitemaps; scientific terminology would follow a governed bilingual glossary,
faculty names/annotations would stay as recorded in the sources, and no
machine word-for-word translation of field documents would be shipped.
Shipping a partial translation in this iteration was judged worse than
documenting the path.

## Recommended next iteration

1. Owner decision on the frozen checksum mismatch (restore exact bytes from
   the internal provenance copy, or annotate the manifest discrepancy) — then
   consider making `validate_website.py` exit non-zero on errors.
2. Manual screen-reader session (NVDA) over the new interactive pages;
   fix any findings before considering WCAG language.
3. Per-type discovery shards + paginated Question Explorer shards if
   analytics/traces show those payloads mattering.
4. Bilingual (EN/FA) chrome per the architecture above, starting with
   navigation/search/explorer strings and a terminology glossary review.
