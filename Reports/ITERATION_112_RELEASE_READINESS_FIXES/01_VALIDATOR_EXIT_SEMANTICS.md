# 01 — Validator Exit Semantics (Fix 1, F-111-01)

## Problem (as audited)

`Scripts/validate_website.py` ended by writing `Reports/WEBSITE_VALIDATION_REPORT.md` (verdict PASS/FAIL derived from the `errors` list) and printing the counts — but contained no `sys.exit`/`SystemExit` anywhere (grep-verified at I111). Every path therefore exited 0: under CI, "Validate built site" could not fail, and artifact upload/deploy proceeded regardless of freeze-governance (§1), derived-manifest (§2), release-manifest (§2b), route-count (§3), link (§4), search-shard (§5), or spot-check (§8) failures. No downstream regression re-checks those classes against the real tree.

## Change (4 lines, tail of file, after all existing output)

```python
# Iteration 112 (F-111-01): propagate the verdict to callers/CI -- any
# validation error must exit non-zero (this script formerly always
# exited 0, so a FAIL report could not fail the CI gate).
raise SystemExit(1 if errors else 0)
```

Properties:

- **Smallest correct change:** report writing and every print above it are untouched and execute first; `errors` is the same list that drives the report verdict, so exit status and report can never disagree (warnings alone still exit 0 — the report's PASS criteria are unchanged).
- **Exceptions:** uncaught exceptions (e.g. missing freeze manifest at line 29) already propagated as tracebacks with exit 1 before this change and still do — demonstrated on a broken-root copy (missing `Data/PHASE3_DATA_FREEZE_MANIFEST.json` → `FileNotFoundError`, exit 1). The §1/§2b/§3/§8 try/except blocks append to `errors` rather than exiting, so rescued failures also exit 1 via the new tail. Nothing converts a failure into success.
- **Caller compatibility:** the only in-repo callers are the CI step (`python Scripts/validate_website.py`) and documented manual CLI use (README/CONTRIBUTING). No programmatic caller consumed its exit-0-always behaviour. Subprocess behaviour is unchanged: §1 freeze delegation and §8 gloss/tier-3 subprocesses already keyed off *their* exit codes into `errors`; the script's own code now flows the same way to its callers.
- **Not freeze-pinned:** `validate_website.py` is not among the freeze `script_checksums` (verified: clean freeze run after the edit, "problems: 0"), so no governance amendment was required. Historical `validate_phase1/2/3.py` (same no-exit pattern, freeze-pinned, not in CI) were deliberately not touched.

## Focused tests (persistent, in `Scripts/regression_iteration_101.py`)

Regression_101 gains a minimal-root fixture (`make_website_fixture`, ~90 lines) that copies the **real** `validate_website.py`, `_hashing.py`, `release_counts.py`, and `verify_freeze_checksums.py` into a temp root and satisfies every section with synthetic empty-but-consistent data: freeze manifest with no files (real freeze verifier passes), a two-field/one-method/one-publication fake release with correct manifest hashes and self-checksum, empty website-data manifest recording that manifest's SHA, complete §3 artifact set including a 2,000-URL sitemap and the canonical/OG homepage markers, the six required search shards at matching counts, and the §8 dist-page needles (EM-01 panels, TF-01 xref, trends hiding, PUB-0003, MTH-010, TEC-001, evidence legend). The two gloss subprocess validators are stubbed to exit 0 — their logic is covered by their own suites; this fixture tests *this script's* exit propagation only. Two new checks (suite now 19 checks):

| Check | Procedure | Result |
|---|---|---|
| `I112 fixture: clean website root exits 0 (errors 0, report PASS)` | Run copied validator on the clean fixture | exit 0, stdout `errors 0`, report verdict PASS |
| `I112 fixture: validation failure exits 1 (errors 1, report FAIL)` | Delete `dist/about/index.html`; re-run | exit 1, stdout `errors 1`, report FAIL with "Missing build artifact: about/index.html" |

Both pass in-tree (`python Scripts/regression_iteration_101.py`, exit 0, fixtures in temp dir auto-removed) and in the replica battery. The suite's own exit code remains driven by its `failures` list, so a future exit-semantics regression fails CI's regression_101 step as well as the (now enforced) website-validation step — defence in depth rather than substitution.
