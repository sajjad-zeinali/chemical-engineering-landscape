# Implementation Report — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` (immutable — not modified)
**Successor release:** `CONTENT-RELEASE-1.3`
**Date:** 2026-12-16

---

## 1. Summary of changes implemented

Two concrete corrections were implemented and verified:

| ID | Defect | Layer | Change | Status |
|----|--------|-------|--------|--------|
| IS-001 / IS-002 | Multi-line `$$…$$` LaTeX blocks merged into giant KaTeX error boxes hiding most of FLD-EN-07 and FLD-EN-08 | Website (rendering) | New rehype plugin `normalize-math.mjs`; registered in `astro.config.mjs` | **Implemented & verified** |
| IS-003 | 21 dangling topic→source / question→source references to 6 non-existent sources | Data (successor release 1.3) | Removed 21 references in `topics.json` (9) and `questions.json` (12); full release metadata | **Implemented & verified** |

No frozen content was modified. `CONTENT-RELEASE-1.2` remains intact. No speculative scientific changes were made.

---

## 2. Change 1 — Math rendering fix (IS-001 / IS-002)

### Files created
- `Site/src/plugins/normalize-math.mjs` — rehype plugin (new)

### Files modified
- `Site/astro.config.mjs` — registered `normalizeMath` in `rehypePlugins` before `rehypeKatex`

### What the plugin does
For each hast math element (`math-display` / `math-inline`):
1. Collapses internal whitespace (newlines → single spaces).
2. If the element still contains raw `$$` delimiters (the garbled/merged case where remark-math swallowed following content), splits the text at `$$`, recovers each LaTeX segment as its own KaTeX span, and formats recovered prose as real HTML (headings, paragraphs, bold, inline code).
3. Otherwise applies the original whitespace normalization.

It changes only presentation whitespace/structure — never scientific content, variable names, or equation structure. Source Markdown files are never modified.

### Root cause (for the record)
The micromark-extension-math parser consumed by `remark-math` merged adjacent multi-line `$$…$$` blocks (opening and closing `$$` on separate lines) into a single hast element and swallowed the rest of the document into it. `rehype-katex` then emitted one giant `<span class="katex-error">`. The earlier `normalize-math.mjs` (Iteration 6) only collapsed whitespace and could not fix this because the damage was already done at parse time; the new plugin operates on the merged hast element and splits it apart.

### Verification
- `npm run build`: 2,960 static pages, 0 build errors.
- Scanned every `index.html` in `Site/dist/`: **0 `katex-error` spans** (previously 2 pages with ~20,000 chars trapped).
- Equations render as `<span class="katex">` / `<span class="katex-display">` with MathML.
- Regressions: all other math-containing pages (FLD-PS-03, FLD-TF-01, FLD-MA-04) show no change in math-span count.

---

## 3. Change 2 — Successor release CONTENT-RELEASE-1.3 (IS-003)

### Files created
- `Data/Releases/CONTENT-RELEASE-1.3/` — full copy of 1.2 with corrections (133 files)
- `Data/Releases/CONTENT-RELEASE-1.3/VERSION.json` (version 1.3)
- `Data/Releases/CONTENT-RELEASE-1.3/RELEASE_MANIFEST.json` (133 files, SHA-256 checksums)
- `Data/Releases/CONTENT-RELEASE-1.3/MANIFEST_SELF_SHA256.txt` (external self-checksum)
- `Data/Releases/CONTENT-RELEASE-1.3/README.md` (updated for 1.3)

### Files modified (within 1.3 only; 1.2 untouched)
- `Data/Releases/CONTENT-RELEASE-1.3/taxonomy/topics.json` — removed 9 dangling `source_id` references
- `Data/Releases/CONTENT-RELEASE-1.3/taxonomy/questions.json` — removed 12 dangling `source_id` references
- `Data/Releases/CONTENT-RELEASE-1.3/CORRECTION_HISTORY.jsonl` — appended correction `CORR-0021`

### Derived site data updated to track 1.3
- `Site/src/data/topics.json` — synced to 1.3
- `Site/src/data/questions.json` — synced to 1.3
- `Site/src/data/meta.json` — `release_id` → `CONTENT-RELEASE-1.3`, `release_manifest_sha256` regenerated, `data_source` → 1.3

### Checksum policy (matching 1.2)
- Every final content file hashed after all writes.
- Manifest written LAST, excluded from its own `files[]` list.
- `MANIFEST_SELF_SHA256.txt` excluded (written after manifest).
- No circular self-hash.
- 133 files hashed (same count as 1.2); only `topics.json` and `questions.json` hashes changed.

### Correction recorded (`CORR-0021`)
Full evidence, confidence (HIGH), decision (ACCEPTED), entity, original/new values, reason, and source/target release recorded in `CORRECTION_HISTORY.jsonl`.

### Verification
- Post-fix integrity scan of 1.3: 0 dangling topic→source references, 0 dangling question→source references, 0 dangling relation endpoints (complete entity set).
- Site rebuild with 1.3 data: 2,960 pages, 0 errors.
- No topic page references any of the six removed source IDs.

---

## 3. Files NOT changed (deliberate)

- `Data/Releases/CONTENT-RELEASE-1.2/*` — immutable; untouched.
- All 67 field Markdown documents — no scientific corrections required (reviewed content was correct).
- `CONTENT-RELEASE-1.1`, the Phase 3 freeze, the parent faculty project — untouched.
- No `.env`, credentials, or secret files accessed.
- No deploy, publish, or push to GitHub performed.

---

## 4. Implementation sequencing

1. Established the authoritative baseline (verified counts, compared site data to release 1.2).
2. Reviewed 13 field pages for scientific correctness (all sound).
3. Investigated IS-003 (confirmed 21 dangling refs, not 42; not in relations.jsonl).
4. Implemented and verified the math-rendering fix (normalize-math.mjs + astro.config.mjs).
5. Created successor release 1.3 (copied 1.2, removed 21 references, generated metadata/checksums).
6. Synced site derived data to 1.3 and rebuilt.
7. Final validation (build, math, links, release integrity).

---

## 5. Implementation verdict

**Technical implementation: `PASS_WITH_QUALIFICATIONS`**

Both changes are minimal, targeted, verified, and preserve immutability of frozen content. The qualification reflects that the site build tooling was modified (a rehype plugin) rather than the frozen data — which is the correct layer for a rendering defect — and that the data correction went through a properly documented successor release rather than overwriting 1.2.
