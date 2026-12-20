# 03 — Validation results

No consolidation was performed, so validation proves the unchanged
tree is green and byte-identical to its pre-iteration state. Both
overlap paths were exercised independently (the purpose of preserving
them is only meaningful if each actually detects its own class):
§8 via the full website validator, regression-15 standalone.

## Full battery (unchanged tree)

| Command | Result | Time |
|---|---|---:|
| `verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.20 s |
| `validate_educational_layer.py` | PASS — `VERDICT: PASS` | 0.31 s |
| `transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent | 0.34 s |
| `validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.33 s |
| `regression_iteration_15.py` | PASS — all 25 current-release checks (canonical recomputation path) | 0.30 s |
| `regression_iteration_96.py` | PASS — 13/13 | 0.18 s |
| `regression_iteration_99.py` | PASS — 24/24 | 0.23 s |
| `regression_current.py` | PASS — 27/27 | 1.66 s |
| `regression_iteration_101.py` | PASS — 17/17 incl. negative fixtures (failure-propagation fixtures for the validator path) | 1.29 s |
| `validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981; §8 spot checks executed inside it | 4.11 s |

## Failure-propagation evidence (existing, re-confirmed live)

- Regression-15 exits 1 on any failed check (`sys.exit(1)` tail) and
  currently passes all 25 — its detection path is live.
- §8 failures append to the validator’s error list and flip its report
  verdict to FAIL (lines 291–292, 330); regression-101’s fixtures
  (re-run green above) prove the neighbouring validator failure
  surface (freeze/transfer/count mismatches) propagates as errors.
  The validator’s own exit-code behaviour is recorded as an
  observation in `01_…md` §5 — unchanged by this iteration.
- No failure class was removed, merged or altered: both paths above
  executed with their original code and original expectations.

## Byte-identical generated state

All 142 manifest-listed generated files hash-identical to the
Iteration 107 after-state (`differing=0`) — no builder run was needed
or performed, since no code changed. Combined tracked-diff SHA-256
before and after the battery: `c78f6be5c9cf23d012e2ea89b6ab89bb1a84b8fbb783fc08646567937dfdbed0`
(identical — validation introduced zero drift, including the
validator’s report rewrite, which is date-stable byte-identical).

## Astro build

Not re-run: no source, template, style or data file changed in this
iteration, so the I105-built `dist/` remains the exact output of the
current sources. Rebuilding would prove nothing new.
