# Chemical Engineering Research Landscape

An evidence-based, browsable map of chemical engineering research: a taxonomy of
research fields, the questions and methods within them, the researchers who work
in them, and the sources that support every claim.

This repository contains the research data, the validation tooling, and the
static website that presents them. Everything you see on the website can be
traced back to a versioned, checksummed data release.

## Who this is for

- Prospective MSc and PhD students exploring research directions in chemical
  engineering
- Researchers looking for adjacent fields, methods, or collaborators
- Anyone who wants to see *why* the site says what it says: every statement is
  linked to a source record with a verification status

## What you can explore

The website is a fully static site (no accounts, no tracking, no server-side
code) with 3,022 pages generated from the current data release
(`CONTENT-RELEASE-1.12`):

- **Fields** — 67 field documents across 9 domains, each covering scope,
  key questions, methods, technologies, mapped researchers, and related
  records. Equations are typeset with KaTeX.
- **Taxonomy browser** — the full domain → field → subfield structure with
  search and filters.
- **Researchers** — 101 faculty profiles with tiered field mappings
  (Primary / Secondary / Occasional), filterable by university (University
  of Tehran (UT), Sharif University of Technology (SUT) and Amirkabir
  University of Technology (AUT)), field, confidence, attribution and
  publication coverage; recorded public profile links (university, Scholar,
  ORCID) where present.
- **Research Question Explorer** — all 406 registered research questions,
  filterable by domain, field, status, and field methods/technologies,
  each linked to its topic, sources and field-mapped researchers.
  Registered questions are explicitly distinguished from validated gaps.
- **Datasets & exports** — the underlying structured records as CSV, JSON
  and BibTeX downloads (taxonomy, sources, claims, questions,
  publications, faculty–field links, trends) with licence information.
- **Institutions** — coverage across three universities, with definitions
  stated explicitly.
- **Trends** — 22 qualitative trend signals, each with sources and stated
  limitations. No charts imply global growth rates that the data do not support.
- **Evidence explorer** — sources, claims, topics, open questions, methods,
  technologies, relationships, and known contradictions/gaps, all browsable
  and cross-linked in paginated sections that load records on demand.
- **Search** — client-side search over 2,985 records with type, domain and
  status filters. The index is split into per-type shards behind a small
  manifest and loads lazily, so the search page downloads almost nothing
  until a query needs records.
- **Guides** — 22 short worked examples, comparisons and learning pathways
  attached to the methods, technologies and fields they explain. Worked
  examples use illustrative teaching values, clearly labelled as such; they
  are not measurements. Educational explanations are labelled by evidence
  basis (promoted entries rest on textbook synthesis; fragment drafts are
  drafts), and six concepts deliberately carry no educational panel.
- **Guided exploration** — staged starting points (domain, field, topic,
  researcher, trend, question) followed by validated connections only.

## How the taxonomy is organised

Chemical engineering research is organised hierarchically:

```
Domain (9)
└── Field (67)
    ├── Indicative subfields (301)
    ├── Research topics (248)
    ├── Open questions (406)
    ├── Methods (66) and technologies (14)
    └── Mapped researchers and publications
```

Every entity — field, topic, question, researcher, publication, source,
claim — has a stable identifier and typed relationships to other entities, so
you can move from a field to its questions, to the researchers working on
them, to the publications behind them, to the claims those publications
support.

## How faculty research mapping works

Each researcher–field link carries an evidence tier:

- **PRIMARY** — the researcher's work is centred in this field
- **SECONDARY** — a substantial, established part of their work
- **OCCASIONAL** — occasional or emerging involvement

There are 488 faculty–field links in total (147 Primary, 217 Secondary,
124 Occasional). Tiers describe the *strength of recorded evidence for the
link*, not a judgement of importance. PRIMARY rests on a recorded
publication-title match, usually with declared-area or core-area
corroboration — and the base can be thin: 106 of the 147 PRIMARY links rest
on a single publication-title hit in their recorded signals. Each researcher
page shows the signal counts, confidence and attribution status behind every
mapping so readers can judge the basis themselves, including records whose
attribution is explicitly unverified and excluded from publication counts.
Fields with no mapped researchers are shown as such — gaps are displayed,
never hidden. Research mappings are based on the cited sources and available
public information. They do not imply endorsement, collaboration,
supervision, or approval by the listed researchers or their institutions.

The faculty/publication dataset covers three Iranian universities only
(UT, SUT, AUT); the disciplinary taxonomy itself draws on international
literature. Absence of a mapping means no evidence was recorded here, not
that a researcher does not work in a field.

## Claims, sources, and verification

The site distinguishes four things that are often blurred together:

- a **claim** — a specific statement the project makes
- a **source** — the publication or record behind it (521 sources, each with
  bibliographic metadata and a DOI where one exists: 378 with a recorded
  DOI, 138 recorded as DOI_NOT_AVAILABLE and 5 as DOI_NOT_VERIFIED)
- a **verification status** — how thoroughly the source was checked.
  Depth matters and is shown per claim: 922 of 1,005 claims rest on
  registry (bibliographic) metadata only — checked metadata, not a full-text
  re-read — and only 23 of 521 sources carry a verification string recording
  a full-text check. Metadata verification must not be read as full-text
  verification.
- **limitations and contradictions** — known weaknesses, disagreements
  between sources, and evidence gaps, shown alongside the claims they affect

Claim–source links (1,310 in the current release) make the chain auditable:
from any statement, you can reach the source it rests on and see exactly how
much verification stands behind it. Bibliographic metadata only is stored —
no abstracts or full texts are reproduced.

## Authoritative data vs. website presentation

This distinction is the core design rule of the project:

- **Authoritative records** live in `Data/Releases/CONTENT-RELEASE-1.12/`
  (the public copy of the current release; 125 files, SHA-256 manifest in
  `RELEASE_MANIFEST.json`, with the transfer record in
  `Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json`). Releases are immutable
  and checksummed. Corrections are never edited into a published release;
  they appear in a new release with a documented correction history.
- **Educational explanations** (the 44 labelled entries and 22 guides) are a
  separate synthesis layer (`EDUCATIONAL-LAYER-1.2`), attached to — never
  substituted for — the authoritative records. Their evidence basis is shown
  next to each explanation, worked-example numbers are illustrative teaching
  values, and no educational text upgrades a verification or attribution
  status.
- **The website** (`Site/`) is a *presentation layer*. Its data files are
  generated from the current release by `Scripts/build_website_data.py`,
  which verifies every release checksum before reading anything and aborts
  on any mismatch. Derived files are never edited by hand as a source of truth.
- The frozen Phase 3 baseline (`PHASE3-FREEZE-2026-12-12`) is retained purely
  as provenance and is not read by the website generator.

If the website and the release ever disagree, the release is right and the
website must be regenerated.

> **Deployment note:** this repository describes the website built from
> `CONTENT-RELEASE-1.12` (3,022 pages), which is published: the live
> GitHub Pages deployment at
> <https://sajjad-zeinali.github.io/chemical-engineering-landscape/> serves
> the `CONTENT-RELEASE-1.12` build (pushing `main` rebuilds and redeploys
> via GitHub Actions); always check the release and content named in the
> site footer before citing a page.

## Scope and limitations

- Faculty mapping covers three institutions; absence of a mapping means
  "no evidence recorded", not "does not do this research".
- Trend signals are qualitative syntheses of source material, not
  bibliometric measurements.
- Verification status varies by source and is shown per record; treat
  lightly-verified claims accordingly.
- The taxonomy is a structured interpretation of the field, versioned and
  open to correction through the release process — not a claim of universal
  consensus on how chemical engineering should be classified.

## Accessibility

The site has been verified for keyboard navigation (complete tab walks,
visible focus indicators, working skip link) and inspected through the
browser accessibility tree (landmarks, headings, control names, and status
badges that expose explanations to assistive technology as button
disclosures usable by keyboard and touch). Contrast ratios and 320 px
reflow were checked, and automated scans report no violations on sampled
pages.

A manual screen-reader session (e.g. NVDA) has **not yet been completed**,
so no WCAG conformance claim is made. Details and remaining limitations are
documented in `Reports/PRODUCT_IMPROVEMENT_ITERATION_10/`.

## Building the website locally

### Prerequisites

- **Node.js 24+** and npm (a lockfile is committed; `npm ci` reproduces the
  exact dependency tree)
- **Python 3.11+** for the data-generation and validation scripts

No environment variables, secrets, accounts, or network services are needed
to build. All data is local.

### Steps

From the repository root:

```bash
# 1. Verify the frozen baseline inputs (optional but recommended)
python Scripts/verify_freeze_checksums.py

# 2. Generate website data from the current release (Release 1.12)
python Scripts/build_website_data.py

# 3. Install dependencies and build
cd Site
npm ci
npm run build

# 4. Validate the built site (pages, links, derived-data checksums)
cd ..
python Scripts/validate_website.py
```

Step 4 currently reports one pre-existing mismatch in a frozen historical
register file (drifted in an earlier snapshot, unrelated to the website data,
which the builder verifies against the Release 1.12 manifest); see
`Reports/WEBSITE_VALIDATION_REPORT.md` for the exact result.

> **Windows note:** if PowerShell blocks the `npm.ps1` shim, run npm via
> `cmd /c npm.cmd <command>` instead (e.g. `cmd /c npm.cmd run dev`).

### Run locally

```bash
cd Site
npm run dev        # development server (Astro)
npm run preview    # preview the production build
```

The site is built under the base path configured in `Site/astro.config.mjs`
(`base: '/che-research-landscape'`). If you deploy to a domain root, set
`base: '/'`; for a GitHub Pages *project* site, set `base` to
`'/<repository-name>'` so links resolve correctly under the subpath.

## Repository layout

| Path | Contents |
|---|---|
| `Data/Releases/` | Immutable, checksummed content releases. Public copies present here: 1.1–1.7, 1.11, 1.12 (releases 1.8–1.10 were internal-only scientific iterations never adopted by the website; see `Reports/ITERATION_100_VALIDATOR_MANIFEST_AUDIT/`). **1.12 is the website's current authoritative release** (public copy: `CONTENT-RELEASE-1.12/`). |
| `Data/registry/`, `Data/taxonomy/`, `Data/faculty/`, `Data/publications/`, `Data/trends/` | Canonical Phase 3 records (provenance baseline) |
| `Site/` | Astro static website source (`src/`, config, lockfile) |
| `Site/src/data/`, `Site/src/content/` | Generated website inputs — regenerated by the builder, never hand-edited |
| `Scripts/` | Data builder and validators (`build_website_data.py`, `validate_website.py`, `verify_freeze_checksums.py`) |
| `Reports/` | Audit and iteration reports, including accessibility and validation evidence |
| Root `*.md` | Project methodology, taxonomy design, and architecture documents (planning baseline archived in `Reports/PLANNING_BASELINE_2026-12-12/`) |

## Documentation

- `DATA_AND_WEBSITE_ARCHITECTURE.md` — data flow and system architecture
- `RESEARCH_METHODOLOGY.md` — how research records were produced and checked
- `GLOBAL_CHE_TAXONOMY_DESIGN.md` — taxonomy design rationale
- `Reports/PLANNING_BASELINE_2026-12-12/` — original planning baseline (master plan, decisions register, faculty integration plan, risks/QC), archived
- `Data/DATA_DICTIONARY.md`, `Data/EVIDENCE_AUTHORITY_POLICY.md` — record
  definitions and evidence/authority rules
- `Reports/PRODUCT_IMPROVEMENT_ITERATION_11/` — GitHub-readiness,
  reproducibility, security, and licensing assessments for public release
- `Reports/PRODUCT_IMPROVEMENT_ITERATION_14/` — Iteration 14 research-platform
  report: performance measurements, new capabilities, validation results
  and remaining limitations

## Contributing changes

Website presentation changes and scientific-data changes follow different
rules — see [`CONTRIBUTING.md`](CONTRIBUTING.md) for the correction pathway
(record-page “Report a correction” links prefill record ID, page URL and
release), the review process, and the policies above. In short: presentation
fixes can be made in `Site/` directly; scientific corrections must go
through a new dated content release with a correction-history entry, never
by editing a published release or the generated website data. Notable
changes are listed in [`CHANGELOG.md`](CHANGELOG.md). No fixed update
cadence is promised; releases are published when reviewed corrections
accumulate into a validated set.

## Licence

Licensing is split by material type (see `LICENSE`, `LICENSE-CONTENT`,
`LICENSE-DATA`, and `NOTICE`):

- **Code** (website source, build/validation scripts): MIT License.
- **Original prose and documentation**: CC BY 4.0.
- **Project-authored structured taxonomy and factual datasets**: CC0 1.0,
  to the extent the project owner holds rights to dedicate them.

Bibliographic facts, DOI metadata, and publication titles recorded here do
not transfer ownership of the underlying publications, which remain under
their rights holders' terms; no full text or abstract is relicensed by
inclusion of its metadata. Research mappings are based on the cited sources
and available public information; they do not imply endorsement,
collaboration, supervision, or approval by the listed researchers or their
institutions. See `NOTICE` for the full statement.
