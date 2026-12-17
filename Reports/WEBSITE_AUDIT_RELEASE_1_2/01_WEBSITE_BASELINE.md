# 01 — Website Baseline Audit (Stage A)

**Date:** 2026-12-12 · **Stage:** Stage 6 / A — reconstruct the current website
**Execution mode:** Build Mode, single agent, sequential only (no subagents, no delegation, no background workers).
**Effective project root:** `<project-root>` (the task's `Reports/...`, `Data/...` and `Site/...` paths resolve here; `<parent-project>` is the parent faculty project and is read-only).

---

## 1. Scope and method

This is a read-only reconstruction of the website as it stood before Stage 6. No website file, data file, release or report was modified to produce this document. SHA-256 checksums were compared with a Python 3.11 script; validators were executed in an isolated copy at `<project-root>/AppData\Local\Temp\opencode\stage6_isolated\` because the Phase 1–3 and website validators write their own report files into `Reports/`.

A pre-change immutability snapshot of **360 files** (all of CONTENT-RELEASE-1.2, all of CONTENT-RELEASE-1.1, all 90 Phase 3 freeze content files + 19 freeze scripts, and the 5 top-level parent-project files) is stored at `_working/immutability_baseline.json`. It is the reference for the final unchanged-state check.

## 2. Website root and build configuration

| Item | Value |
|---|---|
| Website source | `Site/` (Astro 5) |
| Build output | `Site/dist/` — **1,658 HTML pages, 3,384 files** at baseline |
| Config | `Site/astro.config.mjs`: `output: 'static'`, `site: https://example.org/che-research-landscape`, `base: '/che-research-landscape'`, `inlineStylesheets: 'auto'`, KaTeX via `remark-math` + `rehype-katex` |
| Dependencies | `astro ^5.0.0`, `katex ^0.16.11`, `rehype-katex ^7.0.1`, `remark-math ^6.0.0`; npm 11.16.0, Node v24.18.1; `npm.ps1` is blocked by execution policy → `cmd /c npm.cmd` is required |
| Scripts | `dev`, `build`, `preview`, `check` |
| Runtime | No backend, no database, no runtime external API, no authentication, no telemetry |
| Data generator | `Scripts/build_website_data.py` |
| Website validator | `Scripts/validate_website.py` (writes `Reports/WEBSITE_VALIDATION_REPORT.md`) |
| Freeze gate | `Scripts/verify_freeze_checksums.py` |

## 3. Page and route definitions

`Site/src/pages/`:

- Static routes: `index.astro`, `404.astro`, `about/index.astro`, `taxonomy/index.astro`, `faculty/index.astro`, `institutions/index.astro`, `trends/index.astro`, `evidence/index.astro`, `search/index.astro`.
- Dynamic routes (`getStaticPaths`): `fields/[id]`, `faculty/[id]`, `publications/[id]`, `sources/[id]`, `topics/[id]`, `questions/[id]`, `methods/[id]`, `technologies/[id]`, `trends/[id]`.
- Field long-form content: `Site/src/content/fields/FLD-*.md` (67 derived Markdown files) loaded with `import.meta.glob` and rendered with KaTeX.
- Components: `Badge`, `Stat`, `Limitations`, `Related`, `FieldCard`, `FacultyCard`, `TrendCard`, `CoverageBars`.
- Styling: `Site/src/styles/global.css` (dark theme tokens, responsive layout, reduced-motion support).

## 4. Data dependency graph — the central audit finding

`Scripts/build_website_data.py` copies 19 JSON/JSONL inputs into `Site/src/data/`, builds `Site/public/search-index.json` (1,658 entries), derives 67 Markdown field copies, and writes `Site/src/data/website-data-manifest.json`.

**The generator does not read CONTENT-RELEASE-1.2 at all.** Its actual sources are:

| Derived file | Current authoritative source | In CONTENT-RELEASE-1.2? |
|---|---|---|
| `domains`, `fields`, `topics`, `questions` | `Data/taxonomy/*.json` | byte-identical copy exists |
| `claims`, `relations` | `Data/registry/*.jsonl` | byte-identical copy exists |
| `vocab` | `Data/config/vocabularies.json` | byte-identical copy exists |
| `crosswalk`, `issues` | `Data/registry/source_crosswalk.json`, `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` | byte-identical copy exists |
| `sources` | `Data/registry/sources.json` | **DIFFERS** (1.2 adds `doi_status`, `doi_value`) |
| `faculty` | `Data/faculty/faculty.json` | **DIFFERS** (1.2 synchronises field arrays, removes legacy provenance from active fields) |
| `links` | `Data/faculty/faculty_field_links.json` | **DIFFERS** (1.2: 150/214/124 tiers, 79 `attribution_status`/`evidence_basis` records) |
| `summary`, `fieldcov`, `institution`, `crossinst` | `Data/faculty/*.json` | **DIFFERS** (`summary` recomputed for 1.2) |
| `pubs` | `Data/publications/publications.json` | **DIFFERS** (1.2 adds 8 authorship fields + DOI status per record) |
| `publinks` | `Data/publications/publication_links.json` | **DIFFERS** (1.2: PUB-0113 is `UNVERIFIED_ATTRIBUTION`, excluded) |
| `trends` | `Data/trends/trend_signals.json` | **DIFFERS** (1.2 completes the TRD-0016 correction) |
| `meta` | `Data/PHASE3_DATA_FREEZE_MANIFEST.json` | manifest is byte-identical; `meta.counts` carries the obsolete `claim_source_links: 1093` |
| 67 field Markdown files | `Global_Research_Taxonomy/fields/FLD-*.md` | **57 of 67 DIFFER** from `CONTENT-RELEASE-1.2/fields/` |

Conclusion: the website reads a **mixture of the uncorrected Phase 3 freeze (`Data/` root), a second out-of-band field-content source (`Global_Research_Taxonomy/`), and hard-coded numbers in page templates**. Changing one path is not sufficient. There is no stale generated file in `Site/src/data` that is *newer* than the release, but every one of the six differing datasets and 57 field documents is pre-correction.

## 5. Reproducible baseline defects (pre-migration)

These were confirmed directly from the current derived/build inputs:

1. **Obsolete claim–source count.** `Site/src/data/meta.json` and `index.astro` display `claim_source_links: 1093`. The authoritative corrected value is recomputed in Stage C.
2. **PUB-0113 / SUT-019 displayed as a normal Primary link.** Current `Site/src/data/publinks.json` (copied from `Data/` root) contains `{"publication_id":"PUB-0113","faculty_id":"SUT-019","association_type":"Primary"}`; current `Site/src/data/pubs.json` has `faculty_id: "SUT-019"` and no authorship/attribution status. This is the Stage 5.2 blocking defect `PC-0009`, still live on the website.
3. **Authorship status absent.** 0 of 219 current publication records carry `authorship_status`; 0 of 516 current sources carry `doi_status`.
4. **Field scientific content is pre-correction** for 57 of 67 field pages (e.g. the corrected `FLD-EN-06` equation is not present in the rendered site).
5. **Mapping confidence/attribution evidence is lost in display.** The current faculty page shows `confidence` but not the 79 `attribution_status`/`evidence_basis` records or their audit notes.
6. **Hard-coded "frozen release" language** in six page footers is accurate for the old source but becomes false after migration; it must be updated to name CONTENT-RELEASE-1.2.
7. **Evidence Explorer truncation** shows only the first 30 sources/claims, 40 topics/questions and 25 relations with only a prose "use search" pointer; no working in-page control exposes the remaining rows.

## 6. Baseline test results (isolated, pre-change)

| Check | Result |
|---|---|
| `verify_freeze_checksums.py` | PASS — 109 verified, 0 problems, freeze `PHASE3-FREEZE-2026-12-12` |
| `validate_phase1.py` | 0 errors, 0 warnings; 67 docs, 516 sources, 1,000 claims; 63 COMPLETE / 4 PARTIAL |
| `validate_phase2.py` | 0 errors, 0 warnings; 101 faculty, 488 links (`168 PRIMARY / 196 SECONDARY / 124 OCCASIONAL` in the uncorrected root data) |
| `validate_phase3.py` | 0 errors, 0 warnings, 7 accepted exceptions |
| `validate_website.py` (with baseline `dist` copied into the isolated root) | 0 errors, 0 warnings; 1,658 pages, 26,384 internal links checked, 0 broken |
| Search index | 1,658 entries |
| Derived field Markdown | 67 files |

An isolated run of `validate_website.py` **without** copying `dist` reports 9 missing build artifacts; that is an artifact of the isolation method, not a website defect, and is recorded here for transparency.

## 7. Known limitations inherited from the previous QA stage

- Prior visual QA used system Chrome with `playwright-core` in a temporary directory; it verified 16 pages, 16 interactions and 12 viewport checks, but only against the *pre-correction* data. Those results are not transferable to release 1.2.
- Evidence tables are intentionally truncated; full records are meant to be reachable through search/detail pages.
- The knowledge graph is intentionally omitted; list-based related records are provided.
- Trend signals are qualitative by design; no growth rates, rankings, market sizes or forecasts.
- Search requires JavaScript; substantive content remains reachable by static navigation.

## 8. What Stage 6 must change (and what it must not)

**May change:** `Scripts/build_website_data.py`, `Site/src/**`, `Site/public/search-index.json`, `Site/dist/**`, `Site/README.md`, derived data and this report directory.

**Must not change:** Phase 3 freeze, `CONTENT-RELEASE-1.1`, `CONTENT-RELEASE-1.2`, the parent faculty project, historical audit/correction reports, any ID, or any uncertain/weak record.

Next: `02_DATA_MIGRATION_REPORT.md`.
