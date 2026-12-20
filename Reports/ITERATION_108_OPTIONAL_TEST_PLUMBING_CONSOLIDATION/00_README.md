# Iteration 108 — Optional Test/Plumbing Consolidation (Roadmap Step 5)

**Type:** assessment-first execution of the explicitly optional Step 5
from the Iteration 103 roadmap, after reading Iterations 103–107.
**Date:** 2026-12-20. **Baseline:** HEAD
`3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, branch `main`.

> **Count discrepancy (evidence governs):** the task brief states
> “preserve all 25 existing tracked modifications”, but the measured
> working tree at audit start — and still at close — has **23**
> (`git diff --name-only HEAD`, listed in `04_…md`): the 20 from
> I99/I101, `pages.yml` (I104), `global.css` (I105), and
> `transfer_educational_layer_1_2.py` (I106), with `build_website_data.py`
> already counted inside the 20. All 23 were preserved byte-for-byte;
> no 24th/25th modification exists to preserve. Combined-diff SHA-256
> before and after this iteration: `c78f6be5…` (identical).

## Verdict: NO_CHANGE_JUSTIFIED

No code was changed, because no Step-5 candidate survives the
iteration’s own bar (“measurable benefit, all independent guarantees
preserved, no new coupling”):

1. **Website §8 ↔ regression-15 overlap — preserve both.** The overlap
   is topical only. §8 asserts derived-artifact consistency and
   *rendered-HTML* properties (EM-01 panels, TF-01 linkification,
   trends hiding, PUB-0003/MTH-010/TEC-001/evidence page text) inside
   the CI website gate; regression-15 *recomputes expected values from
   the canonical release* (all-67-fields claim/source breakdowns,
   registered counts, DOI/authorship semantics) without trusting
   derived outputs. Different inputs, different failure classes —
   textbook defence-in-depth already dispositioned at I103-C-05.
   Merging either way deletes a failure class (§2 of `01_…md`).
2. **Hash-helper migration in regression-15 — declined.** The suite is
   a historical regression guard (repointed once, at I39, with an
   explicit warning against reusing its guard for other eras); this
   iteration’s preservation rule forbids modifying historical
   regression scripts. Its `sha256()` is used exactly once; the saving
   would be ~6 lines with zero runtime change.
3. **Hash-helper migration in regression-current — declined.** Same
   ~6-line saving, zero measurable runtime/maintenance benefit, in
   exchange for coupling a deliberately stdlib-only, CI-gated suite to
   the untracked `_hashing` module. Fails the measurable-benefit bar.
4. **Cross-reference comments — declined as a code change.** The
   intentional-overlap documentation now lives in this report (and at
   I103-C-05 / I105–I107 lineage). A comment added only to
   `validate_website.py` (the regression-15 side being off-limits) has
   no measurable effect and would manufacture a diff in a preserved
   file for documentation already recorded here.
5. **`load()`-helper extraction — declined**, per the roadmap’s own
   negative recommendation: the 15+ `load` variants bind different
   bases (release, repo root, data dir) and are not actually identical.

**Independent validation guarantees: fully preserved** — both checks
run unchanged, in CI and locally; the full battery is green
(`03_…md`). **Exact files changed: none** (this report folder only).
**Measurable benefit of the declined changes: ≈12 lines of test-code
duplication removed, 0.00 s runtime, 0 new failure detection** — i.e.
none that meets the bar. One pre-existing observation is recorded for a
future scoped decision (not a Step-5 candidate, not changed here):
`validate_website.py` reports FAIL in its report but exits 0
(it never calls `sys.exit` on its own errors) — see `01_…md` §5.

**Step 5 is complete as an evidence-based no-change outcome, and
Step 6 (inline-script extraction) is safe to begin** as its own
iteration. Stop honoured: no commit, push or deployment.

| File | Content |
|---|---|
| 01_OVERLAP_AND_DEPENDENCY_ANALYSIS.md | Assertion-level §8↔R15 mapping, execution paths/costs, independence analysis, per-candidate dispositions |
| 02_IMPLEMENTATION_OR_NO_CHANGE_DECISION.md | Decision record: candidates examined, measurable-benefit tests, why no change |
| 03_VALIDATION_RESULTS.md | Full battery on the unchanged tree; byte-identical generated-state proof |
| 04_DIFF_AND_INTEGRITY.md | Zero-diff proof, 23-file preservation, count-discrepancy note, readiness for Step 6 |
