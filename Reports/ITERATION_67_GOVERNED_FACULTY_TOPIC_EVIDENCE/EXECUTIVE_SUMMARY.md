# Iteration 67 — Executive Summary

**Final decision: REGISTER_READY_BUT_PRESENTATION_DEFERRED**

## Historical records: recovered, not reconstructed

All four missing-versus-public-tree record sets (Audit 60, I63, I64,
I65) were located intact in the internal repository
(`D:\ChE_MSc_Selection\Chemical_Engineering_Research_Landscape\Reports\`),
untracked at internal HEAD `25de5155`, 41 files total. I65's execution
report proves the mechanism: a 72-path allowlist publication
(`a2949f6`, this tree's HEAD) deliberately staged no internal report
directories. Nothing was copied or rewritten; the recovery index with
per-file SHA-256 manifest is in
`Reports/ITERATION_67_PROJECT_RECORD_RECOVERY/`. I66's constructed
six-question battery is superseded as a reference by the recovered I63
matrix; I66's governance conclusions stand.

## Faculty–topic register

Built a governed, internal-only candidate/review register following
conventions of the existing faculty–field link register. Conservative
pipeline: lexical candidate discovery (active publication links ×
≥2-token overlap with canonical topic names) → field-consistency +
multi-publication screen with signal convergence → AI-led per-record
audit reading titles, label segments, and topic scope.

| Stage | Count |
|---|---|
| Candidate (faculty, topic) pairs discovered | 181 |
| Field-consistent | 103 |
| Passed conservative screen | 27 |
| **ELIGIBLE_AI_AUDITED (multi-pub title support)** | **4** |
| SINGLE_HIT (effectively one supporting publication) | 8 |
| REVIEW_QUEUE (ambiguous/weak/half-scope) | 12 |
| EXCLUDED after audit | 3 |
| Preserved, not registered (with reasons) | 154 |

The audit mattered: 3 of 27 screened candidates (e.g. AUT-006→photocatalytic
water splitting, AUT-007→reinforcement learning) were rejected on their
publication titles despite passing lexical screening, and 8 more collapsed
to single-publication support once non-supporting titles were removed.
Labels in `research_topic_source` are faculty-profile-level area lists
reused across that faculty's publications — never per-publication topic
evidence — which is now an explicit spec rule.

**No mapping is active or rendered publicly** (`active=false` on all 27;
validator F03/F10 guard this). Canonical data unchanged (`Data/` diff
empty; freeze PASS). Eligible mappings cover 4 topics / 7 questions —
thin, but real: AUT-009→TOP-EN-03, AUT-022→TOP-EM-02, SUT-019→TOP-PI-02,
UT-038→TOP-MA-27.

## Why presentation is deferred

The 4 eligible mappings are AI-audited, not human-reviewed; 12 records
sit in review queue on sibling-topic ambiguity (e.g. UT-002 digital-twins
topics sharing one publication); and activating 4 mappings on 7 of 406
question pages would add a sparsely populated group whose coverage
pattern could mislead. Activation gate for I68: human/governance review
of the 4 eligible + adjudication of the 12 queue items, then a level-2
group exactly as specced in `QUESTION_AND_FACULTY_INTEGRATION.md`.

## Astro diagnostics

Installed Astro **5.18.2**; compatible `@astrojs/check` is **0.9.12**
(peer: typescript ^5 || ^6; present transitively at 5.9.3). It is a
**direct devDependency** change (lockfile additions expected); not
installed this iteration per constraints. Exact proposal + commands in
`ASTRO_DEPENDENCY_PROPOSAL.md`.

## Validation

New `validate_faculty_topic_register.py`: **11/11**. Regression 22/22 ·
I66 relevance validator 11/11 · navigation OK (0 broken) · website
validator 0/0 · freeze PASS · register builder rerun byte-identical
(SHA-256 `02229a7d…`). Direct question-level evidence remains absent
exactly as I66 established; no Q5 claim is made beyond "a governed
evidence register now exists and is auditable".
