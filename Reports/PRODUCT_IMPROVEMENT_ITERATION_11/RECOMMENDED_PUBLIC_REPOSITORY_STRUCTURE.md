# Recommended Public Repository Structure — Iteration 11

**Recommendation only.** Nothing was moved, renamed, or deleted. The future
public snapshot should mirror the current tree minus Category 3 material
(see `GITHUB_READINESS_ASSESSMENT.md`).

## Proposed tree

```
README.md                  ← NEW (root, this iteration)
.gitignore                 ← NEW (root, this iteration)
.nvmrc                      ← NEW (Node 24 pin)
LICENSE*                   ← OWNER DECISION (not created; may be split files)
CONTRIBUTING.md            ← optional, from README_AND_DOCUMENTATION.md §4
PROJECT_MASTER_PLAN.md
RESEARCH_METHODOLOGY.md
GLOBAL_CHE_TAXONOMY_DESIGN.md
DATA_AND_WEBSITE_ARCHITECTURE.md
FACULTY_DATA_INTEGRATION_PLAN.md
DECISIONS_AND_OPEN_QUESTIONS.md
RISKS_AND_QUALITY_CONTROL.md
Data/
  DATA_DICTIONARY.md
  EVIDENCE_AUTHORITY_POLICY.md
  PHASE3_DATA_FREEZE_MANIFEST.json     ← provenance baseline (immutable)
  config/ derived/ faculty/ publications/ registry/ taxonomy/ trends/
  Releases/
    CONTENT-RELEASE-1.1/ … 1.4/        ← immutable history (keep)
    CONTENT-RELEASE-1.5/               ← AUTHORITATIVE current release
Global_Research_Taxonomy/              ← provenance field docs (owner choice)
Faculty_Research_Mapping/              ← 2 rationale docs
Research_Trends/TREND_SYNTHESIS.md
Scripts/                               ← builder + validators (keep all)
Site/
  astro.config.mjs                     ← set base/site to real repo subpath
  package.json / package-lock.json     ← keep ("private": true is fine)
  tsconfig.json
  README.md                            ← UPDATE owner-approved (stale: says 1.2)
  src/ (components, content/fields, data, layouts, pages, plugins, scripts, styles)
  public/ (favicon.svg, search-index.json, discovery-index.json)
  # EXCLUDE: node_modules/, dist/, .astro/  (gitignored)
Reports/
  PRODUCT_IMPROVEMENT_ITERATION_11/    ← this iteration (publish)
  … earlier iteration reports …        ← owner decides depth/screenshots
  # EXCLUDE: **/_scratch*/ **/_working*/ **/_external_cache.json (gitignored)
```

## Decisions embedded in this proposal (owner to confirm)

1. **Keep all releases 1.1–1.5 in-repo.** They are small (~1 MB/release of
   JSON), immutable, and the correction-history chain is part of the
   project's scientific credibility. Dropping history would weaken, not
   simplify, the public story.
2. **Commit generated site data** (`Site/src/data/`, `Site/src/content/`).
   The builder is deterministic and checksum-gated, so committed derived
   data is tamper-evident against the release manifest — and casual
   visitors can build without Python. Document regeneration in README
   (already done).
3. **Exclude scratch/working/cache material** via `.gitignore` patterns
   already written; files remain untouched locally.
4. **No restructuring.** Directory names, release immutability, and the
   authoritative-vs-derived split stay exactly as-is. Any cleanup is a
   separate, owner-approved iteration.

## Sizes (measured this iteration)

| Area | Size | Notes |
|---|---|---|
| `Data/` | 41.9 MB | incl. all releases |
| `Reports/` | 51.2 MB | incl. screenshots + caches to exclude |
| `Site/src/` + `Site/public/` | ~8 MB | source + generated indexes |
| `Scripts/` | 0.2 MB | |
| `Global_Research_Taxonomy/` | 1.1 MB | |
| `Site/node_modules/` | 141 MB | **exclude** (reinstall via `npm ci`) |
| `Site/dist/` | 43.8 MB | **exclude** (regenerate via build) |
