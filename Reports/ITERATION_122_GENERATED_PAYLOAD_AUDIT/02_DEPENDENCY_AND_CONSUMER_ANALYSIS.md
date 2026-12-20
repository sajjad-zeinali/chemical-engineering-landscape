# 02 — Dependency and Consumer Analysis

Per-group consumers (traced in I117/I120/I121 inventories and re-verified against the current tree).
"Build" = Astro build-time; "Runtime" = browser fetch from the deployed Pages `dist/`; "CI" = GitHub Actions.

| Group | Runtime consumer | Build consumer | CI/validation consumer | If absent at build time |
|---|---|---|---|---|
| `src/data/*.json` (28 data files) | none directly (baked into HTML at build) | **Astro page imports** (29 files imported ≥1×; I117 census) | `validate_website.py` + regressions read several directly; manifest inventoried by validators | **Loud failure**: unresolved imports abort `astro build` |
| `src/data/website-data-manifest.json` | none | none | `validate_website.py`, `regression_iteration_101.py` (integrity inventory) | Validators fail (missing inventory) — loud |
| `public/search-index*` | Search page lazy fetch (I121 F-3) | copied to `dist/` verbatim | `validate_website`, regressions check shards | **Silent**: build succeeds, runtime 404 → "Index unavailable" |
| `public/compare-index*` | Compare page fetch | copied to `dist/` | same validators | Silent at build; runtime error panel + Retry |
| `public/discovery-*` | Explore lazy fetch | copied to `dist/` | `validate_discovery_relationships.py` | Silent at build; runtime unavailable message |
| `public/evidence-data/` | Evidence page lazy fetch | copied to `dist/` | `validate_website` | Silent at build; per-section load failure notes |
| `public/tier3-contexts.json` | Search enhancement fetch | copied to `dist/` | gloss validators | Silent; notes absent |
| `public/downloads/` | Datasets page links (`base + 'downloads/'…`, site-relative) | copied to `dist/` | `validate_website` checks datasets | Silent at build; broken download links (404) |
| `public/favicon.svg` | browser tab icon | copied to `dist/` | — | cosmetic |
| `content/fields/*.md` | none directly (rendered pages) | **Astro content collection** (`content.config.ts` glob) → field pages | `validate_website` page/link checks catch missing pages | Empty collection → field pages vanish; validators fail loudly on page/link counts |
| `content/guides/*.md` | none directly | content collection → guide pages | same | Guide pages vanish; validators fail |

**CI/deploy independence:** `.github/workflows/pages.yml` runs `python Scripts/build_website_data.py`
(step order 31 → `npm ci` → `npm run build` → validators → upload `Site/dist`). The deployed artifact
is `dist/` only; tracked copies in `Site/public`/`src/data` play **no role** in deployment beyond being
overwritten by the builder minutes earlier. Untracking therefore cannot break CI deploy *provided the
builder step stays* (it is the canonical-data checksum gate — removing it would be a governance regression,
not proposed anywhere here).

**Local-dev asymmetry (the one real hazard):** `src/data` absence fails loudly, but `public/` absence
fails silently at runtime. Any untracking must therefore ship a fail-fast guard — e.g. an npm
`prebuild` check that `website-data-manifest.json` exists (or an Astro config assertion) — so
`npm run build` without the builder aborts instead of producing a hollow site. `CONTRIBUTING.md`
already prescribes builder-first, but a guard converts convention into enforcement.

**Reproducibility:** deterministic given the release (I80 determinism evidence tracked in
`Reports/ITERATION_80…/evidence/`; re-proven I118 175/176 and I119 176/176 byte-identical).
Single exception: manifest `generated` date field (build date). No hand-edits exist to lose
(CONTRIBUTING forbids them; I118–I121 diffs confirm builder-only mutation).
