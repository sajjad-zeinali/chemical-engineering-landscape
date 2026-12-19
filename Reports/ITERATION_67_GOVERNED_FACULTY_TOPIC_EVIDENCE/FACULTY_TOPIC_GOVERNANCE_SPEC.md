# Faculty–Topic Governance Specification (Iteration 67)

Status: governs `faculty_topic_candidate_register.json` (internal-only,
not activated). Companion validator:
`Scripts/validate_faculty_topic_register.py`. Builder:
`Scripts/build_faculty_topic_register.py`.

## 1. Evidence distinctions (never collapsed)

| # | Proposition | Recorded by |
|---|---|---|
| E1 | A publication discusses a topic | publication title/label vs topic name+scope |
| E2 | A faculty member is attributed to that publication | publication-link register (Primary/co-author; excluded = unverified) |
| E3 | The faculty member actively researches that topic | convergence of E1+E2 across publications, field consistency, audit |
| E4 | The topic is relevant to a specific question | topic↔question membership only (`topics.question_ids`); E3 does **not** imply question-level work (I66 level 1 remains absent) |

A faculty–field mapping never by itself creates a faculty–topic mapping;
it is used only as a consistency constraint (topic's field must be among
the faculty's mapped fields), never as positive topic evidence.

## 2. Schema (mirrors faculty_field_links conventions)

`mapping_id` (FTM-nnnn) · `faculty_id` · `topic_id` · `field_id` (topic's
field, denormalized for integrity checks) · `candidate_class` ·
`review_status` · `active` (always false in this register) ·
`single_hit` · `supporting_publications[]` (id, association type,
authorship status, title, label/title token overlaps) · `evidence{}`
(label segment, profile-level flag, field-consistency, ambiguity,
signal-convergence flags, field-mapping PUB evidence, discovery
description) · `rationale` · `provenance{}` · `question_ids[]` (topic's
questions, context pointer only).

## 3. Evidence rules

**R1 Publication–topic (E1).** Discovery requires ≥2 content-token overlap
between (publication label segment OR publication title) and the canonical
topic **name** (description overlap alone is too broad and unused).
The label segment is a faculty-profile research-area list reused verbatim
across that faculty's publications (verified in data): it is evidence about
the faculty's declared areas, weaker than a title. Audit verdicts rest on
titles primarily; label-only support cannot make a record eligible.

**R2 Attribution (E2).** Only active publication links count
(`exclude_from_active_statistics` false). Excluded/unverified attributions
(n=3 publications, e.g. PUB-0113) contribute nothing. Publications whose
authorship status is `PUBLICATION_IDENTITY_UNVERIFIED` are excluded from
supporting sets even when linked (precedent: PUB-0097 in SUT-010 record).
Co-author links count as attribution to the publication but are recorded
as such in every supporting entry.

**R3 Convergence screen (before audit).** A pair enters audit only if:
field-consistent ∧ ≥2 linked publications with overlap ∧ (some publication
has both label and title overlap ∨ some publication is cited in the
faculty's field-mapping evidence for that field). Same-field multi-topic
ambiguity is allowed through only when both-signals exist; audit must then
discriminate or demote.

**R4 Single-hit.** After audit, records with exactly one supporting
publication are `SINGLE_HIT` with `single_hit=true` — visible, never
silently eligible. Lexical single-publication pairs that never entered
audit are preserved as `INSUFFICIENT_SINGLE_PUB` (59 pairs).

**R5 Eligible.** `ELIGIBLE_AI_AUDITED` requires ≥2 audited supporting
publications whose titles support the topic scope, field-consistency, and
`review_status=AI_AUDITED_PENDING_HUMAN_REVIEW`. AI audit is not human
review or expert certification (stated in register and every report).

**R6 Ambiguity.** Sibling topics sharing the same supporting publication(s)
(e.g. TOP-EN-04/TOP-EN-20, TOP-EM-18/TOP-PS-05) go to `REVIEW_QUEUE` unless
titles discriminate scope. Half-scope support (simulation yes, history
matching no) is review, not eligible.

**R7 Historical vs current.** Publication years are recorded on profile
pages; the register makes no currency claim. A mapping says "recorded
publications support this topic", nothing about current activity,
supervision, or availability.

**R8 Exclusion preservation.** Field-inconsistent lexical pairs (78),
insufficient single/multi pairs (76), and audit-rejected records (3, kept
in-register as EXCLUDED with empty supporting sets and rationale) are all
preserved with reasons. Nothing is silently discarded.

**R9 Review queue.** `REVIEW_QUEUE` records require governance adjudication
(sibling-topic choice, half-scope ruling) before any activation decision.
Queue membership is a first-class outcome, not a failure.

**R10 Activation.** No record may become `active=true` except by a future
governed iteration that (a) human-reviews eligible records, (b) adjudicates
the queue, (c) extends validators, and (d) documents presentation. The
validator fails the build if any record is active prematurely (F03) or if
any FTM/topic-group content reaches public output (F10).
