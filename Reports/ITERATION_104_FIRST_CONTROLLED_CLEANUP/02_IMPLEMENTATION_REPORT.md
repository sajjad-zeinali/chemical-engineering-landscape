# 02 — Implementation report (roadmap Step 1 only)

## Roadmap item implemented

> **Step 1 — CI regression gate (C-01, P1).** Add the five regression
> suites to `.github/workflows/pages.yml` after `validate_website`
> (dist already built there). *Gate:* full workflow green on a
> push/manual run; local battery re-run matches. Risk: low.
> (Iteration 103, `07_PRIORITIZED_CLEANUP_ROADMAP.md`)

Rationale (I103 `04_…md` C-01): the workflow built and validated the
site but never ran the 106-check regression battery, so a regression
only a manual local run catches could ship behind a green CI build.
The five suites are stdlib-only, read-only against generated data and
the just-built `dist/`, and cost ~2 s of the measured local battery —
the cheapest reliability gate available.

## Exact change made

One file modified: `.github/workflows/pages.yml` — a **pure insertion
of 10 lines (+10/−0)**, between the existing “Validate built site”
step and the `upload-pages-artifact` step. No existing line was
modified, reordered or deleted; triggers, permissions, concurrency,
job structure, builder command, Node/Python setup and deploy job are
byte-identical to before.

```diff
       - name: Validate built site
         run: python Scripts/validate_website.py
+      - name: Run regression suite (current release)
+        run: python Scripts/regression_current.py
+      - name: Run regression suite (Iteration 15)
+        run: python Scripts/regression_iteration_15.py
+      - name: Run regression suite (Iteration 96)
+        run: python Scripts/regression_iteration_96.py
+      - name: Run regression suite (Iteration 99)
+        run: python Scripts/regression_iteration_99.py
+      - name: Run regression suite (Iteration 101)
+        run: python Scripts/regression_iteration_101.py
       - uses: actions/upload-pages-artifact@v3
         with:
           path: Site/dist
```

After-state file: 2,202 bytes, SHA-256
`afd286547fa39c3d771e303cc3393f144e16448162d41808c95e2cf9473a5943`
(before: `2fc85032809fac5dfd1393c0a7b2d7e47a38df83e168bca4203f0416365aa469`).

## Behaviour preservation and fail-closed semantics

- Existing CI behaviour is preserved verbatim up to the insertion
  point; the new steps reuse the already-configured Python 3.11
  (`setup-python` is an earlier step) and run from the repository root,
  matching every suite’s documented invocation
  (`python Scripts/regression_*.py`).
- GitHub Actions `run:` steps fail the job on non-zero exit, and
  subsequent steps default to running only on success — so a
  regression failure now stops the job **before** artifact upload and
  deployment. Nothing was weakened or replaced: `validate_website`,
  the builder checksum gate, `npm ci` exact-lockfile install and the
  Astro build all still gate the upload exactly as before, with the
  five suites added as additional gates.
- The suites are read-only against the CI workspace (regression-101’s
  fixtures live in the runner temp directory and are removed), so the
  uploaded `Site/dist` artifact is unaffected by their execution.

## Files changed by this iteration (complete list)

| Action | Path |
|---|---|
| Modified (+10/−0) | `.github/workflows/pages.yml` |
| Added (reports only) | `Reports/ITERATION_104_FIRST_CONTROLLED_CLEANUP/00_README.md` … `04_DIFF_AND_INTEGRITY.md` |
| Added (outside repo) | Snapshot under `C:\Users\AST\AppData\Local\Temp\opencode\iteration104-baseline-snapshot\` (`01_…md`) |
| Deleted / renamed / moved | **None** |

No other existing file was modified. In particular: no Python code, no
`global.css` (Step 2 not started), no builder/validator/test code, no
canonical/release data, no frozen or archived script.

## Qualification carried from the roadmap gate

Step 1’s gate includes “full workflow green on a push/manual run”.
This iteration may not push, and Pages enablement is owner-controlled
(the workflow header describes it as inert until the owner pushes and
enables Pages). The workflow therefore has **not yet executed on
GitHub**. Locally, the identical five commands pass before and after
the edit (`03_…md`), and the workflow file parses as valid YAML with
the expected 13 steps (8 original + 5 new). The first real CI run —
on the owner’s next push or manual dispatch — is the remaining gate
evidence, and is recorded as the sole qualification in `00_README.md`.
