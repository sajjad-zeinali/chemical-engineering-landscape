# 02 — Reference and Release Verification

## Deployment claims → evidence

| New claim | Pre-existing evidence |
|---|---|
| Release 1.12 is published; live site serves the 1.12 build | `Reports/ITERATION_116_FINAL_PUBLICATION/00_PUBLICATION_RESULT.md`: commit `b644fbf` on `origin/main`, Actions run `50657750864` success, live site independently verified serving Release 1.12 |
| Live URL `https://sajjad-zeinali.github.io/chemical-engineering-landscape/` | `Site/astro.config.mjs` `site:` value (unchanged since I14); corroborated by I116 live verification |
| 3,022 pages | Every production build since I118 (I127 latest) |
| Pushing `main` rebuilds/redeploys via GitHub Actions | `.github/workflows/pages.yml` (push-to-main trigger) — pre-existing mechanism, restated not invented |

No deployment date, run status beyond the recorded I116 run, or uptime guarantee is asserted.

## Archive references resolve

- `Reports/PLANNING_BASELINE_2026-12-12/` exists with all four documents (hash-verified in I130/I132).
- README mentions the path exactly twice: table row (I133) + Documentation pointer (I130, preserved).
- No other README links changed; no duplicate or dangling live links introduced (full README diff inspected — three hunks total: deployment note, table row, pre-existing I130 pointer).

## Pre-existing vs new edits (separated)

`git diff -- README.md` decomposition: (a) I133 deployment-note hunk, (b) I133 root-table hunk,
(c) I130 pointer-line hunk (pre-existing, untouched by I133). Nothing else in the file changed.
