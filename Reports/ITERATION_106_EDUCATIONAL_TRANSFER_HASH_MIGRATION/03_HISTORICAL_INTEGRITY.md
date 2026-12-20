# 03 — Historical integrity

## Untouched, by direct diff evidence

`git diff --name-only HEAD` after this step contains exactly 23 files:
the 22 preserved modifications plus
`Scripts/transfer_educational_layer_1_2.py`. The following therefore
have **no diff vs HEAD** (byte-identical to their committed/frozen
state) — verified programmatically, not by sampling:

| Category | Files confirmed untouched |
|---|---|
| Archived scripts | all 16 `.py` under `Scripts/archive/` (incl. the 3 local-hash copies in `build_phase2_derived.py`, `build_phase3_freeze_manifest.py`, `regression_1_2.py`) |
| Freeze-pinned validators | `Scripts/validate_phase1.py`, `validate_phase2.py`, `validate_phase3.py` (freeze `script_checksums`; `validate_phase3` is a hash-refreshed amendment) |
| Regression-local hash copies (Step-5 optionals) | `Scripts/regression_current.py`, `Scripts/regression_iteration_15.py` |
| Historical untracked transfer | `Scripts/transfer_educational_layer_1_1.py` — SHA-256 still `00b510019eecaf23b4a435ac9d832eb81f331efc210b0387aad5b8201d3de06e` (I104 snapshot value) |
| Evidence reports / fixtures | all tracked and untracked `Reports/**` (incl. I102–I105 folders) — no diff, no writes |
| Canonical / release data | `Data/Releases/**` diff empty; `Data/EducationalLayer/**` and `Site/src/data/educational-layer-1.2.json` diff empty (public package pin `92e805e5…` re-verified) |
| Manifest schemas | unchanged — no manifest file appears in the diff |

Freeze verification (92 verified / 17 amended / 0 problems) independently
confirms every freeze-pinned byte, including the archived scripts’
governance amendments, is exactly as governed before this step.

## Snapshot and prior steps intact

- Iteration 104 snapshot: all five copied files still hash to
  `MANIFEST.json` values; the five originals are likewise unchanged.
- `.github/workflows/pages.yml` (I104): SHA-256
  `afd286547fa39c3d771e303cc3393f144e16448162d41808c95e2cf9473a5943` — unchanged.
- `Site/src/styles/global.css` (I105): SHA-256
  `8c0c7d261cff1a1b33504fd27e2ebd0b39da0db9376f080230bfc534ceaf2b61` — unchanged.
- All 20 Iteration 99+101 tracked files: per-file hashes unchanged
  (checked against the I104 snapshot manifest).

## Internal repository

Not modified. It was read only through the transfer validators’
read-only paths (`transfer_release_1_12.py --verify-only`, and this
script’s Phase-1 gate replication, which opens internal files for
hashing exactly as its own `main()` would — no writes).
