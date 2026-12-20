# 02 — Dependency and Usage Analysis

## Reference trace (tracked files, excluding `Reports/` history)

| Referenced by | `transfer_release_1_11.py` | `transfer_release_1_12.py` | `transfer_educational_layer_1_2.py` |
|---|---|---|---|
| CI (`.github/workflows/pages.yml`) | — | — | — |
| Active code imports | none (1_12 cites it in docstring text only) | none | none |
| Subprocess invocation | none found | none found | none found |
| Docs / data provenance | `Data/Transfer/CONTENT-RELEASE-1.11_MANIFEST.json` (guide-sanitisation attribution string) | `CHANGELOG.md` (release record) | `Data/EducationalLayer/README.md:23` (role description), 1.11 transfer manifest (above) |
| Freeze pinning | **not pinned** | **not pinned** | **not pinned** |

Freeze check (decisive for move-safety): `Data/PHASE3_DATA_FREEZE_MANIFEST.json`
`validation.script_checksums` (19 entries) and `Scripts/freeze_amendments.json` contain **zero**
`transfer_` references. `verify_freeze_checksums.py` therefore does not verify their locations or
hashes — unlike the archived phase scripts (I62), moving these three breaks no freeze gate and
needs no amendment. (Their I101-era import edits did not disturb any pin either.)

## Runtime dependency in the other direction

Nothing active depends on them: the builder reads the *outputs* (release copies in
`Data/Releases/…`, educational package via the release), never the scripts. Removing or archiving
the scripts cannot affect build, CI, validation, or the deployed site (independently of the fact
that they also cannot run here without the internal repository).

## Supersession assessment

- **As producers of current content:** fully executed; outputs persisted in-tree. No maintained
  successor exists — the builder is downstream (consumes releases), not a replacement transfer path.
- **As templates for a future release (e.g. 1.13):** `transfer_release_1_12.py` is the exact
  precedent a future transfer would adapt (re-pin hashes, adjust allowlist) — the same way 1_12
  adapted 1_11. That value survives archival intact (I62 precedent: *"Move a file back to Scripts/
  … if a future governed content-release process needs it"*).
- **`--verify-only` modes** (1_11, 1_12): could re-audit public copies against internal pins, but
  require the internal repo; public-side integrity is already gated by the builder checksum check
  plus `verify_freeze_checksums` on every CI run. No unique supported workflow is lost by archival.
