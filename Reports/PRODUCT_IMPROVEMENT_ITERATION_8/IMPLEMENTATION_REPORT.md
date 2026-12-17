# Implementation Report — Iteration 8

## What changed

### 1. Successor release `CONTENT-RELEASE-1.4` (CORR-0022)

Created by copying Release 1.3 and applying only documented corrections:

- **Taxonomy splits synchronised:** the 21 CORR-0021 dangling references removed from
  `taxonomy/topics_BI.json` (5), `topics_MA.json` (12), `topics_PI.json` (2),
  `topics_RE.json` (2). No other taxonomy content changed (canonical `topics.json` /
  `questions.json` byte-identical to 1.3).
- **14 field documents corrected** (PS-07, PI-04, PS-05, EN-04, TF-06, BI-04, BI-05, MA-07,
  PI-03, EN-09, BI-06, SE-03, EN-01, EN-03): two equation fixes, one added assumption, five
  claim-marker fixes, five stale-sentence alignments, five typographic fixes, one footer
  completion. Exact before/after text is in CORR-0022 (`CORRECTION_HISTORY.jsonl`) and
  CONTENT_IMPROVEMENTS.md.
- **Release metadata:** `VERSION.json` (1.4, previous 1.3), `README.md` (correction list),
  `COMPATIBILITY.md` (heading + 1.4 note), `AUDIT_OVERLAY.json` (`release` field → 1.4;
  all statuses/assessments untouched), `CORRECTION_HISTORY.jsonl` (+CORR-0022).
- **Manifest regenerated:** 133 files, SHA-256 per file, `validation: null` preserved from the
  1.3 template, self-hash in `MANIFEST_SELF_SHA256.txt`. Verified: 0 mismatches; 1.2 and 1.3
  re-verified untouched after all operations.

### 2. Website data regeneration

- `Scripts/build_website_data.py` repointed from Release 1.2 to 1.4 (path, release ID,
  data-source path, generated notes — 10 replacements). The builder's own integrity gate
  verified all 133 release files before writing.
- Builder run output: 23 site data files, 2,959 search entries, 14,137 discovery edges,
  0 skipped, 67 derived markdown files, 1 quoted YAML scalar (EN-01 frontmatter, as before),
  claim–source links 1,301.
- **Diff audit against pre-change backup** (`<project-root>/AppData\Local\Temp\opencode\iter8_backup_pre14`
  — site data, content fields, search index): changed data files were `meta.json`
  (release id/sha/date/source/note), `audit_semantics.json` (release field + note),
  `institution.json` (fields_basis label 1.2→1.4 only), `website-data-manifest.json`
  (hashes/date), and `topics.json`/`questions.json` (**semantically identical** — formatting
  only). Content files changed: exactly the 14 corrected field documents. No unexpected
  semantic diffs.

### 3. Website templates (presentation only, no data change)

- `Site/src/pages/fields/[id].astro`: footer release path now dynamic
  (`meta.release_id`); evidence rows show `verification_depth` per claim; panel paragraph
  explains metadata-only depth.
- `Site/src/pages/claims/[id].astro`: verification-depth line in the Evidence assessment
  panel, with the metadata-only gloss.

### 4. Production build

`npm.cmd run build` in `Site/` — **2,960 pages, 0 errors** (run twice: once before the fifth
EN-04 marker fix was caught in validation, once after; the second run is the shipped dist).
One transient Astro glob-loader "Duplicate id" warning per changed file (I8-17); final dist
verified correct (see VALIDATION_REPORT.md).

## What was deliberately not changed

- Releases 1.2, 1.3 and the Phase 3 freeze: byte-identical (manifests re-verified).
- All canonical records (claims, sources, topics, questions, faculty, publications, trends,
  relations): unchanged in 1.4 except the 21 split-file reference removals.
- No evidence status, confidence, or claim statement altered anywhere; no source fabricated;
  no dependencies installed; no deployment, publishing, or external contact.
- No subagents used (per mandate); analysis scripts from this iteration are retained in this
  directory (`_work_*.py`) as the audit trail for every recomputed number cited.

## Files changed (project)

- `Data/Releases/CONTENT-RELEASE-1.4/` (new release; 133 files)
- `Scripts/build_website_data.py` (release pointer 1.2 → 1.4)
- `Site/src/content/fields/*.md` (14 derived files, via builder)
- `Site/src/data/*.json` (6 files semantically/format-changed, §2 above)
- `Site/src/pages/fields/[id].astro`, `Site/src/pages/claims/[id].astro`
- `Site/public/search-index.json` (via builder)
- `Site/dist/` (build output)
- `Reports/PRODUCT_IMPROVEMENT_ITERATION_8/` (this report set + work scripts)
