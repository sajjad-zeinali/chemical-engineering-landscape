# 03 — Validation results

Method: the full I102 battery was run **before** the edit (baseline,
after the snapshot) and **after** the edit, with identical commands
from the repository root. Logs are preserved in the snapshot folder
(`battery_before.log`, `battery_after.log`). Timings are measured on
this machine (Python 3.11.15); check counts are suite-reported.

## Before-state battery (baseline, `pages.yml` unmodified)

| Command | Result | Time |
|---|---|---:|
| `python Scripts/verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.20 s |
| `python Scripts/transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent | 0.37 s |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.31 s |
| `python Scripts/regression_iteration_15.py` | PASS — all current-release checks | 0.27 s |
| `python Scripts/regression_iteration_96.py` | PASS — 13/13 | 0.23 s |
| `python Scripts/regression_iteration_99.py` | PASS — 24/24 | 0.23 s |
| `python Scripts/regression_current.py` | PASS — 27/27 | 1.66 s |
| `python Scripts/regression_iteration_101.py` | PASS — 17/17 incl. negative fixtures | 1.42 s |
| `python Scripts/validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 | 4.82 s |

## After-state battery (Step-1 edit applied)

| Command | Result | Time |
|---|---|---:|
| `python Scripts/verify_freeze_checksums.py` | PASS — verified 92, amended 17, problems 0 | 0.36 s |
| `python Scripts/transfer_release_1_12.py --verify-only` | PASS — source 133, public 125, exclusions absent | 0.86 s |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, errors 0, warnings 0 | 0.51 s |
| `python Scripts/regression_iteration_15.py` | PASS — all current-release checks | 0.54 s |
| `python Scripts/regression_iteration_96.py` | PASS — 13/13 | 0.34 s |
| `python Scripts/regression_iteration_99.py` | PASS — 24/24 | 0.35 s |
| `python Scripts/regression_current.py` | PASS — 27/27 | 2.53 s |
| `python Scripts/regression_iteration_101.py` | PASS — 17/17 incl. negative fixtures | 1.73 s |
| `python Scripts/validate_website.py` | PASS — errors 0, warnings 0, pages 3,023, links 164,981 | 6.16 s |

**Before/after identical:** every command passes in both runs with the
same terminal summaries; only wall-clock jitter differs. The CI edit
touches no code path these suites exercise, so no output change was
possible — confirmed empirically.

## Targeted tests for the change itself

| Check | Result |
|---|---|
| YAML parse of `.github/workflows/pages.yml` (PyYAML `safe_load`) | PASS — 13 build steps enumerated in order: checkout, setup-python, builder, setup-node, `npm ci`, Astro build, `validate_website`, **5 new regression steps**, upload-pages-artifact |
| Step names/commands match existing suite paths | PASS — all five `Scripts/regression_*.py` paths exist and are the exact files just executed locally (27/25/13/24/17 checks) |
| Diff shape of target file | PASS — `git diff` shows +10/−0, single hunk, zero modified/deleted existing lines |
| Existing-step preservation | PASS — all 8 pre-existing steps, triggers, permissions and the deploy job are byte-identical (diff contains insertions only) |
| Local execution of the exact CI commands | PASS — the five new steps’ commands were run verbatim as part of both batteries above |

## Not run, by design

- The GitHub Actions workflow itself: no push is permitted in this
  iteration (see the qualification in `00_README.md` / `02_…md`). The
  first owner push or manual dispatch completes that gate.
- Builder/Astro rebuild: unnecessary — the change is CI-configuration
  only and cannot affect generated output; the battery’s dist-based
  assertions already pass against the existing build, byte-identically
  before and after.
- Browser/screenshot suites: no site code changed; nothing in the
  evidence suggests a reason to re-run them (per I102 scope discipline).

All acceptance criteria that are locally verifiable **PASS**.
