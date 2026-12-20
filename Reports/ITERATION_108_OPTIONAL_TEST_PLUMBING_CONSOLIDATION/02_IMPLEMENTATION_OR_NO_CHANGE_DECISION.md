# 02 — Implementation / no-change decision

## Decision: NO_CHANGE_JUSTIFIED — no files modified

Step 5 is explicitly optional (“Proceed only where measurable
maintenance or execution benefits justify the change without weakening
independent validation”). Each roadmap candidate was tested against
that bar and failed it, for candidate-specific reasons documented in
`01_…md`:

| Candidate | Verdict | Decisive reason |
|---|---|---|
| Merge website §8 into regression-15 (or vice versa) | **Decline — preserve both** | Overlapping topics, disjoint derivations and failure classes (rendered-HTML vs canonical recomputation). Any merge deletes a failure class or couples the CI gate to suite fixtures. I103-C-05 already dispositioned this; re-derived from source at `01_…md` §1. |
| Cross-reference comments (§8 ↔ R15) | **Decline as code change** | The intentional-overlap documentation is now recorded in this report and I103-C-05. A one-sided comment in `validate_website.py` (the R15 side being a historical script this iteration must not modify) has no measurable effect; manufacturing a diff in a preserved file for it fails the iteration’s own test. |
| Migrate `regression_iteration_15.sha256` → `_hashing` | **Decline — prohibited** | Historical regression guard; preservation rule. Saving ≈6 lines, 1 call site. |
| Migrate `regression_current.sha` → `_hashing` | **Decline — no measurable benefit** | ≈6 lines, 0.00 s runtime, adds coupling of a stdlib-only CI suite to the untracked `_hashing` module. Equivalence is proven (I101/I106 pattern) — benefit, not correctness, is what fails. |
| Extract shared `load()` plumbing | **Decline** | Roadmap’s own negative recommendation confirmed: 15+ variants bind different bases/behaviours; extraction recreates the same shapes behind indirection. |

## What was deliberately not done

- No consolidation of §8/R15 in either direction; both execute
  unchanged (locally and in CI via the I104 steps).
- No edit to any regression script, validator, builder, workflow, or
  freeze-pinned/historical file — including no “comment-only” touches.
- No exit-code change to `validate_website.py` (observation recorded in
  `01_…md` §5 for a future scoped decision; changing CI failure
  semantics inside an optional-consolidation step would be exactly the
  unscoped behaviour change this iteration forbids itself).

## Measurable-benefit accounting (the declined upside, quantified)

| Declined change | Lines removed | Runtime saved | New failure detection | New coupling |
|---|---:|---:|---:|---|
| R15 hash migration | ~6 | 0.00 s | 0 | suite → `_hashing` |
| Current hash migration | ~6 | 0.00 s | 0 | suite → `_hashing` |
| §8/R15 merge | ~60 (one side) | ≤0.3 s | **negative** (one failure class lost) | gate ↔ suite fixtures |
| `load()` extraction | ~150 gross, ~0 net after parameters | 0.00 s | 0 | 15 scripts → new module |

Against this, the cost of touching CI-gated suites and the validator
(lost independence, re-validation burden, preservation-rule breach for
R15) is strictly positive. The correct Step-5 outcome under the
iteration’s decision rules is therefore **no change**, with the overlap
documented here so a future reader does not re-litigate the merge.

## Deliverable effect

Step 5 is complete as an assessed no-change outcome. **Step 6
(inline-script extraction for compare/search) is safe to begin** — it is
independent of everything above and untouched by this decision.
