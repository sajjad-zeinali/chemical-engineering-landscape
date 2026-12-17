# Recommended Public Repository Structure — Iteration 11.1

Proposed tree for the first public snapshot. **No restructuring performed** —
current layout already matches; exclusions handled by `.gitignore` + owner
scope choices at publication time.

```
README.md  .gitignore  .nvmrc
LICENSE / DATA-LICENSE / NOTICE     ← owner-approved at publication (NOT created)
CONTRIBUTING.md                     ← optional (content in Iter.11 README_AND_DOCUMENTATION §3/4)
PROJECT_MASTER_PLAN.md  RESEARCH_METHODOLOGY.md  GLOBAL_CHE_TAXONOMY_DESIGN.md
DATA_AND_WEBSITE_ARCHITECTURE.md  FACULTY_DATA_INTEGRATION_PLAN.md
DECISIONS_AND_OPEN_QUESTIONS.md  RISKS_AND_QUALITY_CONTROL.md
Data/
  DATA_DICTIONARY.md  EVIDENCE_AUTHORITY_POLICY.md  PHASE3_DATA_FREEZE_MANIFEST.json
  config/ derived/ faculty/ publications/ registry/ taxonomy/ trends/
  Releases/CONTENT-RELEASE-1.1 … 1.4/   (immutable history — keep)
  Releases/CONTENT-RELEASE-1.5/         (AUTHORITATIVE)
Global_Research_Taxonomy/  Faculty_Research_Mapping/  Research_Trends/   [B: owner scope]
Scripts/                               [A: all builders/validators]
Site/
  astro.config.mjs                     [A: owner sets site/base at publish — see Pages guide]
  package.json  package-lock.json  tsconfig.json  README.md (updated 11.1)
  src/  public/                        [A]
  # excluded: node_modules/ dist/ .astro/
Reports/
  [B groups per REPORTS_PUBLICATION_ASSESSMENT.md]
  PRODUCT_IMPROVEMENT_ITERATION_11/  PRODUCT_IMPROVEMENT_ITERATION_11_1/
  # excluded: **/_scratch*/ **/_working*/ **/_external_cache.json
```

## Inclusion/exclusion checklist (for publication step)

- [ ] Licence files added per D1 choice (code + data/content + NOTICE)
- [ ] `astro.config.mjs` `site`/`base` set from confirmed repo name (Pages guide Cases A/B)
- [ ] `git init`; `git status` reviewed — confirm `node_modules/`, `dist/`, scratch excluded
- [ ] Secret scan (e.g. gitleaks) on first commit tree
- [ ] Faculty free-text glance + endorsement disclaimer if owner approves (B-review)
- [ ] Reports scope applied (final/summarized in; scratch/caches out)
- [ ] Root README licence line updated from "under review" to chosen terms
- [ ] Optional: `CONTRIBUTING.md` promoted from Iter. 11 draft; `.github/workflows` Pages workflow added (Iter. 11 design sketch)
- [ ] Tag first public release (e.g. `v1.5-website` or owner's scheme) — owner decision
