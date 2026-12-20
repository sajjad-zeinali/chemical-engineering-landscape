# 05 — Preservation Check (final Git verification)

| # | Requirement | Evidence | ✓ |
|---|---|---|---|
| 1 | HEAD remains `b644fbf` | `git rev-parse --short HEAD` → `b644fbf` | ✓ |
| 2 | Nothing staged | `git diff --cached` empty; status shows only unstaged changes | ✓ |
| 3 | No commit / push / deployment | HEAD unchanged; no remote operations performed | ✓ |
| 4 | I118 changes preserved | Still present verbatim: `M Scripts/build_website_data.py`, `D` ×3 generated json, `M website-data-manifest.json`, `M publicLabels.ts`; builder re-run reproduced post-I118 outputs byte-identically | ✓ |
| 5 | I117/I118 reports preserved | Both report directories still untracked-present and unmodified | ✓ |
| 6 | Only authorized hashing changes + I119 reports | Tracked changes attributable to I119: `Scripts/_hashing.py`, `Scripts/regression_current.py`, `Scripts/validate_term_glosses.py`. Frozen suites (`regression_iteration_15/96/99/101`), archive, phase validators: unmodified (verified by absence from status) | ✓ |
| 7 | No unrelated file modified/deleted | Full porcelain list below; validator's incidental report artifact restored specifically | ✓ |
| 8 | Release 1.12 / scientific data untouched | No `Data/` entries in status; builder checksum gate re-verified 125 manifest files | ✓ |

## Exact counts (cumulative working tree)

- **Modified tracked (6):** I118 — `Scripts/build_website_data.py`, `Site/src/data/website-data-manifest.json`, `Site/src/lib/publicLabels.ts`; I119 — `Scripts/_hashing.py`, `Scripts/regression_current.py`, `Scripts/validate_term_glosses.py`
- **Deleted tracked (3):** I118 — `Site/src/data/{authorship_status,crosswalk,fieldcov}.json`
- **Created by I119 (6):** `Reports/ITERATION_119_HASHING_CONSOLIDATION/{README,01..05}.md`
- **Untracked pre-existing:** 316 files (305 original + 6 I117 + 5 I118 reports) — unchanged; no untracked file modified or deleted (incl. `Scripts/transfer_educational_layer_1_1.py`)
- **Staged:** 0 · **Commits:** 0

I119-only diff stat: 3 files changed, 15 insertions(+), 11 deletions(-).

**B-01 complete. B-02 and all other batches not begun — awaiting further authorization.**
