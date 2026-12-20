# 04 — Validation Results

## 1. Direct tests of the shared utilities (post-extension)

`py_compile` on all 3 touched files: exit 0. Known-answer + equivalence test run: **9/9 PASS**,
including `sha256_bytes(b"")` and `sha256_bytes(b"abc")` against FIPS 180-4 vectors, a 1 MiB+7
byte input vs `hashlib`, canonical-JSON bytes vs the old inline form, `sha256_file` vs independent
whole-file `hashlib` on three repo files (incl. the 1.39 MB compare shard), `Path` acceptance,
and `FileNotFoundError` on missing files.

## 2. Affected validators — independent before/after comparison

Baselines captured pre-edit; post-edit outputs compared **byte-for-byte**:

| Validator | Pre-edit | Post-edit | Output identical? |
|---|---|---|---|
| `regression_current.py` | exit 0 — 27 checks, 27 passed, 0 failed | exit 0 — 27/27 | **Yes — log bytes identical** |
| `validate_term_glosses.py` | exit 0 — PASS, fingerprint `6afda9e3…` | exit 0 — PASS, same fingerprint | **Yes — log bytes identical** |

Pre-edit equivalence probe (§02) additionally proved identical digests local-vs-shared on
small/large/empty files before any edit was made.

## 3. Full CI battery (all suites from `.github/workflows/pages.yml`, unmodified)

| Command | Exit | Result |
|---|---|---|
| `python Scripts/validate_website.py` | 0 | errors 0 warnings 0 pages 3023 links 164981 (incl. freeze + gloss subprocess gates) |
| `python Scripts/validate_discovery_relationships.py` | 0 | nodes 2997 edges 15127 errors 0 warnings 0 |
| `python Scripts/regression_current.py` | 0 | 27/27 |
| `python Scripts/regression_iteration_15.py` | 0 | ALL CURRENT-RELEASE REGRESSION CHECKS PASSED |
| `python Scripts/regression_iteration_96.py` | 0 | ALL ITERATION 96 CHECKS PASSED |
| `python Scripts/regression_iteration_99.py` | 0 | ALL ITERATION 99 CHECKS PASSED |
| `python Scripts/regression_iteration_101.py` | 0 | ALL ITERATION 101 CHECKS PASSED |

Website rebuild was **not necessary**: no builder/site behavior changed (the builder reaches
`_hashing` only through the untouched `builder_io` delegate). As positive proof, the builder was
re-run anyway and its output hash-compared: **176/176 generated files byte-identical** to the
post-I118 baseline (0 removed / 0 added / 0 changed; manifest date same-day). The I118-built
`dist/` used by the validators above is therefore exactly the dist the unchanged builder produces.

## 4. Incidental generated artifact (handled per brief)

`validate_website.py` regenerated `Reports/WEBSITE_VALIDATION_REPORT.md` during the battery;
its diff vs HEAD was the same single line as in I118 (`derived files verified: 155/155 → 152/152`,
a consequence of I118, not I119). Baseline hash captured pre-run (`9a5cd98d…`); the file was
restored specifically (`git checkout --` on that single path only). No other validator writes
tracked files. No failures were suppressed; no tests were modified.
