# 02 — Compatibility Analysis

## Equivalence evidence (pre-edit probe)

`regression_current.sha` source extracted via AST (module not imported — it executes checks at
top level) and compared against `_hashing.sha256_file` and whole-file `hashlib`:

- `Site/src/data/meta.json`, `Site/src/data/claims.json` (560 KB), `Site/public/compare-index/question.json` (1.39 MB, spans multiple 1 MiB chunks), `README.md`, empty file → **identical digests in all cases**.
- Missing file: both raise `FileNotFoundError`. `Path` objects accepted by both (`open()` passthrough).
- Phase-style inline loop (items 10–12) simulated → identical digest to `sha256_file` (chunk size
  cannot affect a SHA-256 digest; semantics are in fact identical).

## Classification per candidate

| # | Candidate | Class | Rationale |
|---|---|---|---|
| 3 | `regression_current.sha` | **Directly replaceable** (`_hashing.sha256_file`) | Byte-for-byte identical algorithm/IO/error semantics (probe above). Living CI suite (I63 successor), not freeze-pinned (0 hits in PHASE3 manifest). Caller interface preserved via alias `sha256_file as sha` (same pattern as `validate_website.py`). |
| 9 | `validate_term_glosses.py:93` bytes fingerprint | **Requires small shared extension** | Input is in-memory `bytes`, not a file — `sha256_file` cannot serve it without changing semantics (temp files / encoding tricks rejected). Extension: `sha256_bytes(data) = hashlib.sha256(data).hexdigest()` added additively to `_hashing.py`; canonicalization stays in the caller, digest format identical (lowercase hex). Independently tested with FIPS known-answer vectors (§04). Not freeze-pinned. |
| 10–12 | `validate_phase2.py`, `validate_phase3.py` inline loops | **Must remain independent — frozen/historical (stop condition met)** | Both files' hashes are **pinned** in `Data/PHASE3_DATA_FREEZE_MANIFEST.json` → `validation.script_checksums[17]` (`validate_phase2.py`, currently MATCH) and `[18]` (`validate_phase3.py`, currently DIFF-vs-pin = covered by hash-refreshed amendment). Editing them without a freeze amendment breaks `verify_freeze_checksums.py` in CI. Consolidating them is a *governance* action (amendment per I62 pattern), not a hashing refactor — out of B-01 scope. Semantics already identical to shared, so no integrity risk in leaving them. |
| 4 | `regression_iteration_15.sha256` | **Frozen — excluded** | Point-in-time CI gate (I15); editing rewrites historical evidence (E-04). |
| 5–7 | archive defs | **Frozen/historical — excluded** | I62/I63 governed archive; several entries freeze-pinned/amended. |
| 8 | `transfer_educational_layer_1_1.sha` | **Excluded — untracked user file** | Preservation rules forbid modifying pre-existing untracked work. |
| 2 | `builder_io.ReleaseIO.sha256` | **Keep (already shared)** | 3-line delegate to `_hashing`; builder API compatibility. Not a duplicate implementation. |

## Stop-condition check

One candidate class (phase validators) triggered the brief's stop condition and was excluded with
evidence rather than force-fit. No other blocker: both consolidated sites had provably identical
semantics, no caller-interface changes were needed (alias import), and no frozen suite was modified.
