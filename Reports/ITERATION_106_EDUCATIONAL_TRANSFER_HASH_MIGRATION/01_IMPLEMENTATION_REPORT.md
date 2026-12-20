# 01 — Implementation report

## Located implementation (before state)

`Scripts/transfer_educational_layer_1_2.py` lines 46–51 (file then
47,508 bytes, SHA-256 `c5030e5cce8baa7ef8bdb04ff44cfadb99063a95b0bcf0a488afa0719fa7a45c`):

```python
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
```

All seven call sites pass **file paths** (no bytes/string hashing goes
through this function; `hashlib` is used nowhere else in the file):

| Line (before) | Call site |
|---|---|
| 347 | Phase-1 gate: each Layer-1.2 manifest entry vs recorded `sha256`/`bytes` |
| 350 | Internal `educational_layer_1_2.json` vs pin `c5c99719…` |
| 353 | 1.1 predecessor file vs pin `0dd03808…` |
| 638, 700 | `source_sha256` recorded in output manifests |
| 686, 689 | Output package/guide file hashes for the transfer manifest |

## Shared helper (inspected before migration)

`Scripts/_hashing.py` (untracked, snapshotted at I104; 717 bytes,
SHA-256 `ee6ff28c…`): `sha256_file(path)` opens `path` in `"rb"`, reads
in `1 << 20` chunks via the identical `iter(lambda: f.read(1 << 20), b"")`
loop, and returns `hexdigest()` — **character-identical algorithm,
chunking, encoding and digest formatting** to the removed body.
Established consumers use the alias pattern
`from _hashing import sha256_file as sha256` (transfer 1.11/1.12) or
`as sha` (validate_website, verify_freeze_checksums), with the import
placed at the former definition site so `Scripts/` need only be
`sys.path[0]` as it already is for every script invocation in this repo.
Error behaviour is therefore also identical (same `open()` call: missing
file raises `FileNotFoundError` before any hashing — proven in §02).
Import-reliance caveat is the pre-existing I102-Q3 convention, unchanged
by this step.

**No incompatibility exists; migration proceeded.**

## Exact change made (+2/−6, one hunk)

```diff
-def sha256(path):
-    h = hashlib.sha256()
-    with open(path, "rb") as f:
-        for chunk in iter(lambda: f.read(1 << 20), b""):
-            h.update(chunk)
-    return h.hexdigest()
+# Iteration 106 (Step 3): shared hashing helper (identical semantics).
+from _hashing import sha256_file as sha256
```

After-state file: 47,437 bytes, SHA-256
`721d2f816880549f1e9bc0c2112b87d7b3da7466df64e64233d6f580a5ff4698`.
The `import hashlib, …` line at the top of the file is deliberately
left untouched (smallest possible diff; identical to how I101 migrated
the two release-transfer scripts, which also retain their top-level
`hashlib` import). No other line, function, manifest field or CLI
behaviour in the file changed. `main()`’s write phase was **not**
executed in this iteration (it rewrites guides/package — unnecessary
for a semantics-identical helper swap, and destructive to run casually);
its verification gate was exercised read-only instead (`02_…md` §2).

## Scope discipline

Migrated: only the active duplicate above. Explicitly **not** migrated
(verified untouched in `03_…md`): `Scripts/archive/**` (3 copies),
`validate_phase2.py`/`validate_phase3.py` (freeze-pinned),
`regression_current.py`/`regression_iteration_15.py` local copies
(roadmap Step 5 territory, optional), the untracked historical
`transfer_educational_layer_1_1.py`, and all evidence fixtures.
No unrelated refactoring or formatting was performed.
