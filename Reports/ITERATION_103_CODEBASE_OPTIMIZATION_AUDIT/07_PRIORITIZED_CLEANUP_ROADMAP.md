# 07 — Prioritized cleanup roadmap

Sequenced as small, independently verifiable iterations. Each step
stands alone: it can be committed, reverted, or deferred without
affecting the others. **Nothing below is implemented by Iteration 103.**
“Gate” = the exact evidence required before moving on. Effort estimates
are planning-grade (this machine, single developer) and labelled as
estimates, not measurements.

## Guardrails for every step (P0-protection)

- Never touch: `Data/Releases/**`, canonical registers, `Scripts/archive/**`,
  `validate_phase1/2/3.py`, freeze manifest/amendments bytes,
  tracked historical reports, or the internal repository.
- Preserve the I99+I101 working-tree change set until the owner’s
  commit decision; snapshot hashes first (Step 0).
- Deterministic-output rule: any builder-path change must reproduce
  all 76 generated files byte-identically (hash before/after — the
  I101 method). Any validator change must keep the battery green and
  `Reports/WEBSITE_VALIDATION_REPORT.md` explicable line-by-line.
- `transfer_release_1_11 --verify-only` stays red by design (F01);
  do not “fix” it in cleanup.

## Step 0 — Preservation snapshot (P1, prerequisite, ~15 min)

Record SHA-256 for the 20 tracked-modified files’ diff and the 5
untracked code files (`_hashing.py`, `release_counts.py`,
`regression_iteration_99.py` incl. the I102 baseline `920c90f8…`,
`regression_iteration_101.py`, `transfer_educational_layer_1_1.py`),
plus HEAD `3eeaf50`. *Gate:* snapshot written to the iteration report;
working tree untouched. Automatable: yes (hash script). Approval:
owner commit decision for when these become tracked.

## Step 1 — CI regression gate (C-01, P1, ~1 h + one CI run)

Add the five regression suites to `.github/workflows/pages.yml` after
`validate_website` (dist already built there). *Gate:* full workflow
green on a push/manual run; local battery re-run matches. Risk: low.
Automatable: mechanical edit, but **explicit owner approval** (CI +
Pages enablement are owner-controlled).

## Step 2 — Dead CSS removal (D-01/C-08, P3, ~1 h)

Delete the 7 dead class groups from `global.css`, rebuild, re-run
website validation + regressions, spot-check home/institutions/
compare/shortlist at desktop + 390 px. *Gate:* dist class audit shows
zero remaining references; shipped CSS shrinks by the removed bytes;
no visual delta. Risk: low. Automatable: no. Approval: phase scope.

## Step 3 — Educational-transfer hash migration (C-04 partial, P2, ~1 h)

Migrate `transfer_educational_layer_1_2.py` to `_hashing.sha256_file`
(alias `sha256`, I101 pattern). *Gate:* `validate_educational_layer`
passes; educational package hash (`92e805e5…` pin in transfer 1.12)
unchanged; transfer 1.12 `--verify-only` still PASS. Explicitly leaves
phase/archive/regression-local copies alone. Risk: low. Approval:
phase scope.

## Step 4 — Builder release-ID derivation (C-03, P2, 1–3 h)

Single-source the release ID (derive from verified manifest/meta with
an assertion tying builder, `meta.json` and validators together).
*Gate:* byte-identical regeneration (all 76 files hash-equal) + full
battery + transfer verify. Risk: medium (release gate). Automatable:
no. Approval: phase scope (explicit design choice within the step).

## Step 5 — Optional test/plumbing consolidation (C-05 docs, C-11, P3, ~1 h)

Cross-reference comments between website §8 and regression-15;
optionally migrate `regression_current`/`regression_15` hash helpers to
`_hashing` in the same step (each suite must still pass its full count:
27/27, 25/25). *Gate:* battery green; report check-list unchanged.
Risk: low. Approval: phase scope. Skip `load()`-helper extraction
across validators unless needed by new code (negative recommendation
from `03_…md`).

## Step 6 — Inline-script extraction (C-07, P2, 2–5 h per page)

Extract compare, then search, inline scripts into
`Site/src/scripts/*.ts` modules (explore/evidence only if the pattern
proves cheap). *Gate per page:* Astro build + `astro check` clean +
website validation + live interaction checks (keyboard focus,
deep-links, compare selection, search facets) mirroring I99’s method.
Risk: medium. Automatable: no. Approval: phase scope.

## Step 7 — Payload sharding design (C-06, P2, 1–3 days, separately scoped)

Design + implement discovery/compare shard splitting with new
completeness assertions (node/edge counts per shard, explore/compare
live journeys, mobile check). *Gate:* all I102/I103 battery checks
adapted and green; before/after first-load byte measurement recorded
(real numbers, this time from a browser run). Risk: medium-high.
Automatable: no. **Approval: explicit separate iteration** — do not
fold into Steps 1–6.

## Explicitly deferred / not recommended

- `katex` direct-dependency removal (C-09): only inside a future
  dependency-verification step with `npm ci` + full build; expected
  benefit near-zero, so bundle opportunistically, never standalone.
- `validate_navigation_integrity` retirement (D-02): keep; revisit
  only with equivalence proof.
- Builder further modularisation beyond C-03: optional, one extraction
  per verifiable iteration, byte-identical gate — no big-bang refactor.
- Historical releases/transfers/reports archival (LFS, submodules,
  pruning): owner policy decision beyond cleanup; default is retain.
- §2b self-hash hardening + import-convention guard (I102 Q3): fold
  into Step 4 or 5 if touched files coincide; otherwise its own
  30-minute gated change with regression-101 fixture extension
  (self-hash-file deletion must then FAIL §2b).

## Priority summary

| Priority | Items | First step |
|---|---|---|
| P0 | *None found* — no action | — |
| P1 | C-01 CI gate; Step-0 preservation snapshot (process) | Steps 0–1 |
| P2 | C-03 builder release ID; C-04 edu-transfer hashing; C-06 payload (separate); C-07 script extraction | Steps 3, 4, 6, 7 |
| P3 | D-01 dead CSS; C-09 katex verify; C-05/C-11 docs & optional migrations; D-02 keep | Steps 2, 5 |

Recommended execution order: **0 → 1 → 2 → 3 → 4 → (5 optional) → 6 →
7 (separate approval)**. Each step ends with the I102 battery
(freeze · transfer 1.12 · discovery · regressions 15/96/99/current/101 ·
website validation) green before the next begins.
