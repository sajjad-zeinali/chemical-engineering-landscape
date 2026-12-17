# 02 — Safe Migration to CONTENT-RELEASE-1.2 (Stage B)

**Date:** 2026-12-12 · **Verdict:** migration completed; no blocker encountered.

## 1. Migrated architecture

The website remains an Astro 5 static site with the same pages, routes, components, visual identity and dark theme. Only the data pipeline, derived data, status-display components and the text of a small number of templates changed.

**Single authority:** `Data/Releases/CONTENT-RELEASE-1.2/`. `Scripts/build_website_data.py` was rewritten so that **every** read resolves under that directory. It no longer reads `Data/` root JSON or `Global_Research_Taxonomy/fields/*.md`.

**Integrity gate added:** before any write, all 133 files in `RELEASE_MANIFEST.json` are checked against their SHA-256, and `RELEASE_MANIFEST.json` is checked against `MANIFEST_SELF_SHA256.txt`. Any mismatch aborts the build. No stale pre-1.2 file can silently enter the site.

## 2. Every changed source dependency

| Website input | Before (Stage 4) | After (Stage 6) | Reason |
|---|---|---|---|
| `domains`, `fields`, `topics`, `questions` | `Data/taxonomy/*.json` | `CONTENT-RELEASE-1.2/taxonomy/*.json` | single authority; byte-identical content |
| `claims`, `relations` | `Data/registry/*.jsonl` | `CONTENT-RELEASE-1.2/registry/*.jsonl` | single authority; byte-identical content |
| `vocab` | `Data/config/vocabularies.json` | `CONTENT-RELEASE-1.2/config/vocabularies.json` | single authority |
| `crosswalk`, `issues` | `Data/registry/…`, `Reports/CONTRADICTION…json` | release copies | single authority |
| `sources` | `Data/registry/sources.json` | release `registry/sources.json` | adds structured `doi_status` / `doi_value` (516/516) |
| `faculty` | `Data/faculty/faculty.json` | release `faculty/faculty.json` | 75 array↔link desyncs fixed; PUB-0113 removed from active arrays |
| `links` | `Data/faculty/faculty_field_links.json` | release `faculty/faculty_field_links.json` | 150/214/124 tiers; 79 attribution/evidence-basis records |
| `summary`, `fieldcov`, `institution`, `crossinst` | `Data/faculty/*.json` | release `faculty/*.json` | recomputed 1.2 coverage figures |
| `pubs` | `Data/publications/publications.json` | release `publications/publications.json` | 219/219 authorship statuses copied from canonical |
| `publinks` | `Data/publications/publication_links.json` | release `publications/publication_links.json` | PUB-0113 `UNVERIFIED_ATTRIBUTION`, excluded |
| `trends` | `Data/trends/trend_signals.json` | release `trends/trend_signals.json` | TRD-0016 correction completed |
| 67 field Markdown documents | `Global_Research_Taxonomy/fields/*.md` | release `fields/*.md` | 57 of 67 were pre-correction |
| `meta` | freeze manifest + hard-coded page values | release freeze manifest + recomputed counts | claim–source pairs 1,093 → 1,301 |
| New: `audit_semantics.json` | — | `AUDIT_OVERLAY.json` (status_semantics, claim_audit_status, authorship_status, mapping_audit, trend_classification, authoritative_counts) | structured status vocabulary for D2–D8 |
| New: `doi_status.json`, `authorship_status.json` | — | release `derived/doi_status_summary.json`, `derived/publication_authorship_summary.json` | structured DOI/authorship summaries |

## 3. Deterministic derived views (no release edits)

Two derived-only transformations were required because the release stores canonical facts rather than presentation views:

1. **Per-institution field-link map.** Release `faculty/institution_coverage.json` contains only four reconciled counts per university; the existing coverage-bar component needs a field→count map. The generator counts canonical `faculty_field_links.json` records of any tier by faculty university and writes the map into the derived `institution.json` together with an explicit `fields_basis` note. The release file is untouched.
2. **Coverage-definition key alias.** The release key is `fields_without_any_mapping`; the existing template read `fields_with_no_valid_mapping`. The derived `summary.json` carries both keys pointing at the same canonical list. The release file is untouched.

One front-matter scalar in `FLD-EN-01.md` contains a literal `: ` sequence that `js-yaml` reads as a mapping; the generator quotes it in the **derived copy only**. `FLD-RE-06.md` differs only by LF→CRLF line-ending normalisation when the derived copy is written on Windows. The other 65 derived Markdown files are byte-identical to the release. No release file was edited.

## 4. Reproducibility and consistency

- Command: `python Scripts/build_website_data.py` → verifies 133 release checksums → writes 21 data JSON files, `audit_semantics.json`, `field_status.json`, `meta.json`, 67 derived Markdown files, `search-index.json` (1,658 entries) and `website-data-manifest.json`.
- All displayed counts are recomputed in the generator; none is hard-coded in a page. `index.astro`'s former `?? 1093` fallback was removed.
- No stale pre-1.2 generated data remains active: all 21 data files, all 67 Markdown copies and the search index are regenerated on every build and checksummed.
- The search index now includes publication authors, authorship status, DOI status, field status and trend classification, all from release records.

## 5. Safeguards

| Safeguard | Status |
|---|---|
| Phase 3 freeze modified | No |
| CONTENT-RELEASE-1.1 modified | No |
| CONTENT-RELEASE-1.2 modified | No (all 133 checksums verified after migration) |
| Parent project modified | No |
| Historical audit/correction reports modified | No |
| ID changed | No |
| Uncertain record removed | No |
| Backend / external runtime API / auth / tracking added | No |

Original `Scripts/build_website_data.py` and `Site/README.md` were backed up to `_working/backups/` before modification.
