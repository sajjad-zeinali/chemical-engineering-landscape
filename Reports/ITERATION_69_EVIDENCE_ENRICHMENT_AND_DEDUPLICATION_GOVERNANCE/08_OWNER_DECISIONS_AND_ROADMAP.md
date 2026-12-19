# Owner Decisions (not executed) and Iteration 70 Roadmap

## Owner decision 1 — Install `@astrojs/check` (separate approval)

- **What:** add `@astrojs/check@0.9.12` + `typescript@5.9.3` as
  devDependencies in `Site/`.
- **Compatibility (reconfirmed I69):** Astro locked at 5.18.2;
  `@astrojs/check@0.9.12` peers `typescript ^5.0.0 || ^6.0.0`
  (5.9.3 present transitively); 0.9.x is the Astro-5 line.
- **Commands (exact, for the approval step):**
  `cd Site && npm install --save-dev @astrojs/check@0.9.12 typescript@5.9.3 && npm run check`
- **Expected lockfile impact:** adds `@astrojs/check`,
  `@astrojs/language-server` and small transitives (chokidar, kleur,
  yargs, vscode-languageserver family); dev-only, no runtime/site
  output change. Risk: first-run diagnostics may surface pre-existing
  `.astro` typing findings — triage before fixing; do not let the
  checker block unrelated work.
- **Status:** NOT executed in I69 (no package/lockfile change made).

## Owner decision 2 — Commit the 41 recovered historical files internally

- **What:** one commit in `D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape`
  adding `Reports/PRODUCT_DECISION_AUDIT_60/`,
  `Reports/ITERATION_63_STUDENT_VALUE_COMPLETION/`,
  `Reports/ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW/`,
  `Reports/ITERATION_65_PUBLICATION/` (41 files, ~800 KB incl. screenshots).
- **Verification before committing:** SHA-256 manifest in
  `Reports/ITERATION_67_PROJECT_RECORD_RECOVERY/recovered_file_sha256.json`
  (re-verified intact 41/41 in I68; I69 touched nothing).
- **Suggested command shape (owner executes):**
  `git -C <internal> add Reports/PRODUCT_DECISION_AUDIT_60 Reports/ITERATION_63_STUDENT_VALUE_COMPLETION Reports/ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW Reports/ITERATION_65_PUBLICATION`
  then commit with a records-preservation message; optionally mirror
  off-machine. Do not publish to the public repository (I65 boundary).
- **Status:** NOT executed in I69.

## Iteration 70 roadmap (recommended)

1. **Abstract provenance intake (owner-authorized):** if abstracts are
   ever recorded into canonical publication records with source URL,
   publisher, retrieval date, and completeness flags (policy in
   `02_…`), re-adjudicate the 6 queue cases + 3 provisionals on T2
   evidence. This is the only identified unlock for sibling ambiguity.
2. **Governed deduplication execution (owner-authorized canonical
   change):** proposal in `03_…` — survivor/superseded flags, link
   migration, count recomputation, rollback = single-commit revert.
   Expected effect: 219 → 215 distinct works if all 4 groups collapse.
3. **Discovery recall fix:** spelling-variant handling
   (modelling/modeling) + verified-title tokens in title-first
   discovery, re-audited before any admission.
4. **Owner decisions above** (astro check install; internal commit) —
   small, unblocking, and explicitly separated from evidence work.
5. Reassess provisional admissions (AUT-007, SUT-028, AUT-009,
   SUT-014-EN-20, SUT-024-PS-12) only on new evidence, never on age
   or coverage pressure.
