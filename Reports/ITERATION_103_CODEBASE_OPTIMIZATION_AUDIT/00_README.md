# Iteration 103 — Codebase Optimization & Cleanup Audit

**Type:** audit and planning only. No cleanup, refactoring, deletion,
rename or move was performed. **Date:** 2026-12-20.
**Baseline:** public repository `D:\ChE_MSc_Selection\chemical-engineering-landscape`,
branch `main`, HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, with the
20 uncommitted Iteration 99 + 101 tracked changes preserved throughout
(verified before and after: 20 tracked modifications, 61 collapsed status
lines at start = 20 tracked + 41 untracked including this audit’s sibling
I102 folder). Iteration 102 report read first; its qualifications
(regression-99 hash baseline, §2b self-hash conditional, `Scripts/`
import convention) are carried into this audit’s findings.
**Constraints honoured:** read-only methods only (static reference
analysis, file measurement, and timed re-runs of read-only validators;
`validate_website.py` rewrites its report with identical content).
No dependency installed, no commit/push/deploy, internal repository not
modified, no `.env`/secret inspected, canonical data and Release 1.12
untouched. The only files created are in this folder.

## Final verdict: READY_WITH_QUALIFICATIONS

No P0 (immediate integrity/reliability) finding was identified. The
codebase is already substantially modularised (builder extracted into
`builder_*` modules in I62/I81–I84; validators de-duplicated in I101),
shipped client JavaScript is tiny (6 JS files, ~70 KB in `dist/`), and
the full validation battery is fast (measured below). Cleanup should
proceed as small, independently verifiable iterations gated by
byte-identical generated-output hashes — sequenced in
`07_PRIORITIZED_CLEANUP_ROADMAP.md`. Qualifications:

1. **Preservation snapshot first (P1 process prerequisite).** Five
   working-tree code files are untracked (`_hashing.py`,
   `release_counts.py`, `regression_iteration_99.py`,
   `regression_iteration_101.py`, `transfer_educational_layer_1_1.py`);
   the next phase must snapshot/track them before touching anything.
2. **Freeze-pinned and historical areas are excluded from cleanup.**
   `Scripts/archive/` (16 scripts), `validate_phase1/2/3.py` and 15
   archived freeze amendments are governance-referenced; “cleaning”
   them breaks freeze checksums. Historical releases and evidence
   reports are likewise retained by policy, not candidates by default.
3. **Two verifications are impossible under this audit’s read-only
   rules** and are labelled UNKNOWN, not estimated: builder/Astro-build
   wall time (not re-run) and removal of the apparently unused direct
   `katex` dependency (needs `npm ci` + build, i.e. installation).

## Headline findings (detail in the numbered reports)

| ID | Priority | Finding (short) |
|---|---|---|
| C-01 | P1 | CI (`.github/workflows/pages.yml`) gates only builder + Astro build + `validate_website`; the 106-check regression battery is local-only |
| C-02 | P1 | Untracked working-tree scripts must be snapshotted before cleanup (preservation risk, not code quality) |
| C-03 | P2 | Builder still hard-codes Release 1.12 path/ID while validators derive it from `meta.json` |
| C-04 | P2 | Remaining local SHA-256 copies in active-adjacent scripts (`transfer_educational_layer_1_2`, regressions) — I101 deferred them |
| C-05 | P2 | `validate_website` §8 re-implements Iteration-15 spot checks also run standalone — intentional defence-in-depth, but dual maintenance |
| C-06 | P2 | Public payload concentrated in `discovery-index.json` (2.47 MB) + compare/search shards; lazy/split loading is a separate, larger iteration |
| C-07 | P2 | Largest templates carry 38–43 KB inline client scripts (compare/search) vs the extracted `src/scripts/` pattern used elsewhere |
| C-08 | P3 | 7 dead CSS class groups in `global.css` (zero references in `Site/src` and in all built HTML) |
| C-09 | P3 | Direct `katex` dependency has no import in source/config (only via `rehype-katex`) — verify before any removal |
| C-10 | P3 | `validate_navigation_integrity.py` overlaps `validate_website` §4 link checking — evaluate after equivalence proof, keep until then |

Explicitly **not** candidates: all 13 components (each imported),
all 8 Astro markdown plugins (wired in `astro.config.mjs`), all
`builder_text` helpers (internally used), every standalone validator
with zero in-repo callers (documented CLI workflows, mentioned 4–20× in
tracked docs), single-use components, historical releases, and
evidence/screenshot reports.

| File | Content |
|---|---|
| 01_ARCHITECTURE_AND_INVENTORY.md | Repository map; generated vs hand-maintained vs canonical vs historical; quantitative baseline |
| 02_DEAD_CODE_AND_ASSET_FINDINGS.md | Reference-analysis method and evidence-backed candidates (mostly “not dead” verdicts) |
| 03_DUPLICATION_AND_MAINTAINABILITY.md | Genuine duplication vs intentional defence-in-depth; fragile hard-codings |
| 04_BUILD_PIPELINE_AND_DEPENDENCIES.md | Measured timings, subprocess chain, dependency analysis |
| 05_PAGE_AND_USER_EXPERIENCE_REVIEW.md | Per-area preserve/simplify/consolidate assessment (no removal candidates) |
| 06_TEST_COVERAGE_AND_RISK_MAP.md | Coverage map, under-tested modules, high-risk areas |
| 07_PRIORITIZED_CLEANUP_ROADMAP.md | Sequenced, gated implementation plan for a later iteration |
| 08_EVIDENCE_AND_MEASUREMENTS.csv | Reproducible evidence inventory (one row per measurement/finding) |
