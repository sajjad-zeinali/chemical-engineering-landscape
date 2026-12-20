# 02 — Fixture and negative tests

All fixtures were built under a fresh temp directory and removed
afterwards; no real Release 1.12 file was modified. Result:
**25/25 PASS** (`FIXTURES_ALL_PASS`).

## Resolution tests (via the shared helper the builder calls)

| # | Case | Expected | Result |
|---|---|---|---|
| 1 | Real repository metadata | `CONTENT-RELEASE-1.12` | PASS |
| 2 | Validator agreement: `current_release_id(ROOT)` == resolved ID | equal | PASS |
| 3 | Isolated fixture with valid `CONTENT-RELEASE-9.99` (correct manifest SHA + `data_source`) | resolves `CONTENT-RELEASE-9.99` with **no builder source edit** | PASS |
| 4 | Missing `meta.json` | `ValueError` “…unreadable…” | PASS |
| 5 | Malformed JSON `meta.json` | `ValueError` “…unreadable…” | PASS |
| 6 | Non-object meta (`[1,2,3]`) | `ValueError` “…not a JSON object” | PASS |
| 7–14 | Invalid `release_id`: `""`, `123`, `None`, `"1.12"`, `"../CONTENT-RELEASE-1.12"`, `"CONTENT-RELEASE-../x"`, `"RELEASE-1.12"`, `"CONTENT-RELEASE-"` | `ValueError` “…no valid release_id” (each) | PASS ×8 |
| 15 | Missing `release_manifest_sha256` | `ValueError` “…no release_manifest_sha256” | PASS |
| 16 | **Conflict:** recorded manifest SHA ≠ actual | `ValueError` “…conflicting release_manifest_sha256…” | PASS |
| 17 | **Conflict:** `data_source` names a different release | `ValueError` “…conflicting data_source…” | PASS |
| 18 | **Conflict:** manifest’s own `release_id` ≠ meta’s | `ValueError` “…conflicting manifest release_id…” | PASS |
| 19 | Manifest file missing for resolved ID | `ValueError` “…manifest missing…” | PASS |

Every negative case raises before returning — there is no code path
that falls back to `CONTENT-RELEASE-1.12` (also statically asserted).

## Builder-level tests

| # | Case | Result |
|---|---|---|
| 20 | Static: builder calls `resolve_active_release(ROOT)` | PASS |
| 21 | Static: builder wraps failure as `FAIL CLOSED: cannot resolve active release` | PASS |
| 22 | Static: no `CONTENT-RELEASE-1.12` literal remains in builder source | PASS |
| 23 | Static: no `RELEASE_ID = "CONTENT-RELEASE…"` fallback constant | PASS |
| 24 | Runtime (isolated replica root, malformed meta): builder exits 1 with `FAIL CLOSED…`, writes **zero** output files (`__pycache__` aside) | PASS |
| 25 | Runtime (isolated replica root, SHA-conflicting meta): builder exits 1 with `FAIL CLOSED…conflicting release_manifest_sha256…`, writes zero output files | PASS |

The two replica runs copy `Scripts/*.py` plus only the fixture
`meta.json` and the real `RELEASE_MANIFEST.json` into a temp root and
execute the builder there — proving the fail-closed behaviour is in the
builder’s own control flow, not only in the helper, without ever
touching the real `meta.json`.

## Agreement statement

Builder and validators now resolve the active release through the same
module from the same authoritative field: builder →
`resolve_active_release()` (strict, cross-checked); validators →
`current_release_id()` (lenient read of the same field). On valid
metadata their results are necessarily identical (test #2 plus the
green website §2b/§3 checks in the battery, `03_…md`).
