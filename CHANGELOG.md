# Changelog

All notable changes to the public website and snapshot are recorded here.
Scientific-data changes are released as immutable, checksummed content
releases (see `Data/Releases/`); published releases are never edited.

## Iteration 14 — research-platform website improvements (2026-12-17)

Presentation-layer improvements on top of the unchanged authoritative
dataset (`CONTENT-RELEASE-1.7`). No scientific records, claims or
verification statuses were changed.

### Performance

- **Evidence Explorer**: HTML reduced from 2,389,688 bytes to ~150 KB by
  server-rendering only the first page per section and loading JSON shards
  (`evidence-data/*.json`) on demand for “Show more” and filters. No record
  was removed; totals remain stated per section.
- **Search**: the single 2.36 MB `search-index.json` was replaced by a
  ~2.5 KB manifest plus compact per-record-type shards (1.69 MB total)
  that load lazily — one shard for a typed search, all shards only when a
  query needs them. Index content verified record-for-record identical to
  the previous file (2,959 records). This also fixed the institution
  filter, which previously read a non-existent `uni` key (entries store
  `unis`) and therefore could never match.
- **Explore**: the 3.47 MB discovery index is now compact (2.37 MB) and is
  fetched lazily when a trail is started, not on page load.
- Performance budgets are now enforced by `Scripts/validate_website.py`
  (Evidence HTML < 400 KB, search manifest < 50 KB).

### Discovery & navigation

- Primary navigation adds **Research questions**, **Trends** and
  **Institutions** (previously footer-only); homepage is reorganised around
  four tasks: discover a field, find researchers, identify research
  questions, inspect/export evidence.
- **Research Question Explorer** (`/questions/`): search and filter all
  406 registered questions by domain, field, status, field method and
  field technology, with explicit “registered ≠ validated gap” guidance.
- **Explore** starting-point picker is staged (record type → filtered
  record) instead of one select with ~1,000 options across six types.
- **Field pages** open with a “Quick orientation” summary (subfields,
  topics, methods, technologies, questions, mapped researchers, suggested
  exploration path) and a print/PDF button before the full document.
- **Researchers** index gains confidence, attribution-status and
  publication-coverage filters; researcher pages expose recorded
  university/Scholar/ORCID profile links where present.

### Evidence utilities & downloads

- Publication pages offer copy-ready **BibTeX** generated only from
  recorded metadata (DOI only where `REAL_DOI`; authorship status kept in
  the entry note). Source pages offer a plain-text citation.
- **Datasets & exports** page (`/datasets/`) links build-generated CSV,
  JSON and BibTeX downloads (taxonomy, sources, claims with audit status,
  questions, publications, validated faculty–field links, trends) with
  licence/attribution information.
- Record pages carry a **“Report a correction”** link prefilled with the
  record ID, page URL and release (see `CONTRIBUTING.md`).

### SEO & accessibility

- Canonical URLs, Open Graph/Twitter metadata, generated `sitemap.xml`
  (2,961 URLs) and `robots.txt`, plus conservative JSON-LD (WebSite +
  SearchAction and Dataset on the home page; BreadcrumbList from page
  crumbs). The 404 page is `noindex` branded.
- New controls are labelled native elements with `aria-live` result
  counts; print stylesheet added. No WCAG conformance claim is made (no
  manual screen-reader session yet).

## CONTENT-RELEASE-1.7 — current authoritative data (unchanged)

- 9 domains · 67 fields · 301 indicative subfields · 101 researchers ·
  219 publications · 516 sources · 1,000 claims · 1,302 claim–source links ·
  406 research questions · 22 trend signals.
- Checksummed release in `Data/Releases/CONTENT-RELEASE-1.7/`; the freeze
  `PHASE3-FREEZE-2026-12-12` is retained as provenance.

## Initial public snapshot — Release 1.6 baseline

- First public snapshot of the website and research data with split
  licensing (MIT / CC BY 4.0 / CC0), GitHub Pages deployment via
  GitHub Actions, and checksum-gated data generation.
