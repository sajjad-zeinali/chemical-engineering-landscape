# Public Repository Boundary Assessment — Iteration 11.1

Classification: **A** public by default · **B** public after review ·
**C** internal / potentially private. Nothing was removed or relocated;
this is the recommended boundary for the future public snapshot.

## A — Public by default

| Material | Reasoning |
|---|---|
| `Site/src/` (components, layouts, pages, plugins, scripts, styles), `Site/public/favicon.svg` | Original website code/presentation; favicon owner-confirm (D-sheet) |
| `Site/package.json`, `Site/package-lock.json`, `Site/tsconfig.json`, `Site/astro.config.mjs` (with owner-set `base`/`site` at publish time) | Necessary config/manifests for reproducible builds; lockfile enables `npm ci` |
| `Scripts/*.py` (builder + validators) | Original tooling; no credential refs (Iter. 11 scan); the checksum-gated builder is central to scientific credibility |
| Root `README.md`, `.gitignore`, `.nvmrc` (new in Iter. 11) + root methodology docs (`RESEARCH_METHODOLOGY.md`, `DATA_AND_WEBSITE_ARCHITECTURE.md`, `GLOBAL_CHE_TAXONOMY_DESIGN.md`, `PROJECT_MASTER_PLAN.md`, `DECISIONS_AND_OPEN_QUESTIONS.md`, `RISKS_AND_QUALITY_CONTROL.md`, `FACULTY_DATA_INTEGRATION_PLAN.md`) | Public-facing/explanatory documentation |
| `Data/DATA_DICTIONARY.md`, `Data/EVIDENCE_AUTHORITY_POLICY.md`, `Data/PHASE3_DATA_FREEZE_MANIFEST.json` | Definitions, authority policy, freeze provenance — transparency assets |
| `Data/Releases/CONTENT-RELEASE-1.5/` (+ 1.1–1.4 history), `Data/registry/`, `Data/taxonomy/`, `Data/trends/` | Authoritative taxonomy/data, checksum-immutable; **subject to licence decision (D1)**. History releases small; keep for audit chain |
| Generated inputs `Site/src/data/`, `Site/src/content/fields/`, `Site/public/{search,discovery}-index.json` | Deterministic, tamper-evident against release manifest; enables build without Python |

## B — Public after review

| Material | Review |
|---|---|
| `Data/faculty/` (faculty.json, links, coverage), `Data/publications/` | Professional info only (verified Iter. 11.1: 0 emails/phones); owner glance at free-text (`rationale`, `notes_source`) + endorsement wording — see `FACULTY_AND_PRIVACY_REVIEW.md` |
| Evidence/claim registries (`Data/registry/claims*.jsonl`, `relations.jsonl`, derived evidence files) | Core transparency value; publish with data licence. No abstracts stored (verified) |
| `Reports/` final reports (iteration summaries, independent/post-correction audits, website audit, Iter. 10 accessibility, Iter. 11/11.1) | Credible scientific transparency; exclude scratch/working/cache subdirs — per-group plan in `REPORTS_PUBLICATION_ASSESSMENT.md` |
| Screenshots (`Reports/**/screenshots/`) | Useful QA evidence; owner glance for local paths/UI chrome before publishing |
| `Global_Research_Taxonomy/`, `Faculty_Research_Mapping/`, `Research_Trends/` | Provenance/original docs; publish or summarize — owner scope choice (D-sheet) |
| `Site/README.md` (updated Iter. 11.1) | Developer doc; now accurate — publish |

## C — Internal / potentially private (exclude from public repo)

| Material | Reasoning |
|---|---|
| `Site/node_modules/` (141 MB), `Site/dist/` (43.8 MB), `Site/.astro/` | Reinstallable/regenerable; gitignored |
| `Reports/**/_scratch*/`, `Reports/**/_working*/`, `Reports/**/_external_cache.json` (3.89 MB) | Internal working copies/caches duplicating release data; gitignored patterns already set |
| Material with uncertain rights (any future third-party excerpts/images) | Exclude until rights established (licensing package) |
| Empty dirs `Personal_Research_Exploration/`, `Research_Opportunities/` | Empty; Git ignores them. No action |

## Principle

Publish what makes the science auditable (data, releases, validators,
audit conclusions, methodology). Keep internal what only records *how the
sausage was made* (scratch copies, caches, exploratory working dirs).
