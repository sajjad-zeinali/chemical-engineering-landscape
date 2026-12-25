# Iteration 140 — Governed F-10 Presentation Transform

**Status:** **COMPLETE — F-10 is now durably reproducible from canonical Release 1.12 inputs.**
**Baseline:** `HEAD = b5ae9a1`, `CONTENT-RELEASE-1.12`, I137 and I138 preserved. No commit, push, publish or deploy.

## Root cause and architecture

`CONTRIBUTING.md:54–58` and `.gitignore:58` designate `Site/src/content/fields/*.md` as **generated public copies**, never hand-edited. `Scripts/build_website_data.py:1332–1354` produces them from the checksum-gated canonical release at `Data/Releases/CONTENT-RELEASE-1.12/fields/FLD-*.md` (verified against `RELEASE_MANIFEST.json`), quoting front-matter scalars and applying `_public_body()` provenance hygiene. I138's 812 F-10 prose replacements were applied directly to those derived copies, so any canonical builder run would have reverted all of them (as investigated in I139).

I140 adds the F-10 presentation transform to that existing derived-copy stage, **after** `_public_body(body)` and **before** writing the derived file. The canonical release source is read-only throughout.

## Exact transformation rules

Implemented in `Scripts/build_website_data.py` (generated-copy stage, ~89 added lines):

1. **Eligibility:** split the derived body by `^## ([A-I])\. `; transform only ordinary prose lines in **§A** and **§C**. Frontmatter, headings, table rows (`|`), quotes (`>`), horizontal rules and all other sections (preamble, §B, §D–§I) are untouched.
2. **Protection:** mask Markdown link targets `](...)` and bracketed citation markers `[CLM-*]`, `[SRC-*]`, `[QST-*]` before substitution; restore verbatim afterward.
3. **Patterns:**
   - Backticked ID `` `ID` `` (not followed by `](`): `` `((?:DOM|FLD|SUB|TOP|MTH|TEC|PRC|APP)-[A-Z0-9-]+)`(?!\]\() ``
   - Bare ID in prose (not adjacent to word chars, `/`, `` ` `` or `*`): `(?<![\w/`*\-])\b((?:DOM|FLD|SUB|TOP|MTH|TEC|PRC|APP)-[A-Z0-9-]+)\b(?![\w/`*\-])`
   - QST IDs are skipped (question statements are full sentences, not short names); shorthand ranges (`FLD-MA-*`, `FLD-RE-02/07`), table keys and citation markers are inherently excluded.
4. **Grounded replacement:** `_f10_replacement(id_)` resolves names exclusively from the checksum-verified `files` maps loaded by the Builder. If a route exists for the ID, produce `[Name](exact-original-route)`; otherwise plain `Name` (e.g. `DOM-*`, `APP-*` had no linkified route). Unknown or identical names leave the ID untouched.
5. **Duplicate-name hygiene:** remove an immediately repeated human name after a linked replacement (`[Name](route) Name` → `[Name](route)`) and collapse `Name ([Name](route))` → `[Name](route)`.
6. **Reassembly:** original preamble and `## A.`–`## I.` sections reassembled in exact order. Deterministic, single-pass, idempotent (link targets are masked, so replacements never re-apply).

## Data sources used

All derived from the active checksum-verified release already loaded in `Scripts/build_website_data.py`:
- `files["domains"]` → `DOM-*` names
- `files["fields"]` → `FLD-*` names + `../<id>/` routes; `indicative_subfields` → `SUB-*` names + `../../subfields/<id>/` routes
- `files["topics"]` → `TOP-*` names + `../../topics/<id>/` routes
- `files["vocab"]` (`methods`, `technologies`, `processes`, `applications`) → `MTH-*`, `TEC-*`, `PRC-*`, `APP-*` names and corresponding routes

No manually maintained replacement table; no canonical release file or `RELEASE_MANIFEST.json` touched.

## Files changed

- `Scripts/build_website_data.py` (89 insertions, 1 deletion) — F-10 presentation transform in the generated-copy stage.
- `Reports/ITERATION_140_F10_PRESENTATION_TRANSFORM/README.md` — this report.

Preserved unchanged: `Site/src/pages/questions/index.astro` (I137), `Site/src/pages/fields/[id].astro` (I138), all 67 generated field Markdown files (now reproducibly generated rather than hand-edited), all reports and unrelated untracked files. `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` are restored to `HEAD` bytes after validator/builder writes.

## Reconciliation of the 812 replacements

Baseline reconstruction: canonical `Data/Releases/CONTENT-RELEASE-1.12/fields/FLD-*.md` → builder front-matter quoting + `_public_body()` → pre-F-10 derived text; diffed against the 67 I138 hand-edited generated documents.

**Result: 0 justified differences — 67/67 rebuilt documents are raw-byte identical to the intended I138 generated documents.** The 812 ID replacements (§A 580, §C 232) plus 28 duplicate-name collapses are reproduced exactly; no previous replacement was unreconstructable and no approximation was needed.

Before/after prose-visible ID counts (excluding citations and link targets) remain as reported in I138: §A **635 → 49**, §C **964 → 738**, all sections **3,402 → 2,590**.

## Before / after examples (canonical-derived → generated public copy)

- FLD-RE-01 §A: ``the integrating field of `DOM-RE`; kinetics itself is treated in `FLD-TF-04`, multiphase hydrodynamics in `FLD-TF-01`…`` → `the integrating field of Reaction Engineering and Catalysis; kinetics itself is treated in [Reaction Kinetics and Catalysis Fundamentals](../FLD-TF-04/), multiphase hydrodynamics in [Fluid Mechanics and Multiphase Flow](../FLD-TF-01/)…`
- FLD-SE-01 §A: ``Distillation sits in `DOM-SE` but depends directly on `FLD-TF-03` (phase equilibria), `FLD-TF-02`…`` → `Distillation sits in Separation Processes and Unit Operations but depends directly on [Thermodynamics and Statistical Mechanics](../FLD-TF-03/) (phase equilibria), [Heat and Mass Transfer](../FLD-TF-02/)…`
- FLD-BI-01 §C: `` `TOP-BI-01` oxygen transfer and kLa, `TOP-BI-02` scale-up/scale-down…`` → `[Oxygen transfer and kLa in bioreactors](../../topics/TOP-BI-01/) oxygen transfer and kLa, [Bioreactor scale-up and scale-down](../../topics/TOP-BI-02/) scale-up/scale-down…`
- FLD-EN-01 §A: ``HER/ORR/OER (`SUB-EN-01-01`), PEM/fuel cells (`SUB-EN-01-02`)…`` → `[HER/ORR/OER](../../subfields/SUB-EN-01-01/), [PEM/fuel cells](../../subfields/SUB-EN-01-02/)…`

## Canonical-source integrity verification

- SHA-256 hashes of all **127** files under `Data/Releases/CONTENT-RELEASE-1.12/` before vs after two builder runs: **0 differences**.
- Builder checksum gate: `release files verified: 125` (`RELEASE_MANIFEST.json` entries), pass on both runs.
- `Global_Research_Taxonomy/fields/` untouched; `.gitignore` and tracking policy unchanged.

## Determinism and idempotence

Ran `python Scripts/build_website_data.py` twice from the same canonical inputs:
- Run 1: `release: CONTENT-RELEASE-1.12 | release files verified: 125 | derived markdown: 67 | search entries: 3019`.
- Run 2: identical output summary.
- SHA-256 comparison of **97 generated files** (67 field Markdown + 29 `Site/src/data/*.json` + `search-index.json`) between run 1 and run 2: **0 differences**. No repeated replacements or progressive text alteration.

## Regression results

| Check | Result |
| --- | --- |
| `npm.cmd run build` (incl. prebuild guard: 57 payload files) | **PASS** — 3,022 pages generated |
| `python Scripts/validate_website.py` | **1 pre-existing error** when `Site/src/data/meta.json` is kept at committed bytes: `Derived website files changed: Site/src/data/meta.json` (Windows CRLF checkout vs builder-generated manifest; documented in I137–I139). On raw builder output (before restoring `meta.json` to `HEAD`), **0 errors, 0 warnings** (152/152 derived files verified). All other checks passed: 67 field pages, 101 faculty, 22 trends, 248 topics, 66 methods, 218 publications, 164,980 links, 0 broken |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 164,943 static internal links, 0 broken; 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed |
| `python Scripts/validate_discovery_relationships.py` | **PASS** — 2,997 nodes, 15,127 edges, 0 errors |
| `python Scripts/validate_question_researcher_relevance.py` | **PASS** — 11 checks, 11 passed, 0 failed |
| I137 `/questions/?field=FLD-RE-01` (Playwright, local built site) | **PASS** — `3 of 406 questions shown`, 0 console errors |
| I138 field-page structure (Playwright, six domains, desktop 1280 px) | **PASS** — `#field-document` before `#explore-records`, §A at y=386–415 px, A–I sections intact, "Start here" and "Print / save" present, human-readable names in prose, no horizontal overflow, 0 console errors |

No new failures were introduced; the single `meta.json` checksum mismatch is pre-existing and unrelated to F-10.

## Remaining limitations

- Retained traceability IDs documented in I138 (shorthand ranges, table keys, `QST-*` question IDs, `[CLM-*]`/`[SRC-*]` citations) remain by design; §§B, D–I are untouched.
- Running `python Scripts/build_website_data.py` on Windows will also update the tracked bootstrap input `Site/src/data/meta.json` (`generated` date and line endings); it was restored to `HEAD` here to keep the tracked diff within authorized scope, which reproduces the pre-existing `validate_website.py` meta.json checksum mismatch when derived manifests reflect builder output.
- Local build verified; no deployment to GitHub Pages.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy).
- Tracked modifications (3): `M Scripts/build_website_data.py` (I140), `M Site/src/pages/fields/[id].astro` (I138), `M Site/src/pages/questions/index.astro` (I137). `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` are clean/restored.
- Untracked paths: **330** = 318 pre-existing + 8 I136 + 1 I137 + 1 I138 + 1 I139 + 1 I140 report. `git status --porcelain -uall` shows 333 lines (3 modified + 330 untracked).
- No `git clean`, `git reset`, `git restore`, force operations or history rewriting used; local validation HTTP server stopped and temporary helper scripts removed.

**Stop condition:** Implementation and validation complete. Await explicit approval before commit, push, deployment or any subsequent iteration (F-03/F-12 remain open).
