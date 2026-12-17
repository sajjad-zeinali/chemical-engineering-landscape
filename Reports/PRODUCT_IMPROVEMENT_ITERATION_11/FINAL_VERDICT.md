# Final Verdict — Iteration 11: GitHub Readiness

**Date:** 2026-12-17 · **Baseline:** `CONTENT-RELEASE-1.5` (unchanged, verified)

## Verdict: `READY_WITH_BLOCKERS`

The project can be published responsibly **once the owner decisions below
are taken** and two small mechanical steps are done. Engineering is not the
obstacle: clean-room build (2,960 pages, 0 errors), validator clean (0/0,
96,385 links), freeze 109/109, Release 1.5 manifest intact (133 files), no
secrets found, largest file 3.89 MB, fully static site with subpath-safe
links.

## Technical blockers (small, well-understood fixes)

| # | Blocker | Fix | Effort |
|---|---|---|---|
| T1 | No Git repository exists | `git init` + first commit at publication time (with `.gitignore` already in place; review `git status` before adding) | minutes |
| T2 | `astro.config.mjs` placeholder `site`/`base` (`example.org`, `/che-research-landscape`) | Set both to the real GitHub Pages URL/repo subpath (or `/` for root domain) in the same owner-approved step as repo creation | 2 lines |
| T3 | `Site/README.md` stale (Release 1.2 text) | Owner-approved edit to 1.5 references, or pointer to root README | minutes |
| T4 | `summary.json` still stamped Release 1.2 | Regenerate via builder at next data build (never hand-edit) | automatic on next build |

None of T1–T4 was done here: T1/T2 require owner/publication decisions;
T3/T4 touch existing/generated files (preservation rules).

## Owner decisions required (not technical)

| # | Decision | Why it blocks | Default recommendation |
|---|---|---|---|
| D1 | **Licence package** (code / content / data) — `LICENSING_AND_RIGHTS_ASSESSMENT.md` | Publishing without a licence = all-rights-reserved by default; wrong licence for data creates real-world friction | MIT or Apache-2.0 (code) + CC0 or CC-BY-4.0 (data/content `NOTICE`) |
| D2 | **Publication scope for `Reports/`** (final reports vs. screenshots/scratch) | 51 MB of history; screenshots may show local chrome | Publish final reports; exclude `_scratch*/_working*/_external_cache.json` (already gitignored) |
| D3 | **Faculty/free-text privacy glance** | Schemas clean, prose fields unaudited line-by-line | Owner one-pass review before first push |
| D4 | **Repo identity** (owner/org + repository name) | Determines T2 values and Pages URL | Name repo `che-research-landscape` to keep current `base`, or update `base` |
| D5 | **Accessibility wording** until NVDA session done | Current evidence: keyboard + AX-tree verified; real screen-reader pass pending (Iteration 10) | Publish as "screen-reader session pending"; run 30-min NVDA protocol (`Reports/PRODUCT_IMPROVEMENT_ITERATION_10/SCREEN_READER_RESULTS.md`) to close |

## What is ready right now

- Root `README.md`, `.gitignore`, `.nvmrc` (new files, ready to commit)
- Reproducible build from clean copy (proven, incl. `npm ci` lockfile path)
- Static, Pages-compatible site; deployment needs only T2 + a workflow decision
- Security posture: no secrets, no env files, no external runtime deps,
  no absolute machine paths in source
- Data integrity: Release 1.5 authoritative; 1.1–1.4 + freeze untouched

## What remains uncertain (stated plainly)

- Exact rights basis for relicensing (authorship/ownership confirmations D1/D3)
- Whether every historical report/screenshot is intended public material (D2)
- Accessibility beyond keyboard/AX-tree evidence (D5) — **no WCAG claim made**

## Closing statement

**READY_WITH_BLOCKERS.** Take decisions D1–D5, apply T1–T4 in one short
publication step, and the repository is fit to go public. Until then:
nothing has been created on GitHub, nothing pushed, nothing deployed, and
no existing project file has been deleted, moved, renamed, or modified.
