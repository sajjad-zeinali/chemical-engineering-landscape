# 01 — Authority and implementation

## 1. Authority trace (before implementation)

- **Builder (before):** `RELEASE`/`RELEASE_ID` hard-coded at
  `build_website_data.py` lines 24–25, plus six generated-output string
  literals naming `CONTENT-RELEASE-1.12` (lines 251, 291, 311, and the
  `data_source` literal at 338, meta note at 360, term-gloss note at
  1354) and two docstring mentions (lines 1, 8). Everywhere else the
  builder already used the `RELEASE_ID` variable (meta generation,
  search/discovery/compare/tier-3 outputs).
- **Validators (authority):** `release_counts.current_release_id(root)`
  reads `Site/src/data/meta.json::release_id`; `validate_website` §2b/§3,
  `regression_current` and regression-101 all resolve through it.
  `meta.json` itself is builder-generated (`release_id`, verified
  `release_manifest_sha256`, `data_source`, counts) — so the builder
  reading it back is a previous-generation-output input, made safe by
  cross-checking every field against the release manifest it names
  (below). No circular import arises: `release_counts` imports only
  `_hashing`; the builder already runs with `Scripts/` as `sys.path[0]`.
- **Legitimate pins deliberately not touched** (different governance
  purpose, found by grep over `Scripts/`):
  `transfer_release_1_12.py` (pins the 1.12 internal manifest SHA and
  133-file source — a transfer contract, not “active release”
  resolution), `regression_iteration_15.py` (its guard asserts the
  current release *is* 1.12 — a test expectation for this era),
  `regression_iteration_99.py` B02 (asserts the canonical 1.12
  publications file is preserved), `validate_term_glosses.py` (comment
  only), and the 1.11 pins in `transfer_release_1_11.py` /
  educational transfer (paired-release contracts).

## 2. Shared resolver added (`Scripts/release_counts.py`)

New `resolve_active_release(root)` beside the existing
`current_release_id()` (which is unchanged), plus `_RELEASE_ID_RE`.
It raises `ValueError` — never a fallback — when any of these fail:

1. `meta.json` missing/unreadable/malformed JSON, or not a JSON object;
2. `release_id` missing, non-string, or not matching
   `^CONTENT-RELEASE-[0-9][0-9A-Za-z._-]*$` (rejects paths/traversal);
3. `release_manifest_sha256` missing/empty, or ≠ SHA-256 of the actual
   `Data/Releases/<id>/RELEASE_MANIFEST.json`;
4. `data_source` ≠ `Data/Releases/<id>/`;
5. manifest missing/unreadable, or its own `release_id` ≠ meta’s.

It returns the validated ID string. Validators keep using the lenient
`current_release_id()` for read-only checks; the builder uses the strict
resolver. When metadata is valid they necessarily agree (same field).

## 3. Builder changes (`Scripts/build_website_data.py`)

- Docstring: authority policy now states the active release is
  “named by `Site/src/data/meta.json` (resolved fail-closed via
  `release_counts.resolve_active_release`, Iteration 107)”.
- Lines 24–25 replaced by resolution before the checksum gate:

```python
from release_counts import resolve_active_release
try:
    RELEASE_ID = resolve_active_release(ROOT)
except ValueError as exc:
    raise SystemExit("FAIL CLOSED: cannot resolve active release: %s" % (exc,))
RELEASE = os.path.join(ROOT, "Data", "Releases", RELEASE_ID)
```

  Resolution precedes `ReleaseIO.verify_release` and every dump, so bad
  metadata aborts before any file is read for content or written
  (proven at runtime in `02_…md` §3).
- Every generated-output literal de-hard-coded to interpolate
  `RELEASE_ID` (institution `fields_basis`, audit-semantics note,
  source-verification note, meta `data_source` + note, term-gloss note).
  For the current 1.12 metadata these produce byte-identical strings —
  proven, not assumed, by the 142-file hash gate in `03_…md`.
- Result: `grep CONTENT-RELEASE-1.12 Scripts/build_website_data.py` → 0.

## 4. Files changed (complete list)

| File | Change |
|---|---|
| `Scripts/build_website_data.py` | Step-4 derivation + literal removal (file already tracked-modified by I99; diff vs HEAD now +70/−21; 79,240 B, SHA-256 `18eecff8…`) |
| `Scripts/release_counts.py` | `import re` + `resolve_active_release()` (untracked file; 8,368 B, SHA-256 `8d8193d5…`; I104 snapshot copy of the original preserved intact) |
| Reports | this folder only |

No other file changed. Manifest schemas, generated outputs, scientific
records and release governance are untouched (hash-proven in §03).
