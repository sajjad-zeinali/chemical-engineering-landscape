# Changelog

All notable changes to the public website and snapshot are recorded here.
Scientific-data changes are released as immutable, checksummed content
releases (see `Data/Releases/`); published releases are never edited.

## Iteration 15 — scientific content integrity and reader experience (2026-12-17)

Presentation-layer fixes on top of the unchanged authoritative dataset
(`CONTENT-RELEASE-1.7`, 133/133 checksums verified). No release record,
claim status, researcher attribution or relationship was changed; items
that need authoritative data are listed in the Iteration 15 report for the
next internal release.

### Methods, technologies and counts

- Field pages now separate **registered** method/technology relations from
  methods/technologies **named in Section D/E of the field document**
  (derived mechanically from explicit IDs). 27 fields have no registered
  `uses_method` relations although their documents name methods; the pages
  previously said only "No method relation is registered."
- Method pages state definition completeness (22 of 56 methods carry a
  definition in Release 1.7); technology pages state that no technology
  entry carries a description (0 of 14). Nothing was invented to fill gaps.
- Claim/source counts now use one labelled definition everywhere: linked =
  direct + subfield claims (e.g. FLD-EM-01: 9 + 3 = 12 claims, 4 + 2 = 6
  sources, previously 9/4 in one panel and 12/6 in another). Truncated
  lists say "Showing X of Y".

### Reading experience

- Every field page opens with a **Beginner summary** condensed from the
  document's own Section A (111–240 words, nothing added), before counts
  and the full document. The researcher evidence table is collapsible.
- Learning-pathway sentences no longer break where citations were stripped
  ("in /" remnants repaired), and validated record IDs in field documents
  (`FLD-…`, `TOP-…`, `QST-…`, `MTH-…`, cross-references) are now links.
- Duplicate related-field entries (symmetric pairs recorded both ways) are
  deduplicated.

### Evidence and scope honesty

- **Verification-depth legend** (Evidence Explorer, claim pages, About):
  921 of 1,000 claims rest on registry metadata only; 17 of 516 sources
  record a full-text check. Metadata checks are no longer presentable as
  full-text verification.
- The one **UNSUPPORTED** trend signal (TRD-0009) is separated and hidden
  by default on the Trends page; weakly supported signals are labelled.
  Trends are renamed "qualitative signals" (no "global" claim), and scope
  wording distinguishes the international-discipline taxonomy from the
  three-Iranian-university faculty dataset (UT, SUT, AUT).
- Future-dated publications (six 2027 records, incl. PUB-0003) now display
  their recorded publication status ("Online-first / issue year not a
  confirmed publication year") instead of a bare future year.
- Researcher pages show the recorded signal basis behind each tier
  (publication-title hits, core-area and declared-area corroboration);
  108 of 150 PRIMARY links rest on a single publication-title hit.
- Taxonomy and subfield pages state the classification principle and that
  the 301 subfields are indicative names, not documented fields.

### Validation

- Production build: 2,962 pages. `validate_website.py`: 123,322 internal
  links checked, 0 broken; new Iteration 15 checks pass. The one remaining
  error is the pre-existing frozen-file checksum mismatch (unchanged).
- `Scripts/regression_iteration_15.py` recomputes every count definition
  above from Release 1.7 independently — all checks pass.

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
