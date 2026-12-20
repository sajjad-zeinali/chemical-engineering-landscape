# 01 — Duplication Inventory (exact)

Method: AST scan of all 46 tracked `Scripts/**/*.py` for sha/hash function definitions +
complete `hashlib` occurrence census (25 hits, all accounted below). Shared interfaces inspected first:

- `Scripts/_hashing.py::sha256_file(path)` — `open(path,"rb")`, 1 MiB iterator chunks, lowercase
  `hexdigest()`; accepts `str`/`Path`; raises `FileNotFoundError` on missing files. (I101, I100-F04.)
- `Scripts/builder_io.py::ReleaseIO.sha256(path)` — staticmethod **delegating** to `sha256_file`
  (I101). An API surface, not an implementation copy. Builder chain unchanged by this iteration.

## A. Function-definition implementations

| # | File : symbol | Input → output | Reading | Status area |
|---|---|---|---|---|
| 1 | `_hashing.py : sha256_file` | file path → hex digest | rb, 1 MiB chunks | **shared canonical** |
| 2 | `builder_io.py : ReleaseIO.sha256` | file path → hex digest | delegates to #1 | shared delegate |
| 3 | `regression_current.py:39 : sha(p)` | file path → hex digest | rb, 1 MiB chunks (`iter(lambda: f.read(1<<20), b"")`) | **active duplicate** |
| 4 | `regression_iteration_15.py:45 : sha256(path)` | identical body to #3 | identical | **frozen suite** |
| 5 | `archive/build_phase2_derived.py:18 : sha256` | identical body | identical | archived (I62) |
| 6 | `archive/build_phase3_freeze_manifest.py:10 : sha` | identical body (compact formatting) | identical | archived (I62) |
| 7 | `archive/regression_1_2.py:16 : sha` | identical body | identical | archived (I63) |
| 8 | `transfer_educational_layer_1_1.py:35 : sha` (untracked) | identical body | identical | **untracked user file** |

## B. Inline (call-site) implementations — no helper function

| # | File : lines | Input → output | Reading | Notes |
|---|---|---|---|---|
| 9 | `validate_term_glosses.py:93` | **bytes** (`canon.encode("utf-8")` of canonical JSON) → hex | n/a (in-memory) | `hashlib.sha256(data).hexdigest()` one-liner; canonicalization (`sort_keys`, separators) stays in caller |
| 10 | `validate_phase2.py:96-99` | file path → hex | rb, 1 MiB chunks | parent-checksum loop vs extraction manifest |
| 11 | `validate_phase3.py:157-160` | file path → hex | rb, 1 MiB chunks | parent-checksum loop |
| 12 | `validate_phase3.py:178-181` | file path → hex | rb, 1 MiB chunks | freeze-manifest loop (I81 amendment logic adjacent) |

## C. Already consolidated (I101) — verified, untouched

`validate_website.py` (`sha256_file as sha`), `verify_freeze_checksums.py` (as `sha`),
`release_counts.py`, `transfer_release_1_11.py`, `transfer_release_1_12.py`,
`transfer_educational_layer_1_2.py` (all as `sha256`), `regression_iteration_101.py` (frozen; imports shared).

## D. Observed but out of B-01 scope

`transfer_release_1_11/1_12.py` and `transfer_educational_layer_1_2.py` still `import hashlib`
with no remaining use (their local copies were replaced in I101). Dead imports in one-shot
transfer scripts belong to the C-02 archival pass, not B-01; left untouched deliberately.
