# 02 — Generated Output Diff (strict gate)

Method: SHA-256 of every file under `Site/src/data/`, `Site/public/`, `Site/src/content/`
captured **before** the edits (179 files), builder re-run, same capture after. Comparison:

## Result — exactly as predicted, no unexplained changes

| Category | Count | Files |
|---|---|---|
| Removed | **3** | `Site/src/data/authorship_status.json`, `Site/src/data/crosswalk.json`, `Site/src/data/fieldcov.json` |
| Added | **0** | — |
| Changed | **1** | `Site/src/data/website-data-manifest.json` only |
| Byte-identical | **175** | all other `src/data` (28), all `public/` (58), all `content/` (89) |

## Manifest diff (the only changed file)

`git diff` shows **15 lines removed, 0 added** — the three entries, nothing else (no date change:
baseline and regeneration both 2026-12-20; no other entry's hash or record count moved):

| Removed entry | Baseline sha256 (from old manifest) |
|---|---|
| `Site/src/data/authorship_status.json` | `001d7a3aed3d6046b026ece86cac5c3c8bf64d3cb3ae584dbe3d683c31b6f984` |
| `Site/src/data/crosswalk.json` | `92e8f32125d776251db6d29dfc3bbd02a3cfb0ed7abf73857c808f60b4853978` |
| `Site/src/data/fieldcov.json` | `14e892b35ffbb71a72d6825d6eb0df260d2e7e9aeeaa7fdd2e3c709acf7f9e11` |

Entries: **155 → 152**. Post-change manifest sha256:
`f1a29b28c38f078b674f6a3a470143eb1b7b684076e49bf0cfd64c4bed15846f`.

Corroboration from the validator's own regenerated report (see §03): "Derived website files
verified: **152 / 152**" (baseline 155/155).

## Tracked diff summary

```
 Scripts/build_website_data.py            |   7 +-
 Site/src/data/authorship_status.json     |  21 -
 Site/src/data/crosswalk.json             | 401 -
 Site/src/data/fieldcov.json              | 918 -
 Site/src/data/website-data-manifest.json |  15 -
 Site/src/lib/publicLabels.ts             |   2 +-
 6 files changed, 6 insertions(+), 1358 deletions(-)
```

No `Data/` changes. No `Site/public/` or `Site/src/content/` changes. Zero unexpected output.
