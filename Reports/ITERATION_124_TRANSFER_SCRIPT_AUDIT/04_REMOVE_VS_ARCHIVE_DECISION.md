# 04 — Remove vs Archive Decision

| Criterion | REMOVE (delete) | ARCHIVE to `Scripts/archive/` | RETAIN in `Scripts/` |
|---|---|---|---|
| Footprint saved | 73,341 B | 0 B (moved) | 0 B |
| Maintenance burden | 0 (gone) | ~0 (archive README line each) | confusion risk: looks like a live entry point |
| Historical reproducibility | Process rules lost (sanitisation spec, exclusion rationale, pins) | **Fully preserved**, discoverable | Preserved |
| Provenance chain (CONTRIBUTING §1) | Broken in-tree (history-only) | Intact | Intact |
| Future-release template | Gone (rewrite from scratch) | Move back + re-pin (I62 precedent, proven 1_11→1_12) | Ready to adapt in place |
| Freeze/CI impact | none (unpinned, unreferenced) | none (unpinned; no amendment needed) | none |
| Discoverability | n/a | **Best**: archive README already warns "do not run against current releases" pattern exists | Worst: pinned one-shots masquerade as pipeline |

## Per-script verdict

- **`transfer_release_1_11.py` → ARCHIVE.** Fully executed; lineage value as 1_12's cited precedent
  and the record of 1.11's allowlist/exclusions. Delete-savings (15 KB) cannot justify provenance loss.
- **`transfer_release_1_12.py` → ARCHIVE** (with an explicit archive-README note: *most recent
  transfer template — for a future release, move back to `Scripts/`, re-pin hashes/IDs, never run as-is*).
  Its `--verify-only` audit mode dies with deletion; archived, it remains available via move-back.
- **`transfer_educational_layer_1_2.py` → ARCHIVE.** Sole executable record of the I37 guide
  sanitisation rules; largest recovery value of the three. Deletion is the worst trade available.

No script meets the REMOVE bar (each has documented historical-recovery value), and none meets
RETAIN (each is a completed one-shot whose presence in the active directory misimplies currency).
No INSUFFICIENT_EVIDENCE cases remain: purpose, execution, references, pinning, and supersession
were all directly established above.

## Precise recommendation (for owner approval — not executed)

1. `git mv` the three scripts to `Scripts/archive/` (index-only staging consistent with I123's
   staged state; **no freeze amendment needed** — verified unpinned).
2. Append three entries to `Scripts/archive/README.md`: purpose, executed-in commit
   (`d942c48` / `3eeaf50`), and the move-back guidance for `transfer_release_1_12.py`.
3. Update the one live doc reference that describes current location:
   `Data/EducationalLayer/README.md:23` (path string only; historical manifest strings in
   `Data/Transfer/…` stay as historical record).
4. Validation on execution: `py_compile` ×3 at new path, `verify_freeze_checksums.py` +
   full battery unchanged-green, `git diff --check` clean.

**Stop here for owner approval. No move executed in Iteration 124.**
