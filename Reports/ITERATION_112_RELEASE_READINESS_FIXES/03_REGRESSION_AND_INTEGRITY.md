# 03 — Regression and Integrity Verification

Method: the three edited files were copied into the existing isolated replica (temp directory; the working tree was never rebuilt or rewritten by this iteration except the three authorized file edits). Builder, build, and battery ran there; in-tree runs were limited to read-only checks (freeze, discovery validator without `--output`, regression_101 whose fixtures live in temp dirs and are removed).

## 1. Results (all with the fixes in place)

| Check | Where | Result | Exit |
|---|---|---|---:|
| `regression_iteration_101.py` (incl. 2 new I112 exit-semantics fixture checks; 19 total) | in-tree + replica | ALL PASS | 0 |
| Builder regeneration | replica | PASS; **155/155 generated files byte-identical** before/after (same-day date scope, as before) | 0 |
| Production build `npm run build` | replica | PASS — 3,022 pages in 39.86 s | 0 |
| `validate_website.py` | replica | PASS — errors 0, warnings 0, pages 3023, links 164981; **now also proven to exit 0 on success** | 0 |
| `validate_discovery_relationships.py` | in-tree + replica | PASS — nodes 2997, edges 15127, errors 0, warnings 0 | 0 |
| `verify_freeze_checksums.py` | in-tree + replica | PASS — verified 92, amended 17, problems 0 (edited validator is not freeze-pinned; no amendment needed) | 0 |
| `regression_current.py` | replica | PASS — 27 checks | 0 |
| `regression_iteration_15.py` | replica | PASS — 26 checks | 0 |
| `regression_iteration_96.py` | replica | PASS — 13 checks | 0 |
| `regression_iteration_99.py` | replica | PASS — 24 checks | 0 |
| `validate_tier3_glosses.py` (standalone) | replica | PASS (6 approved / 4 rejected) | 0 |
| `validate_term_glosses.py` | replica | PASS (80 approved) | 0 |
| `validate_educational_layer.py` | replica | PASS — errors 0 | 0 |

CI regression battery total is now **109 checks** (27+26+13+24+19), all exit-coded, plus the website and discovery validators ahead of them.

## 2. Failure-path demonstrations (both P1s now block)

| Path | Demonstration | Outcome |
|---|---|---|
| Website validation failure → non-zero | Persistent fixture: clean root exits 0 / report PASS; deleting `about/index.html` → exits 1 / `errors 1` / report FAIL naming the artifact (`01_…md`) | Blocks CI "Validate built site" step |
| Validator crash → non-zero | Broken-root copy (no freeze manifest) → traceback `FileNotFoundError`, exit 1 | Never success |
| Subprocess failure inside validator → non-zero | Pre-existing design (freeze/gloss/tier-3 exit codes appended to `errors`) now reaches the exit status via the new tail | Blocks |
| Discovery integrity failure → non-zero + CI block | Replica tamper (`edge_count` +1) → validator FAIL exit 1; restored → PASS exit 0; workflow order/`needs` proven by YAML parse (`02_…md`) | Blocks upload + deploy |
| Regression failure → non-zero | Unchanged, pre-existing suite semantics (all suites `sys.exit(1)` on failure), re-confirmed green here | Blocks |

## 3. Integrity invariance

- **Release 1.12:** unchanged — `verify_freeze_checksums` PASS and builder gate ("release files verified: 125") in replica; no file under `Data/` was edited (hash gate in `04_…md`).
- **Scientific / generated source data:** unchanged — replica builder run produced 0 changed files among the 155 manifest-listed outputs vs the working tree; the working tree's generated files were not touched at all (build/validation ran in the replica; in-tree `validate_website` was not re-run, so `Reports/WEBSITE_VALIDATION_REPORT.md` keeps its prior hash).
- **Warnings-only state:** `validate_website` still exits 0 with warnings (none currently: errors 0, warnings 0), preserving the report's existing PASS criteria exactly.

## 4. Limitations

- Hosted GitHub Actions still unexecuted (owner push required) — YAML structure and identical local commands are the available evidence.
- The exit-semantics fixture stubs the two gloss subprocess validators (by design; their logic keeps its own suites) and uses empty-but-consistent synthetic data (empty freeze/release file lists) — it proves exit propagation, not full-scale validation, which the replica battery covers separately.
- Builder byte-identity is same-date scoped (the `generated` date field), identical to every prior iteration's standard.
