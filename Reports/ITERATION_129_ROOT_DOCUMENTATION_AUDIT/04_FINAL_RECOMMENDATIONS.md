# 04 — Final Recommendations

Exactly one disposition per document (all evidence in `01_…md`/`02_…md`):

| Document | Disposition |
|---|---|
| `DECISIONS_AND_OPEN_QUESTIONS.md` | **ARCHIVE** |
| `FACULTY_DATA_INTEGRATION_PLAN.md` | **ARCHIVE** |
| `PROJECT_MASTER_PLAN.md` | **ARCHIVE** |
| `RISKS_AND_QUALITY_CONTROL.md` | **ARCHIVE** |

## Recommended execution sketch (for a future authorized iteration — not executed here)

1. `git mv` all four into **`Reports/PLANNING_BASELINE_2026-12-12/`** (existing convention for
   dated phase artifacts; keeps the mutually-referencing cluster co-located; contents untouched,
   rename-detected).
2. Update the **single live inbound reference**:
   `DATA_AND_WEBSITE_ARCHITECTURE.md:109` — `PROJECT_MASTER_PLAN.md` (§4 D1 template) path →
   new archived location. Wording otherwise preserved.
3. Add **one line** to `README.md` (e.g. under the documentation list): planning-baseline
   documents archived at `Reports/PLANNING_BASELINE_2026-12-12/` — so discoverability survives
   the move. (Historical mentions in CHANGELOG, transfer manifests, archived scripts, and
   iteration reports stay verbatim — they are records, not live pointers.)
4. Validate: `git diff --check` (both), reference sweep returns only historical records,
   full battery spot-check (`validate_website` suffices — docs-only change).

## Why not the alternatives

- **REMOVE** would destroy un-duplicated provenance (Q1/Q2 record, 101/219 reconciliation,
  risk rationale, founding plan) to save 58 KB.
- **CONSOLIDATE** would duplicate — every operative fragment already has a maintained home.
- **RETAIN** leaves superseded planning guidance masquerading as current root documentation,
  the precise navigation defect evidenced in `03_…md`. Lack of inbound links was *not* used
  as deletion evidence anywhere above; each verdict rests on content currency + successor mapping.

**Stop here for owner approval. No document was moved, edited, or deleted in I129.**
