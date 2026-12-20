# Data and Website Architecture

**Status:** Proposed architecture for a static, data-driven knowledge site. No website code has been written in this planning stage.

---

## 1. Design constraints and principles

- Static website, English, minimal modern dark mode, local structured data, **no backend, no online database**.
- The data model must keep the conceptual dimensions separate (`GLOBAL_CHE_TAXONOMY_DESIGN.md`, §2) while remaining maintainable in flat files.
- All displayed claims and numbers must come from validated data files; the site is a *view* of the research, not a source of it.
- Few file formats, stable IDs, validation before build, graceful degradation (if a chart or graph is unavailable, the underlying text/table remains usable).
- Runtime available: **Python 3.11.15 + openpyxl 3.1.5**, **Node v24.18.1**, **npm 11.16.0** (via `cmd /c npm.cmd`; the `npm.ps1` shim is blocked by local execution policy — use `cmd /c` when installing/building). Nothing needs installing during planning.

## 2. Entity model

### 2.1 Core entities

| Entity | ID prefix | Key fields | Notes |
|---|---|---|---|
| Domain | `DOM-xx` | `id`, `name`, `description`, `order` | 9 proposed domains |
| Field | `FLD-xxx` | `id`, `domain_id`, `name`, `aliases[]`, `definition`, `scope`, `boundaries`, `source_ids[]`, `taxonomy_version` | Main content unit |
| Subfield | `SUB-xxxx` | `id`, `field_id`, `name`, `aliases[]`, `definition`, `source_ids[]` | Internal structure |
| Topic | `TOP-xxxx` | `id`, `field_ids[]`, `name`, `description`, `question_ids[]`, `source_ids[]` | May span fields |
| Question | `QST-xxxx` | `id`, `topic_id`, `statement`, `status` (`OPEN`/`PARTLY_ADDRESSED`), `source_ids[]` | Unresolved-problem register |
| Method | `MTH-xxxx` | `id`, `name`, `kind` (`experimental`/`computational`/`analytical`/`theoretical`/`data-driven`), `aliases[]`, `definition` | Method ≠ field |
| Technology | `TEC-xxxx` | `id`, `name`, `category`, `description`, `trl` (with source), `source_ids[]` | Equipment/artefact |
| Process | `PRC-xxxx` | `id`, `name`, `sector`, `description`, `source_ids[]` | Industrial plant-scale operation |
| Application | `APP-xxxx` | `id`, `name`, `sector`, `description`, `source_ids[]` | Use case/value |
| Publication | `PUB-####` | `id`, `title`, `year`, `journal`, `doi` (or `DOI_NOT_AVAILABLE`), `url`, `authors[]`, `type`, `source_id`, `topic_ids[]` | Reuse parent `PUB-####` IDs where identical |
| Faculty | `FAC-xxx` | `id` (parent `UT-001` etc.), `name`, `university_id`, `rank`, `department`, `profile_url`, `scholar_url`, `orcid`, `status` | Identity only; derived from parent |
| University | `UT`, `SUT`, `AUT` | `id`, `name`, `country` | Minimal |
| Source | `SRC-####` | `id`, `tier` (S1–S8), `title`, `author_or_org`, `year`, `doi`, `url`, `access_date`, `publisher`, `locator`, `verification_status`, `aliases[]` (parent IDs) | Registry; every claim resolves here |
| Claim | `CLM-#####` | `id`, `target_id`, `claim_type`, `statement`, `source_ids[]`, `locator`, `confidence`, `contradiction_ids[]`, `extraction_date` | Append-only JSONL |
| Faculty–field link | (edge) | `faculty_id`, `field_id`, `tier`, `confidence`, `evidence_strength`, `evidence[]`, `rationale`, `unresolved[]` | Primary/secondary/occasional |
| Trend signal | `TRD-xxxx` | `id`, `field_id`/`topic_id`, `indicator`, `dimension`, `value`, `unit`, `window`, `source_ids[]`, `claim_id`, `collection_date` | Dimension-labelled |
| Opportunity | `OPP-xxxx` | `id`, `topic_id`, `dimension`, `assessment`, `evidence[]`, `status` (`DOCUMENTED`/`SPECULATIVE`) | No final ranking in planner stage |
| Glossary term | `GLT-xxxx` | `id`, `term`, `definition`, `aliases[]`, `source_ids[]` | Terminology consistency |

### 2.2 Relationship types (edge list)

Stored as `Data/registry/relations.jsonl`, one edge per line:

`from_id | relation | to_id | evidence[] | confidence | notes`

Canonical relations:

- `subset_of` — subfield → field; topic → field.
- `related_to` — symmetric field ↔ field (cross-listed; primary home recorded in `notes`).
- `uses_method` — field/topic/faculty-publication → method.
- `employs_technology` — topic/process → technology.
- `implemented_as` — technology → process.
- `serves_application` — process/technology → application.
- `studied_by` — field/topic → faculty (via faculty–field link edge).
- `evidenced_by` — any claim-bearing entity → source/claim/publication.
- `supports` / `contradicts` — claim ↔ claim (contradiction register).
- `maps_to` — parent cluster/`C01–C16` → field/method (crosswalk).

### 2.3 Identifier rules

- Prefix + zero-padded number; never reuse an ID after deletion; keep deleted IDs as tombstones in a `retired_ids` list.
- Renames keep the ID and add an alias; merges map the old ID to the new one.
- Slugs for URLs are derived from canonical names but stored explicitly so renaming a title does not break links.
- Parent IDs (`UT-001`, `PUB-0001`, `PP-SRC-…`) are retained as aliases in the crosswalk.

## 3. File formats and layout

| Format | Use | Reason |
|---|---|---|
| **Markdown + YAML front matter** | Long-form field/subfield content (`Global_Research_Taxonomy/fields/FLD-xxx.md`) | Readable, versionable, renders in GitHub, supports intro/advanced sections and diagrams' captions |
| **JSON** | Entities, relationships, faculty/publication/trend data, config, vocabularies | Machine-readable, typed enough, fetched/imported at build time, no parser surprises |
| **JSONL** | Append-only claim log and edge log | Safe incremental writes, easy validation and diffing |
| **CSV** (optional, limited) | Simple indicator tables if spreadsheet editing is valuable | Must have a documented schema and be converted to JSON at build time |

Proposed tree (retaining the eight existing directories):

```
Data/
  config/            # vocabularies.json, site.json, validation schema
  raw-reference/     # manifest.json + pointers to parent paths (no master DB copies)
  derived/           # extraction output only; reproducible from Scripts/
  registry/          # sources.json, claims.jsonl, relations.jsonl, id_crosswalk.json
  taxonomy/          # domains.json, fields.json, subfields.json, methods.json, technologies.json
  faculty/           # faculty.json, faculty_field_links.json
  publications/      # publications.json, publication_links.json
  trends/            # trend_signals.json, opportunity_records.json
  opportunities/     # assessment framework and notes
Scripts/             # extract_parent.py, validate_data.py, build_search_index.py
Site/                # static site source (Astro)
Reports/             # phase reports, QA, validation
```

`Personal_Research_Exploration/` remains empty by design. Files are never created as empty placeholders for future deliverables.

## 4. Content document template (Markdown front matter)

```yaml
id: FLD-SE-05
title: Membrane Separations
domain: DOM-SE
fields: [FLD-SE-05]
subsections: [overview, fundamentals, methods, technologies, industrial, research_questions, limitations, future, literature]
taxonomy_version: 1.0
last_reviewed: YYYY-MM-DD
source_count: n
status: DRAFT | REVIEWED | FROZEN
```

Body sections follow the D1 template (`Reports/PLANNING_BASELINE_2026-12-12/PROJECT_MASTER_PLAN.md`, §4). Inline claims use `[CLM-00123]` markers resolved by the site's "show evidence" component. Diagrams are stored as static SVG/PNG in `Site/public/diagrams/` with captions and source IDs.

## 5. Validation (before build)

`Scripts/validate_data.py` must fail the build on:

1. Missing or duplicate IDs; dangling `*_id` references.
2. Claims with no source; sources missing `url`/`type`/`access_date` (or a documented `DOI_NOT_AVAILABLE`).
3. Faculty primary link without publication-backed evidence; blacklisted personalized columns present in derived data.
4. Taxonomy version mismatch between content front matter and `Data/config/`.
5. Chart source values not found in `Data/trends/`.
6. Invalid evidence-class or method-kind values.

A human-readable validation report is written to `Reports/WEBSITE_VALIDATION_REPORT.md`.

## 6. Website architecture

### 6.1 Technology stack recommendation

**Recommended: Astro (static output) + TypeScript islands, Markdown content collections, lightweight client-side search and charting.**

Rationale: the site is content-heavy and read-mostly; Astro renders Markdown collections to static HTML and ships minimal JavaScript by default; interactive parts (search, filters, charts, optional graph) can be small islands. It builds to a plain `dist/` folder deployable anywhere. Node/npm are already available.

Alternatives considered and not recommended as first choice:
- **Vite + React + TypeScript SPA:** flexible, but adds client-side routing and a larger JS bundle for a mostly-documentary site; requires a custom Markdown pipeline.
- **Plain HTML/JS:** lowest dependency footprint, but manual templating becomes error-prone with many entities and cross-links.
- **Heavyweight CMS / backend:** violates the static/no-backend requirement.

No dependency is installed at planning time. When implementation is authorized, use `cmd /c npm.cmd ...` for installs/builds on this machine.

### 6.2 Application structure

```
Site/
  astro.config.mjs        # static output, base path
  src/
    content/              # Markdown field/subfield documents (or symlink/copy from Global_Research_Taxonomy)
    data/                 # build-time imports from ../Data
    layouts/              # BaseLayout, EntityLayout, ContentLayout
    components/           # SearchBox, FilterPanel, EvidenceDrawer, Chart, GraphView, Breadcrumbs
    pages/
      index.astro         # landing + entry points
      fields/[id].astro    # field and subfield pages
      topics/[id].astro
      methods/[id].astro
      technologies/[id].astro
      applications/[id].astro
      faculty/[id].astro   # professor profile + field links + publications
      universities/[id].astro
      publications/[id].astro
      sources/[id].astro   # source registry view
      trends.astro
      opportunities.astro
      search.astro
    scripts/              # client TS for search/filter/charts
  public/diagrams/
```

A build-time step copies or imports research Markdown into `src/content`; there is a single source of truth (the research directory) to avoid duplicated content.

### 6.3 Data loading

- `import data from '../../Data/...'` (Astro/JSON import) at build time; no runtime fetch to a database.
- A generated `search-index.json` (id, title, type, tags, plain-text body) is emitted by `Scripts/build_search_index.py` and consumed by the client search.
- All filters operate on the prebuilt index/entity arrays in the browser.

### 6.4 Search and filtering

- **Global search:** title/tag/full-text over the build-time index; results grouped by entity type (field, subfield, topic, method, technology, faculty, publication).
- **Facets:** field/domain, subfield, university, faculty, research topic, method kind, technology, application, publication year, evidence strength, source tier.
- Filter state is reflected in the URL query string so views are shareable and bookmarkable.
- "Professor → field" and "field → professor" are the same edge queried in both directions; no separate index is maintained.

### 6.5 Navigation model

- Breadcrumbs on every entity page: Domain → Field → Subfield → Topic.
- "Related" panels generated from `relations.jsonl`, grouped by relation type with a plain-language label (e.g., "uses methods", "related fields", "documented applications").
- "Show evidence" control beside claims/numbers opens a drawer with source metadata and a link.
- Persistent side navigation for domains and entity-type indices; keyboard-accessible skip link.

### 6.6 Visualization strategy

Charts are generated **only** from validated data in `Data/trends/` and `Data/faculty/`:

- Field/subfield coverage overview (treemap or grouped bar) — from field/subfield records.
- Faculty–field link matrix (heatmap) — from `faculty_field_links.json`; cells show evidence strength, not quality.
- Publication timeline by field/year — from `publications.json`.
- Trend dimension radar/bar — each axis explicitly labelled (scientific momentum, technology maturity, industrial demand, unresolved challenges, feasibility/data availability); values cite `TRD` IDs.
- Technology maturity bands — only where a TRL/source exists; otherwise "not documented".

Use a small charting library or hand-written SVG; prefer simple, accessible, text-labelled charts over decorative visuals. No chart implies a personal ranking.

**Knowledge graph (optional, deferred decision):** a force-directed graph of field–topic–method–technology–faculty–publication edges may be added only if the validated edge set is dense enough to make it informative. It must have filters, a legend, and a list/table fallback; if those cannot be provided, omit it. It is never required for understanding the content.

### 6.7 Source-link handling

- DOI → `https://doi.org/{doi}`; non-DOI sources use their stored URL.
- Show source tier, year, access date and verification status in the evidence drawer.
- Broken/unresolvable links are flagged by a link-check script and reported, not silently hidden.
- `DOI_NOT_AVAILABLE` is displayed as such, never as a blank or invented identifier.

### 6.8 Responsive design and accessibility

- Dark theme by default, minimal palette; ensure WCAG AA contrast for text and interactive elements.
- Semantic HTML headings, landmarks, skip link, visible focus states, keyboard-operable filters and drawers, ARIA labels for controls and charts, `prefers-reduced-motion` support, descriptive alt/caption text for diagrams.
- Layout adapts from mobile to wide desktop; tables have a scrollable/wrapped fallback.

### 6.9 Deployment and maintainability

- Build output: `Site/dist/` (static files only).
- Deploy to any static host (GitHub Pages, Netlify, or a local static server); configure `base` path in `astro.config.mjs` per host. No environment secrets, no server code.
- `Site/README.md` documents: local preview, build, validation step, deployment steps, how to add a field document, how to update data, and how IDs work.
- Maintenance is data-first: updating a field means editing Markdown/JSON and re-running validation + build, not editing UI code.

## 7. Relationship to other deliverables

- D1 content → Markdown collections + taxonomy JSON.
- D2 → faculty/publication JSON + faculty–field edges.
- D3 → trend/opportunity JSON + charts.
- D4 → no implementation now; the same entity/edge model can carry a future `portfolio_*` entity without schema redesign.
