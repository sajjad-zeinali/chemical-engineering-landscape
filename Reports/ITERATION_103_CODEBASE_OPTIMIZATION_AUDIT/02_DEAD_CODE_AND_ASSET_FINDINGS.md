# 02 — Dead code and asset findings

## Method (applied before any “dead” label)

1. **Precise reference analysis**, not substring counts: component
   `import`/tag usage across all `Site/src/**/*.astro|ts|mjs`; Python
   import edges from `build_website_data.py`; `__main__`/`main()`
   entry-point detection; subprocess invocation strings;
   `astro.config.mjs` plugin wiring; freeze-manifest
   `script_checksums` and `freeze_amendments.json` governance references.
2. **Negative-evidence checks before classification:** Astro routing
   conventions (a page template *is* a route), CLI entry points,
   scripts invoked by other scripts, configuration-referenced plugins,
   documented standalone workflows (mentions in tracked root docs), and
   runtime-injected DOM classes (template-literal `class="…"` in inline
   scripts, `classList.toggle`) were each checked explicitly.
3. A file with zero in-repo callers was therefore **not** labelled dead
   when it is a documented standalone CLI, a freeze-pinned tool, or a
   historical governance artifact.

## Verdicts: what is NOT dead (evidence-backed)

### Frontend components — all 13 are used

Precise import counts: Badge 17, StatusBadge 12, ShortlistToggle 12,
Related 11, CorrectionLink 7, Limitations 6, TermGlossText 6,
VerificationLegend 3, CitationCopy 2, EducationalPanel 2, CoverageBars 1,
TrendCard 1, Stat 1 (plus 13 `<Stat>` tags via the home page).
Single-use components (CoverageBars — institutions page; TrendCard —
trends index; Stat — home) are legitimate Astro encapsulation, and
inlining them would save no measurable bytes while reducing readability.
**Not candidates.** `lib/glossMatch.mjs` (TermGlossText, gloss plugins,
questions page) and `lib/publicLabels.ts` (15 referrers) are live.
`scripts/filter-ui.ts` is imported by `BaseLayout.astro` (extensionless
import — the reason naive filename search misses it); `shortlist.ts`
and `term-gloss.ts` are likewise wired. All 8 markdown plugins are
imported and ordered in `astro.config.mjs`.

### `builder_text.py` helpers — all used

`_public_phase` (4 occurrences), `_public_batch` (5), `_norm_simple`
(10), `_def_expansions` (2), `_prose_from_markdown` (2), `_csv_cell` (3)
are used internally within `builder_text.py` even where
`build_website_data.py` does not import them directly. The I62 import
list in the builder is a re-export surface, not a usage census.
**Not candidates.**

### Standalone scripts with zero in-repo callers — live CLI workflows

`validate_navigation_integrity.py` (9 mentions in tracked docs),
`validate_faculty_topic_register.py` (10),
`validate_question_researcher_relevance.py` (10),
`validate_educational_layer.py` (4, also invoked by both educational
transfers), regressions 15/96/99/101/current (documented manual battery,
run at I102), `transfer_release_1_12.py` (CI/manual gate) and
`transfer_educational_layer_1_1.py` (untracked, Iteration-24 tool) are
all standalone entry points with `main()` guards. Zero callers is their
designed mode. **Not dead** — though most are absent from CI, which is
finding C-01 in `04_…md`, not a deletion rationale.

### Freeze-pinned and archived scripts — governance-referenced, untouchable

`Data/PHASE3_DATA_FREEZE_MANIFEST.json` → `validation.script_checksums`
lists 19 paths: the 15 originals now under `Scripts/archive/` (absent
at their frozen paths, excused by 15 “archived” amendments in
`Scripts/freeze_amendments.json` with `new_location`), plus
`normalize_claim_markers.py`, `validate_phase1.py`, `validate_phase2.py`,
`validate_phase3.py` present at their paths. Deleting or editing any of
these without a governance amendment breaks `verify_freeze_checksums`
(and therefore website validation). **Excluded from cleanup by design**
(see roadmap guardrails). Two amended-current files
(`validate_phase3.py`, the contradiction register) are hash-refreshed
amendments — their current bytes are the governed bytes.

### Runtime-injected CSS classes — alive despite absent static HTML

42 of 156 `global.css` selectors do not appear in any built HTML
`class="…"` attribute — but most are created by inline client scripts:
explore-trail classes (`step-group`, `step-option`, `current-card`,
`result-*`, `trail-step`), compare classes (`cell-kind`,
`cmp-cell-head`, `can-scroll-right` via `classList.toggle`), search
result classes, and KaTeX-generated markup (`katex-display`) all occur
in template literals / `classList` calls in `Site/src`. A static-HTML
scan alone would falsely condemn them. **Not candidates** on this
evidence.

## Evidence-backed candidates (the complete list)

### D-01 (P3) — Seven dead CSS class groups

Zero references in all of `Site/src` (outside their own definitions)
**and** zero occurrences in all 3,023 built HTML files:

| Class group | Definition lines (`global.css`) |
|---|---|
| `.header-meta` | 83, 407 |
| `.grid.start-grid`, `.start-grid .card`, `.start-step` | 148–150, 421 |
| `.field-toc` (+ `h2`/`ol`/`a` variants) | 290–296 |
| `.glance-grid` (+ variants) | 382–384, 422 |
| `.empty-state-note` | 393 |
| `.shortlist-actions` (+ child rule) | 448–449 |
| `.compare-tools` | 450 |

Expected benefit is tiny (a few hundred bytes of the 55 KB shipped CSS);
the value is removing archaeology that misleads future edits. Required
tests: rebuild + `validate_website` + visual spot-check of home,
institutions, compare and shortlist surfaces; DOM-level confirmation
that no script injects these names (already true for `Site/src`
strings, must be rechecked against built JS chunks at implementation
time). Effort: <1 h. Safe to automate: **no** (needs the rebuild gate).
Approval: covered by the cleanup phase scope; no separate owner
decision needed beyond the phase itself.

### D-02 (P3, evaluation only) — `validate_navigation_integrity.py` overlap

Iteration-50 route-integrity validator (165 lines) checks that internal
hrefs resolve — the same property `validate_website.py` §4 now checks
over all 3,023 pages / 164,981 links. This is genuine functional
overlap, but the standalone script has its own failure surface, docs
mentions (9), and historical role. **Recommendation: keep**; revisit
only with a diff-level equivalence proof (same link set, same failures)
at implementation time. Deleting it on similarity alone would repeat
the I100-F05 mistake in reverse. No action proposed in the roadmap
beyond documenting the overlap in the battery matrix (`06_…md`).

### D-03 (P3) — Direct `katex` dependency without an import

No `import … katex` exists in `Site/src` or `astro.config.mjs`; KaTeX
arrives via `rehype-katex` (which depends on it) and its CSS/classes are
emitted by the plugin. The direct dependency may be vestigial — or may
pin a version the build implicitly relies on. Evidence is insufficient
for removal without an install/build test, which this audit may not
perform. Classification and required verification are in `04_…md`
(C-09). **Not** labelled dead code; labelled unverified dependency.

## Assets assessment

- **No unreferenced shipped assets found.** `Site/public/` (45 files)
  is builder-generated JSON consumed by pages (discovery, search,
  compare, evidence, downloads); the favicon is referenced by
  `BaseLayout`. There are no image files in `public/` at all — diagrams
  are static SVG generated by the mermaid plugin, committed only as
  build output in `dist/`.
- **Large but load-bearing:** `discovery-index.json` (2,472,313 B) is
  fetched by the explore page; compare-index shards (≈4.42 MB) by
  compare. Splitting/lazy-loading is a performance *redesign* candidate
  (C-06, `04_…md`), not dead-weight removal.
- **Reports/screenshots (802 files, 17.9 MB incl. untracked):**
  historical evidence per I99/I102 practice. Explicitly not candidates
  merely for being unreferenced by application code.
- **Local operational artifacts:** `.playwright-mcp/` (55.7 MB,
  git-ignored) and `Scripts/__pycache__/` are local-only; deleting them
  is a workstation tidy-up with zero repository effect (P3, C-10 in
  `04_…md`), not a codebase change.

## Unreachable branches / obsolete compatibility code

No unreachable-branch finding survived checking: the former
`validate_website` subset freeze logic and frozen-lineage count loads
were already deleted by I101 (verified at I102); `release_counts`
substitutes them. The one remaining compatibility-flavoured code is
intentional: builder sanitisation of legacy public-vocabulary artefacts
(`builder_text._sanitise_*`, Phase-3/44 hygiene) protects published
pages from internal workflow strings in canonical records and is
covered by regression-current R11 checks. Removing it would be a
content-integrity regression, not a cleanup.
