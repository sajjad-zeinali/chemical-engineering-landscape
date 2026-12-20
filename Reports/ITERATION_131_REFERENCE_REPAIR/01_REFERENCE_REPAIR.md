# 01 — Reference Repair

## Preflight (matched I130 exactly)

HEAD `b644fbf`; staged 171, unstaged 17, untracked 383; destination
`Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md` present.
Both targets confirmed verbatim before editing (no discrepancy → proceeded).

## Edits (exactly two, `RESEARCH_METHODOLOGY.md` only, unstaged)

Line 167 (authority-hierarchy bullet, §8):
- Before: `…older drafts are archived, never silently overwritten. See \`RISKS_AND_QUALITY_CONTROL.md\`, §5.`
- After: `…older drafts are archived, never silently overwritten. See \`Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md\`, §5.`

Line 186 (closing line after the QC table):
- Before: `Detailed standards, validation procedures and risk mitigations are in \`RISKS_AND_QUALITY_CONTROL.md\`.`
- After: `Detailed standards, validation procedures and risk mitigations are in \`Reports/PLANNING_BASELINE_2026-12-12/RISKS_AND_QUALITY_CONTROL.md\`.`

Surrounding wording and formatting preserved; `git diff` for the file shows exactly these two
line changes and nothing else. No other file modified by I131.
