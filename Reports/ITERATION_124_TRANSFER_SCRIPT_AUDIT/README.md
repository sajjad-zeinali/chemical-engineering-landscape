# Iteration 124 — C-02: One-Shot Transfer Scripts Elimination Audit

**Date:** 2026-12-20 · **Baseline:** `b644fbf` + uncommitted I118–I123 (164 staged untrack deletions verified intact) ·
**Mode: READ-ONLY.** No script moved, edited, or deleted; index untouched.

## Verdict: ARCHIVE all three (do not delete, do not retain in active `Scripts/`)

| Script | Bytes | Executed | Classification |
|---|---|---|---|
| `Scripts/transfer_release_1_11.py` | 15,219 | Yes — commit `d942c48` (1.11 publish) | **ARCHIVE** |
| `Scripts/transfer_release_1_12.py` | 10,685 | Yes — commit `3eeaf50` (1.12 publish) | **ARCHIVE** (most recent template; move-back candidate for a future release) |
| `Scripts/transfer_educational_layer_1_2.py` | 47,437 | Yes — commit `d942c48` | **ARCHIVE** (sole executable record of guide-sanitisation rules) |

Recommended location: **`Scripts/archive/`** (existing I62 governed archive), with an archive-README
entry per script. No freeze amendment is required — none of the three is freeze-pinned (verified).
Deletion would save 73,341 B (0.005% of the tracked tree) at the cost of the only executable record
of how the current production releases entered this repository. Execution of the move awaits owner approval.

| File | Purpose |
|---|---|
| `01_SCRIPT_INVENTORY.md` | Identity, purpose, inputs/outputs, history per script |
| `02_DEPENDENCY_AND_USAGE_ANALYSIS.md` | Reference/CI/import trace; freeze-pinning check |
| `03_HISTORICAL_AND_REPRODUCIBILITY_VALUE.md` | Recovery/template/provenance value; supersession assessment |
| `04_REMOVE_VS_ARCHIVE_DECISION.md` | Decision matrix and precise recommendation |
