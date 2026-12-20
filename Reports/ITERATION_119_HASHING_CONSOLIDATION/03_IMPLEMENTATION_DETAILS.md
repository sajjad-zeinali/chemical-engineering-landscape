# 03 — Implementation Details

Diff for this iteration: **3 files changed, 15 insertions, 11 deletions**. No other files touched.

## 1. `Scripts/_hashing.py` — additive extension (+10 lines)

`sha256_file` byte-untouched. Appended:

```python
def sha256_bytes(data):
    """SHA-256 hex digest of an in-memory bytes object (Iteration 119, B-01).

    Byte-input counterpart of sha256_file, for canonical-JSON fingerprints
    (validate_term_glosses). Identical digest format: lowercase hex.
    Added additively; sha256_file semantics are unchanged.
    """
    return hashlib.sha256(data).hexdigest()
```

Backwards-compatible: new symbol only; all 8 existing importers unaffected.
`regression_iteration_101.py` was checked before extending — it only *copies* `_hashing.py`
into fixtures (lines 157–159, 298–299) and asserts nothing about its contents.

## 2. `Scripts/regression_current.py` — duplicate def removed

- Deleted local `def sha(p): …` (6 lines, former lines 39–44) and the now-unused `import hashlib`.
- Added, with the import block: `from _hashing import sha256_file as sha  # Iteration 119 (B-01): shared helper`
  (mirrors `validate_website.py`'s I101 pattern). All `sha(...)` call sites unchanged.

## 3. `Scripts/validate_term_glosses.py` — inline bytes hash consolidated

- `import hashlib` (sole code use was the fingerprint) replaced by
  `from _hashing import sha256_bytes  # Iteration 119 (B-01): shared helper`.
- Line 93: `hashlib.sha256(canon.encode("utf-8")).hexdigest()` → `sha256_bytes(canon.encode("utf-8"))`.
  Canonical JSON construction untouched. The docstring's human recompute recipe (lines 27–28)
  intentionally left as-is: it still describes the identical algorithm.

## Before / after counts

| Metric | Before | After |
|---|---|---|
| Active duplicate SHA implementations | **2** (`regression_current.sha` def; term-gloss inline bytes) | **0** |
| Files importing `_hashing` | 8 | **10** |
| `_hashing` public functions | 1 (`sha256_file`) | 2 (`+sha256_bytes`) |
| Deliberately retained duplicates | phase2/3 inline loops (freeze-pinned), `regression_iteration_15` def, 3 archive defs, 1 untracked def | unchanged (documented in §02) |

Functions preserved: `builder_io.ReleaseIO.sha256` (delegate), all caller interfaces
(`sha(...)`, fingerprint computation), all validation rules, messages, and exit codes.
