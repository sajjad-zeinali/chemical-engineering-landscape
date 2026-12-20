# 02 — Implementation report

## Pre-removal verification (all seven groups, all rendering paths)

Each candidate name was searched, before any edit, across: all 187 files
under `Site/src/` (templates incl. component `<style>` blocks, TS/MJS
scripts, plugins — excluding only `global.css` itself where the
definitions live), all 31 `Scripts/*.py` (builder-generated strings),
89 generated content Markdown files, 67 Release-1.12 field documents,
`astro.config.mjs`, all 3,023 built HTML pages (raw text and parsed
`class="…"` tokens), and all built JS chunks. Result for **every**
candidate: **0 usage hits in every corpus**; occurrences existed only as
definitions in `global.css` (and symmetrically in the then-current built
CSS). Full per-candidate counts are in `01_CANDIDATE_EVIDENCE.csv`.

Runtime paths were checked explicitly, not assumed:

- Every `classList.add/remove/toggle/contains` call in `Site/src` was
  enumerated: only `is-open` (StatusBadge) and `can-scroll-right`
  (compare) — no candidate.
- Every `className` assignment and plugin-generated class list was
  enumerated (filter-ui: `filter-label`/`chip`; shortlist: `sr-only`;
  compare: `compare-remove`/`row-label`; gloss plugins: `term-gloss*`/
  `ctx*`; linkify: `xref-id`; mermaid: `flow-*`; math plugins:
  `math-display`/`math-inline`/`language-math`) — no candidate.
- Template-literal class construction in explore/compare/search/evidence
  (trail steps, result cards, badges) was inspected — candidate names
  never constructed, including via the dynamic `badge ${cls}` values,
  which are status classes from `publicLabels` (also zero hits).
- Markdown/KaTeX: no candidate appears in generated content or release
  field documents; KaTeX’s own classes (`katex-display`, …) are not
  candidates and were untouched.
- Near-miss fragments were resolved individually: `start-` hits are
  element IDs/headings; `glance` hits are prose; `empty-state` hits are
  `class="empty" id="empty-state"` on the questions page — all distinct
  from the candidate class names.

**Disposition: all 7 groups proven unreachable on every supported
rendering path; 0 retained for uncertainty.**

## Exact removals (`Site/src/styles/global.css`, +1/−23)

| Group | Rules removed (pre-edit line numbers) |
|---|---|
| `.header-meta` | base rule (83) + `@media (max-width:900px)` rule (407) |
| `.grid.start-grid`, `.start-grid .card`, `.start-step` | rules (148–150) + media rule (421) |
| `.field-toc` | `h2`, `ol` (multi-line), `a`, `a:hover` rules (290–296) |
| `.glance-grid` | base/`h3`/`p,li` rules (382–384) + its token in the grouped `@media (max-width:640px)` selector (422) |
| `.empty-state-note` | rule (393) |
| `.shortlist-actions` | base + child `.shortlist-toggle` rules (448–449) |
| `.compare-tools` | rule (450) |

The single `+1` line in the diff is the grouped media rule with
`.glance-grid` removed from its selector list; `.advanced-grid`,
`.result-grid`, `.step-options` and `.guide-grid` remain with identical
declarations. No adjacent rule, selector consolidation, rename or
formatting change was made anywhere else (verified by hunk inspection in
`04_…md`).

## Files changed (complete list)

| Action | Path |
|---|---|
| Modified (+1/−23) | `Site/src/styles/global.css` |
| Regenerated (git-ignored build output) | `Site/dist/**` via Astro build (§03) |
| Added (reports only) | `Reports/ITERATION_105_DEAD_CSS_CLEANUP/00_README.md` … `04_DIFF_AND_INTEGRITY.md` |
| Deleted / renamed / moved | **None** |

No generated scientific data was modified in tracked files: the tracked
diff after this step is exactly the prior 21 files plus `global.css`;
`Data/Releases` shows no diff, and no builder run was performed (the
Astro build consumes generated data read-only).

## Before-state / reversibility

`global.css` was unmodified at HEAD before this step, so its before-state
is the HEAD blob (`9697a5b`); the Iteration 104 snapshot (all five
untracked files + tracked-20 hashes + `pages.yml`) was verified intact
before and after, and the 21-file preservation check in `04_…md` passes.
