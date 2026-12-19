# Question-to-Researcher Evidence Audit

Method: recomputed from `Site/src/data/*` (derived from
CONTENT-RELEASE-1.11) and the built `Site/dist`. Machine-readable
evidence: `evidence_audit.json`, `question_field_people.json` in this
directory. All counts below were executed this iteration, not copied
from prior reports (the I63–I65 report directories named in the brief
do not exist in this tree).

## Data path traced

Question → Topic → Field → Faculty–field links → Publications → Sources,
plus Claims and Relations registers.

| Relationship | Exists? | Evidence |
|---|---|---|
| Claim targets a question | **No (0/1,001)** | targets: FLD 840, SUB 143, TOP 18 |
| Relation involves a question | **No (0/875)** | from-prefixes: FLD 863, SUB 12 |
| Question source = publication parent source | **No (0 overlap)** | question sources 423 `SRC-*`; publication parents 63 |
| Question source = faculty-link source | **No (0 overlap)** | link sources 276 `PSRC-*` |
| Faculty ↔ topic mapping | **No** | links.json keys are faculty/field/tier/confidence/evidence/source_ids/rationale only |
| Faculty ↔ subfield mapping | **No** | same register; subfield scopes exist as text only |
| Faculty ↔ field mapping | Yes (488) | tiers PRIMARY 149 / SECONDARY 215 / OCCASIONAL 124 |
| Publication ↔ faculty | Yes (234 links) | Primary 216, co-author 15, unverified-excluded 3 |
| Publication ↔ topic (governed ID) | **No** | only free-text `research_topic_source` in source language |

## Per-question researcher availability

- Questions with ≥1 parent-field researcher: 385/406; with ≥1 PRIMARY: 289.
- Questions with **zero** mapped researchers: **21** (fields with no
  faculty links, e.g. FLD-EM-05: QST-EM-25…29+).
- Distribution extremes: QST-EM-01 (FLD-EM-01) lists 25 (9/13/3 by tier);
  QST-SE-21 (FLD-SE-05) lists 19 with 13 PRIMARY; 22 questions list
  exactly 1 person; 96 questions have people but no PRIMARY mapping.
- Topics with registered claims: 9 topics / 15 questions (claims target
  TOP rarely; most topic evidence is source lists, not claims).
- Faculty with zero active publication links: 5 of 101 — their field
  mappings rest on declared/core-area evidence per profile pages.
- Link evidence strength: DIRECT_PRIMARY 149, CORROBORATED_SECONDARY 137,
  SINGLE_SECONDARY 78, INFERRED 84, INSUFFICIENT 40. Confidence:
  High 78 / Medium 286 / Low 124.

## Judgement per conceptual level

1. **Direct question evidence — unsupported for every question.** No
   record type connects a researcher/publication to a question ID.
2. **Related research-area (topic/subfield) evidence — unsupported at
   researcher level.** Subfield claims exist (143) but no researcher is
   mapped to subfields or topics; using publication free-text labels
   would be manufactured inference and was rejected.
3. **Parent-field context — directly supported** by the 488-link
   register with tier/confidence/evidence-strength/rationale. This is
   the only honest basis for the researcher list.
4. **No supported researcher — applicable to 21 questions**, now
   surfaced explicitly instead of an empty-association list.

## Pre-I66 presentation

The pre-I66 page already carried an honest sentence ("None is shown as
working specifically on this question") and tier grouping (Iteration
61). Gaps found: no explicit level structure; no per-person reason to
believe relevance (recorded publication count) without opening every
profile blind; the zero case read as a plain muted sentence
indistinguishable from a broken list. I66 presentation changes address
exactly these without touching canonical data.
