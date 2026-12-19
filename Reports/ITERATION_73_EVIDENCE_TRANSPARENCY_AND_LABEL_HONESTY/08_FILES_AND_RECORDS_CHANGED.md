# 08 — Files and records changed (Iteration 73 only)

Pre-existing unrelated working-tree changes (Iterations 66–71: `Scripts/validate_website.py`, `Site/package*.json`, `StatusBadge.astro`, `BaseLayout.astro`, questions/search pages, release publications, etc.) were preserved and are **not** I73 changes. Validator-regenerated `Reports/PHASE*_VALIDATION_REPORT.md` outputs are listed as generated.

## Hand-authored I73 changes
**Builder:** `Scripts/build_website_data.py` — additive `display_confidence` derivation (+ signals join for link table; case-insensitive rationale match). Builds on pre-existing I71 block in same file.

**Site presentation:** `Site/src/lib/publicLabels.ts` (DIRECT_PRIMARY label, confidence hints) · `Site/src/pages/faculty/[id].astro` (display badge, limitation text, empty-primary panel) · `Site/src/pages/faculty/index.astro` (filter) · `Site/src/pages/fields/[id].astro` (display badge, two-group references panel) · `Site/src/pages/publications/[id].astro` (display confidence) · `Site/src/pages/methodology/index.astro` (faculty-tiers + claim-confidence text) · `Site/src/pages/about/index.astro` (confidence bullet).

**Release documents (manifest-amended):** `Data/Releases/CONTENT-RELEASE-1.11/fields/FLD-PI-08.md` (3 edits) · `FLD-PI-03.md` · `FLD-TF-05.md` · `FLD-EM-02.md` · `FLD-MA-07.md` · `FLD-EN-04.md` (count) · `STATUS_SEMANTICS.md` (Stage 10) · `RELEASE_MANIFEST.json` + `MANIFEST_SELF_SHA256.txt` (re-hash of the 7 files above only) · `Data/DATA_DICTIONARY.md` (definition precision).

**Records changed:** 7 release files (notes/gloss/metadata only). **Zero** claim, source, publication, faculty, link, topic, or question records altered; zero mappings created/activated/retiered.

## Generated outputs (builder/validators/build — regenerated, not hand-edited)
`Site/src/data/*.json` (incl. faculty/links with `display_confidence`, field_citations unchanged), `Site/src/content/fields/FLD-{EM-02,EN-04,MA-07,PI-03,PI-08,TF-05}.md` (derived copies), `Site/public/downloads/faculty-field-links.{csv,json}` (+ other downloads/search shards regenerated), `Site/dist/` (build output, untracked), `Reports/PHASE{1,2,3}_VALIDATION_REPORT.md` + `Reports/WEBSITE_VALIDATION_REPORT.md` (validator outputs).

Backups of pre-I73 hand-edited files held outside the repo during implementation (temp `backup73/`).
