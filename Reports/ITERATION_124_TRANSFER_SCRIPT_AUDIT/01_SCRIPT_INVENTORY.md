# 01 — Script Inventory

Common pattern: all three are **fail-closed, deterministic, idempotent, local-only** transfer tools
that read the internal repository (`../Chemical_Engineering_Research_Landscape`, overridable via
`INTERNAL_ROOT`) and write this public repository. None commits or deploys. All pin SHA-256 hashes
of their internal sources and verify before writing anything.

## `Scripts/transfer_release_1_11.py` — 15,219 B, 295 lines (I37, commit `d942c48`)

- **Purpose:** controlled transfer of CONTENT-RELEASE-1.11 internal → `Data/Releases/CONTENT-RELEASE-1.11`.
- **Mechanism:** allowlist copy with 8 documented exclusions (correction history + builder-unread
  derived provenance), pinned internal manifest hash (`7c19042e…`), per-file hash/size verification,
  one README sanitisation (internal report paths → generic transfer-record reference), postflight
  re-verification of the public copy (exact counts: source 133 files → public 125 files).
- **Modes:** normal run; `--verify-only` (source + destination checks, no writes).
- **Last touched:** `b644fbf` (I101 shared-hashing import). Added in the 1.11 publish commit.

## `Scripts/transfer_release_1_12.py` — 10,685 B (commit `3eeaf50`)

- **Purpose:** identical transfer for CONTENT-RELEASE-1.12, explicitly *"following the 1.11 precedent"*.
- **Mechanism:** same allowlist/exclusion discipline; pinned internal manifest
  (`409fd521…`) **and** pinned Educational-Layer-1.2 hash (`92e805e5…`); previous-release chain
  check (1.11); fail-closed gate if the (public-clean) internal README contains absolute paths.
- **Modes:** normal run; `--verify-only`.
- **Last touched:** `b644fbf` (I101 import). The current production release entered the repo through this script.

## `Scripts/transfer_educational_layer_1_2.py` — 47,437 B, 781 lines (I37, commit `d942c48`)

- **Purpose:** internal EDUCATIONAL-LAYER-1.2 → public package, applying the I33/I37 guide-body
  sanitisation specification on the I24–I30 contract.
- **Outputs:** `Site/src/data/educational-layer-1.2.json`, `Site/src/content/guides/*.md` (WE/C/LP),
  `Data/EducationalLayer/TRANSFER_MANIFEST.json` + README. Removes superseded `educational-layer-1.1.json`
  at its exact known path (I39 hardening).
- **Gates:** Layer-1.2 hash + manifest, predecessor 1.1 **data-file** hash (data path, not the untracked
  1.1 script), I36 verdict string — all verified before writing. No `--verify-only` mode.
- **Last touched:** `b644fbf` (I101 import).

## Shared traits

- Hardcoded release IDs and pinned hashes → each is a **single-release instrument**, not reusable
  as-is for a future release without re-pinning (1_11→1_12 proves the adaptation pattern).
- Import only stdlib + `_hashing` (I101). Dead `import hashlib` remnants in all three (noted I119)
  — cosmetic, untouched here.
- All three **executed successfully** for the current production content (1.11, 1.12, Edu-Layer 1.2);
  their outputs are the live inputs the current builder consumes.
