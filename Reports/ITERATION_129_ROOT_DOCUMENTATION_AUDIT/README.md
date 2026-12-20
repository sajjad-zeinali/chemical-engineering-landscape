# Iteration 129 — C-05: Orphaned Root Documentation Audit

**Date:** 2026-12-21 · **Baseline:** `b644fbf` + uncommitted I118–I128 (167 staged verified intact) · **Mode: READ-ONLY.**

## Verdict: ARCHIVE all four (none REMOVE, none RETAIN, none CONSOLIDATE)

| Document | Bytes | Born | Live refs today | Disposition |
|---|---|---|---|---|
| `DECISIONS_AND_OPEN_QUESTIONS.md` | 9,054 | Planning stage, public snapshot `44561d8` (2026-12-17) | Master Plan only | **ARCHIVE** |
| `FACULTY_DATA_INTEGRATION_PLAN.md` | 19,205 | Planning stage, `44561d8` | Master Plan + 2 archived scripts | **ARCHIVE** |
| `PROJECT_MASTER_PLAN.md` | 19,375 | Prepared 2026-12-12, `44561d8` | `DATA_AND_WEBSITE_ARCHITECTURE.md` (D1 §4 ref) | **ARCHIVE** (+1 ref update) |
| `RISKS_AND_QUALITY_CONTROL.md` | 10,785 | Planning stage, `44561d8` | Master Plan + `RESEARCH_METHODOLOGY.md` | **ARCHIVE** |

Recommended destination (not executed): **`Reports/PLANNING_BASELINE_2026-12-12/`** — the existing
convention for dated phase artifacts — moving all four together so their mutual references stay
co-located, plus updating the single live inbound reference (architecture doc line 109).
Deletion is rejected for every document: each carries provenance (founding decisions, count
reconciliation, risk rationale, executed master plan) not duplicated verbatim in successor docs.
Retention at root is rejected: none is current guidance, and root placement makes planning-era
material indistinguishable from operative docs.

| File | Purpose |
|---|---|
| `01_DOCUMENT_INVENTORY.md` | Per-document content, provenance, git history |
| `02_DEPENDENCY_AND_CONTENT_ANALYSIS.md` | References traced; currency vs successor documents |
| `03_DISPOSITION_OPTIONS.md` | Option comparison incl. root-hierarchy assessment |
| `04_FINAL_RECOMMENDATIONS.md` | Exact disposition per document + execution sketch |
