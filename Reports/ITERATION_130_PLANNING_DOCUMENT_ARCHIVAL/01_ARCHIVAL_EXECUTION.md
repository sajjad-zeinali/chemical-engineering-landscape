# 01 — Archival Execution

## Preflight (matched I129 exactly)

HEAD `b644fbf`, `main...origin/main` in sync, staged 167, unstaged 15, untracked 379.
Pre-move SHA-256 recorded for all four files; exact target lines read before editing.

## Moves (`git mv`, contents untouched)

| Old root path | New archived path | SHA-256 (pre = post ✓) |
|---|---|---|
| `DECISIONS_AND_OPEN_QUESTIONS.md` | `Reports/PLANNING_BASELINE_2026-12-12/DECISIONS_AND_OPEN_QUESTIONS.md` | `909789af…0328` |
| `FACULTY_DATA_INTEGRATION_PLAN.md` | `Reports/PLANNING_BASELINE_2026-12-12/FACULTY_DATA_INTEGRATION_PLAN.md` | `1152a217…2903` |
| `PROJECT_MASTER_PLAN.md` | `Reports/PLANNING_BASELINE_2026-12-12/PROJECT_MASTER_PLAN.md` | `c12185f5…a662` |
| `RISKS_AND_QUALITY_CONTROL.md` | `Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md` | `1bab9098…3656` |

Destination directory created first; all four old root paths verified absent afterwards,
all four new paths present. Git records each as `R old -> new` (rename detection, identical blobs).

## Documentation edits (exactly two lines across two files, left unstaged)

1. `DATA_AND_WEBSITE_ARCHITECTURE.md:109` — `` `PROJECT_MASTER_PLAN.md` `` →
   `` `Reports/PLANNING_BASELINE_2026-12-12/PROJECT_MASTER_PLAN.md` `` (only the path inside the
   backticks changed; sentence otherwise verbatim).
2. `README.md` (Documentation list, after the taxonomy-design bullet) — one added line:
   `- \`Reports/PLANNING_BASELINE_2026-12-12/\` — original planning baseline (master plan, decisions register, faculty integration plan, risks/QC), archived`

No other files modified. Document contents themselves were not rewritten, summarized, or modernized.
