# 01 — Document Inventory

**Shared provenance:** all four entered this public repository in the single initial-snapshot
commit `44561d8` (2026-12-17, "Release 1.6 baseline") and have **zero subsequent modifications**
(one-commit `git log --follow` each). Internal creation dates (in-content) are 2026-12-12
planning stage. None is linked from `README.md` (which links CHANGELOG, CONTRIBUTING,
DATA_AND_WEBSITE_ARCHITECTURE, GLOBAL_CHE_TAXONOMY_DESIGN, RESEARCH_METHODOLOGY).

## `DECISIONS_AND_OPEN_QUESTIONS.md` — 9,054 B, 77 lines

Decision register: §1 binding owner decisions D-01…D-15 (`USER_CONFIRMED` from the brief —
purpose, three fundamental questions, no-preference-ranking principle D-03, four deliverables
with D4 deferred, DEEP depth, open/primary sources…); §2 reversible architect defaults;
§3 routine-decision rights; §4 owner-decision register — only **Q1** (subscription DB access)
and **Q2** (adjacent-discipline boundaries) ever required owner input, both with adopted
defaults if unanswered (Q2 gating only the G1 taxonomy freeze); §5 decision-log convention
(append ID/date/decision/basis — never operated in this file; later decisions live in
iteration reports). Inbound refs: `PROJECT_MASTER_PLAN.md` only.

## `FACULTY_DATA_INTEGRATION_PLAN.md` — 19,205 B, 140 lines

Planning-stage design for reusing the parent professor-research project (read-only rule):
§1 verified starting state incl. count reconciliation resolving the 101/219 headline counts
(101 faculty IDs UT42/SUT31/AUT28 incl. watch-list W-AUT-016; 219 publication records);
§2 authoritative source inventory (exact `<parent-project>` paths); §3 reuse blacklist;
§4 data-quality findings; §5 transformation pipeline; §6 mapping logic (evidence hierarchy,
assignment tiers, confidence values, topic extraction); §7 traceability/QC.
Status line: *"No faculty classification has been performed in this planning stage"* — the
plan was subsequently executed (Phase 2; I66–I71 governance). Inbound refs: Master Plan +
archived `build_phase2_derived.py`/`build_phase2_mapping.py` (historical design citations).

## `PROJECT_MASTER_PLAN.md` — 19,375 B, 182 lines (prepared 2026-12-12)

The founding plan: purpose/scope + binding critical principle, verified starting state
(2026-12-12 snapshot), deliverables/stage boundaries, §4 content standard (the D1 field-doc
template), architecture at a glance, the four-phase execution plan (all four phases executed),
decision rights, phase gates, parent-protection rules, project organization, planning
limitations. Inbound refs: `DATA_AND_WEBSITE_ARCHITECTURE.md:109` cites it for the D1 template
(§4) — the **only live inbound reference** to any of the four.

## `RISKS_AND_QUALITY_CONTROL.md` — 10,785 B, 126 lines

Standards document: §1 evidence-quality standards (claim types, evidence strengths, source
tiers S1–S5+, mandatory provenance, presentation honesty); §2 risk register; §3 validation
procedures (automated/human/gates); §4 coverage/consistency checks; §5 authority hierarchy
("declare before Phase 3"); §6 conflict-resolution precedence (S1 > S4/S5 > S2 > S6 > S8);
§7 boundaries. Status: *"Standards and procedures for Phases 1–4. No audit has been executed
in this planning stage."* Inbound refs: Master Plan + `RESEARCH_METHODOLOGY.md`.
