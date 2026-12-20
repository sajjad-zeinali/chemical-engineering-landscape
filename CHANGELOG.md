# Changelog

All notable changes to the public website and snapshot are recorded here.
Scientific-data changes are released as immutable, checksummed content
releases (see `Data/Releases/`); published releases are never edited.

## CONTENT-RELEASE-1.12 — controlled public transfer (2026-12-20, local only)

The public candidate now integrates `CONTENT-RELEASE-1.12` (public copy:
`Data/Releases/CONTENT-RELEASE-1.12/`, 125 files transferred under the
fail-closed contract in `Scripts/transfer_release_1_12.py`; internal manifest
SHA-256 `409fd521…c9a6`). This release is built internally from pristine
`CONTENT-RELEASE-1.11` (`7c19042e…f9a`, preserved unchanged): adjudicated
public amendments I73–I97 are adopted as correction entries, and the Stage-4
remediation packages are applied — notably the two P1 attribution corrections
(SUT-016/PUB-0106-0107 and SUT-010/PUB-0097 ledgers demoted/excluded with
provenance preserved), registration of MTH-061…066 (MD/MC/GCMC/DFT/COSMO-RS/SAFT),
TEC-002 definition harmonisation, and trend maturity qualifications
(TRD-0009/0010/0011/0012/0018). Counts: 521 sources · 1,005 claims · 893 relations ·
66 methods. Topic-description rewrites from the public tree were not adopted
(deferred proposal). This transfer is local only: nothing was committed, pushed,
or deployed; the live site continues to serve the 1.11 build until the owner publishes.

## CONTENT-RELEASE-1.11 integration — local publication candidate (2026-12-18, local only)

The public candidate now integrates `CONTENT-RELEASE-1.11` (public copy:
`Data/Releases/CONTENT-RELEASE-1.11/`, 125 files under the controlled transfer
boundary; eight builder-unread provenance files remain excluded) with
`EDUCATIONAL-LAYER-1.2` (44 labelled entries, 22 guides). Website data is
generated from the 1.11 copy by the checksum-gated builder (2,989 pages;
2,985 search records; 1,001 claims / 519 sources / 875 relations).
Publication notes are presented without internal workflow tags while
preserving scientific substance, dates and qualifications; dead
verification links are suppressed; faculty coverage follows verified
(publication-count) evidence, with unverified attributions retained only as
labelled legacy provenance and never upgraded. This entry describes local
preparation only: the candidate had not been committed, pushed or published
when written, and the live deployment continues to serve
`CONTENT-RELEASE-1.7` until the owner publishes it.

## Iteration 24 — controlled integration of Educational Layer 1.1 (2026-12-17, local only)

The independently audited EDUCATIONAL-LAYER-1.1 (Iteration 23:
APPROVED_WITH_EXPLICIT_INTEGRATION_CONDITIONS) is integrated under its
public integration contract, without changing any CONTENT-RELEASE-1.7
record and without publishing. 28 promoted entries and 16 fragment drafts
now appear as labelled educational explanations on their existing
method/technology pages; 22 guides (7 worked examples shown as 8 units,
8 comparisons, 6 pathways) are reachable from `/guides/`, from those pages,
from field pages (57/67 fields gain an "educational explanations connected
to this field" section), and through Search (new Guide record type plus
educational text in method/technology records). The six deferred concepts
receive no educational content. Caveats for TEC-002/TEC-008/TEC-010 render
adjacent to their statements; synthetic example values stay labelled as
teaching assumptions. Public package `EDUCATIONAL-LAYER-1.1-PUBLIC`
v1.1.0 (`Site/src/data/educational-layer-1.1.json`) with fail-closed
transfer/validation scripts (`Scripts/transfer_educational_layer_1_1.py`,
`Scripts/validate_educational_layer.py`) and a transfer manifest under
`Data/EducationalLayer/`. Full record:
`Reports/ITERATION_24_CONTROLLED_INTEGRATION.md`. Nothing was committed,
pushed or deployed.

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
