# Chemical Engineering Research Landscape — Static Website

> Developer/build document for the website in this directory. For a general introduction to the project, start with the repository-root `README.md`.

English-language static site built **only** from `Data/Releases/CONTENT-RELEASE-1.7/` (`CONTENT-RELEASE-1.7`), with `PHASE3-FREEZE-2026-12-12` retained solely as an immutable provenance baseline. No backend, no database, no runtime external API, no authentication, no telemetry. The build verifies all 133 release checksums and the release manifest self-hash before reading any content.

## Prerequisites

- Node.js v24+ and npm (`cmd /c npm.cmd` on this Windows machine; the `npm.ps1` shim is blocked by execution policy).
- Python 3.11+ for the data/verification scripts.

## Build

From the project root:

```bat
python Scripts/verify_freeze_checksums.py
python Scripts/build_website_data.py
cd Site
cmd /c npm.cmd install
cmd /c npm.cmd run build
cd ..
python Scripts/validate_website.py
```

The build fails in `verify_freeze_checksums.py` if any authoritative frozen input differs from its SHA-256. It does not silently substitute another version.

## Local preview

```bat
cd Site
cmd /c npm.cmd run dev
```

Open the URL printed by Astro (base path `/che-research-landscape/`). For a production-build preview:

```bat
cmd /c npm.cmd run preview -- --port 4321
```

## Deploy

Upload the contents of `Site/dist/` to any static host. Keep the `base` value in `astro.config.mjs` consistent with the hosting path; for a domain root, set `base: '/'`. No environment secrets or server code are required.

## Data flow

- Sole authoritative current data: `Data/Releases/CONTENT-RELEASE-1.7/` (all JSON/JSONL, 67 field Markdown documents, audit overlay, status vocabulary and manifest).
- Phase 3 freeze under `Data/` and field documents under `Global_Research_Taxonomy/` are **not read** by the generator; they remain immutable provenance.
- `Scripts/build_website_data.py` verifies the release manifest, then creates derived inputs in `Site/src/data/`, derived Markdown in `Site/src/content/fields/`, and `Site/public/search-index.json`. Counts are recomputed (claim–source pairs = 1,302; tiers = 150/214/124).
- Two deterministic derived views are added because the release stores only canonical facts: a per-institution field-link map (from the canonical link table) and a compatibility alias for the coverage-definition key. Neither edits the release.
- One front-matter scalar in a corrected field document contains a colon-space sequence that `js-yaml` parses as a mapping; the build script quotes that scalar in the **derived copy only**. Release source files are never edited.
- `Site/src/data/website-data-manifest.json` checksums every derived input. `Scripts/validate_website.py` verifies the derived manifest.

## Sections

| Route | Content |
|---|---|
| `/` | Overview with verified counts and scope limits |
| `/taxonomy/` | 9 domains, 67 fields, search + domain/status filters |
| `/fields/<FLD-ID>/` | Full scientific field document (equations rendered with KaTeX), questions, mapped faculty, related records |
| `/faculty/` · `/faculty/<ID>/` | 101 professors with tiered field mappings, publications and source links |
| `/institutions/` | UT/SUT/AUT coverage with explicit reconciled definitions |
| `/trends/` · `/trends/<TRD-ID>/` | 22 qualitative trend signals with sources and limitations |
| `/evidence/` | Sources, claims, topics, questions, methods, technologies, relations, contradictions, sentinels (paginated; shards in `public/evidence-data/`) |
| `/questions/` | Research Question Explorer: 406 registered questions filterable by domain/field/status/field method/technology |
| `/datasets/` | CSV/JSON/BibTeX downloads generated into `public/downloads/` by the builder, with licence information |
| `/sources/`, `/publications/`, `/topics/`, `/questions/<id>/`, `/methods/`, `/technologies/` | Entity detail pages (publications/sources offer copy-ready BibTeX/citations; record pages carry “Report a correction”) |
| `/search/` | Client-side search over 2,959 build-time records from release 1.7 via a small manifest + lazily loaded per-type shards in `public/search-index/` |
| `/sitemap.xml`, `/robots.txt` | Generated endpoints derived from `site` + base path (Iteration 14) |
| `/about/` | Authority policy, freeze metadata and mandatory disclosures |

## Components and conventions

- `src/layouts/BaseLayout.astro` — dark theme, sticky navigation, skip link, breadcrumbs, footer.
- `src/components/` — reusable cards, badges, limitation panels, coverage bars and related-record lists.
- `src/styles/global.css` — design tokens, responsive layout, WCAG-oriented contrast, reduced-motion support.
- Internal links use `import.meta.env.BASE_URL` with a normalized trailing slash.
- Status labels, evidence tiers and sentinels are rendered verbatim from the data; no gap is hidden.

## Adding or updating content

Update the authoritative dataset first, re-run the Phase 1–3 validation, create a documented new content release (releases are immutable; record corrections in the new release's correction history), then re-run the website pipeline. Never edit derived `Site/src/data/` files directly as a source of truth.

## Known limitations

- A knowledge graph was intentionally omitted; a list-based related-records view is provided on every field page.
- Evidence Explorer tables are paginated: the HTML contains only the first page of each long section (~150 KB total, budget < 400 KB enforced by `validate_website.py`); further records load from compact JSON shards via "Show more" or filters. Full records are also reachable through search and detail pages.
- Search downloads only a ~2.5 KB manifest on load; per-type record shards load lazily on first use. The Research Question Explorer server-renders all 406 question cards for filterability (~480 KB HTML).
- Trend data is qualitative; no charts implying global growth or popularity are generated.
- Stage 6 browser/responsive/accessibility results and remaining limitations are recorded in `Reports/WEBSITE_AUDIT_RELEASE_1_2/`.
