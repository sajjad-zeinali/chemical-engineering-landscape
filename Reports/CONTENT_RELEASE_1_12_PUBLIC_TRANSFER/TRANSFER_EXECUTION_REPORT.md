# Transfer Execution Report

## Preflight (recorded before any modification)
- Public HEAD `608c43499d9ea70ad46107eb43325403ddcc10da` on `main` — matches expected baseline; **0 tracked modifications**; untracked = pre-existing iteration reports only (preserved).
- Internal 1.12 manifest SHA recomputed = `409fd521…c9a6` (pin match); 133/133 file hashes verify; self-checksum matches.
- Precedent inspected: `Scripts/transfer_release_1_11.py`, `builder_io.verify_release`, builder switch precedent commit `d942c48`. `Site/node_modules` present (no install attempted).

## New script
`Scripts/transfer_release_1_12.py` — follows the 1.11 precedent: pinned internal manifest SHA, source hash+size verification of all 133 files, exact source file-set check, 8-file exclusion list, destination-absent requirement, educational-package hash gate, README internal-path scan, public manifest generation (125 files), transfer record, postflight re-hash + exact-set verification, `--verify-only` mode. Env overrides `INTERNAL_ROOT`/`PUBLIC_ROOT` exist solely for scratch testing.

## Official execution
`python Scripts/transfer_release_1_12.py` → exit 0:
`OK copied=125 excluded=8 public_manifest_sha256=57bbc773748b9738f25ec9d51573b9c176d9c8597467b0367b6ef25cece43369`
Post-transfer `--verify-only` re-run: **PASS** (source 133, destination 125, exclusions absent). Machine summary: `transfer_summary.csv`.

## Scratch tests (before touching destination) — see SCRATCH_TEST_RESULTS.md
5/5 behaviours verified on copies under the system temp scratch area; negative tests produced **zero** destination writes.
