# Iteration 105 — Evidence-Gated Dead CSS Removal (Roadmap Step 2)

**Type:** implementation of Step 2 only from
`Reports/ITERATION_103_CODEBASE_OPTIMIZATION_AUDIT/07_PRIORITIZED_CLEANUP_ROADMAP.md`,
after reading the Iteration 103 and 104 reports. **Date:** 2026-12-20.
**Baseline:** HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, 21 tracked
modifications at start (20 from Iterations 99+101 plus the Iteration 104
CI workflow change), verified Iteration 104 snapshot intact before and
after.

## Verdict: PASS

- **CSS groups removed: 7 of 7** (`.header-meta`, `.start-grid`/`.start-step`,
  `.field-toc`, `.glance-grid`, `.empty-state-note`, `.shortlist-actions`,
  `.compare-tools`). **Retained due to uncertainty: 0.** Every candidate
  was proven unreachable across static templates, component styles,
  runtime JavaScript/TypeScript class construction, Markdown/KaTeX
  rendering, all 3,023 built HTML pages, built JS chunks, and
  responsive/state-dependent definitions — see
  `01_CANDIDATE_EVIDENCE.csv`.
- **Exact files changed (tracked): 1** — `Site/src/styles/global.css`
  (+1/−23; the single insertion is the retained grouped media-query line
  with only `.glance-grid` removed from its selector list). No adjacent
  CSS altered, no consolidation, renaming or formatting cleanup. Plus
  this report folder; `Site/dist/` was rebuilt (git-ignored output).
- **Validation:** Astro build PASS (3,022 pages, 30.76 s reported);
  shipped CSS 55,055 → 53,873 bytes (−1,182 B); class selectors 156 → 148
  with exactly the 8 candidate class names removed and none added;
  full battery PASS (freeze, transfer 1.12, discovery, regressions
  15/96/99/current/101, website validation 0/0 · 3,023 pages · 164,981
  links); browser spot-checks PASS on rebuilt output at desktop and
  mobile sizes (home, institutions, compare, explore) with zero
  candidate elements in any live DOM and no horizontal overflow.
- **Integrity:** all 21 pre-existing modifications preserved (per-file
  hashes re-verified against the Iteration 104 snapshot manifest; the
  I104 `pages.yml` hash is unchanged at `afd28654…`); generated
  scientific data and Release 1.12 unchanged (`Data/Releases` diff
  empty; tracked diff is exactly the prior 21 files + `global.css`);
  snapshot copies intact. No commit, push or deployment.

**Step 2 is complete, and Step 3 (educational-transfer hash migration)
is safe to begin** as its own separately scoped iteration.

| File | Content |
|---|---|
| 01_CANDIDATE_EVIDENCE.csv | Candidate-to-evidence table (one row per group, all corpora) |
| 02_IMPLEMENTATION_REPORT.md | Exact removals, files changed, preservation of adjacent CSS |
| 03_VALIDATION_RESULTS.md | Build, CSS audit, battery, browser results |
| 04_DIFF_AND_INTEGRITY.md | Final diff, integrity/preservation verification, readiness for Step 3 |
