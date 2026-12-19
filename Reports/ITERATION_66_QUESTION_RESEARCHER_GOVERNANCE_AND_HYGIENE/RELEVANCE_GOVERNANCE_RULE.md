# Question-to-Researcher Relevance Governance Rule (Iteration 66)

Status: IMPLEMENTED in the presentation layer only. Canonical scientific
data unchanged. Enforced by `Scripts/validate_question_researcher_relevance.py`
(checks V01–V11).

## Evidence model the rule is grounded in

Question (406) → Topic (`topic_id`, 248) → Field (`field_id`, 67) →
Domain. Faculty–field links (488) carry tier
(PRIMARY/SECONDARY/OCCASIONAL), confidence, evidence strength, rationale
and parent source IDs. Publications (219) link to faculty via the
publication-link register (Primary / co-author / unverified-excluded).
Claims (1,001) target fields, subfields, or topics — never questions.
Relations (875) run from fields/subfields — never questions.

## The four levels

### Level 1 — Direct question evidence
- **Definition:** a governed record explicitly links a researcher, or a
  publication authored by them, to the specific question ID.
- **Inclusion:** only a canonical question↔researcher or
  question↔publication link with provenance.
- **Status in CONTENT-RELEASE-1.11:** **does not exist** (0 claims target
  questions; 0 relations involve questions; question sources disjoint
  from publication/link sources — validator V01–V04).
- **Display rule:** when absent, the page must state that no direct
  evidence is recorded and must not use "works on this question"
  language except inside a negation. No level-1 researcher is ever
  shown from field proximity.

### Level 2 — Related research-area (topic/subfield) evidence
- **Definition:** a governed researcher mapping to the question's topic
  or to a subfield containing that topic.
- **Inclusion:** a canonical faculty↔topic or faculty↔subfield mapping.
- **Status:** **does not exist** — faculty mappings are field-level
  only (validator V05). Publications carry free-text topic labels in
  the source-profile language; these are not governed IDs and are
  never string-matched to manufacture topic relevance.
- **Display rule:** when absent, state that no topic/subfield-level
  researcher mapping is recorded. Field-tier strength must not be
  re-labelled as topic relevance.

### Level 3 — Parent-field context (the only populated level)
- **Definition:** a faculty–field link to the question's parent field.
- **Inclusion:** every researcher with a recorded link to that field,
  grouped PRIMARY → SECONDARY → OCCASIONAL (then any other recorded
  tier), exactly as the field page/faculty register records them.
- **Evidence shown:** mapping tier (group heading), institution, and
  the researcher's recorded linked-publication count, computed with
  the same active-links rule as the profile page (publication links
  excluding `exclude_from_active_statistics`; unverified attributions
  such as PUB-0113 are never counted). The count is a collection fact
  pointing to the profile, where publications and mapping basis can be
  inspected; it is not a relevance score.
- **Display rule:** always under the "Researchers mapped to the parent
  field" heading with the governance panel stating levels 1–2 are
  absent. A mapping is described as a coverage fact, never as a
  supervisor/thesis recommendation.

### Level 4 — No supported researcher identified
- **Definition:** the parent field has zero faculty mappings.
- **Status:** 21 of 406 questions (e.g. all questions in FLD-EM-05).
- **Display rule:** render the explicit "No supported researcher
  identified for this field" panel, list nobody, and frame the gap as
  missing recorded evidence — not evidence of an empty research area.
  Never fill with faculty from neighbouring fields.

## Ambiguous cases

- **Multiple publications/mappings:** counts are per-researcher totals
  from the link register; a publication grounding several field
  mappings is counted once per researcher (profile rule). No ranking,
  weighting, or confidence percentage is derived.
- **Co-author links** count as recorded links on the profile and in
  the count; co-authorship is collaboration, not sole ownership
  (wording already on profiles).
- **Unverified attributions** (`exclude_from_active_statistics`) are
  excluded from counts and never used to place a researcher.
- **Tier vs relevance:** PRIMARY describes the strongest recorded
  evidence for the *field mapping*; it does not upgrade level-3
  context to level-1/2 relevance.
- **Missing field/topic resolution:** validator V06 requires every
  question to resolve to a topic and field; a failure blocks release
  rather than rendering a degraded list.

## User legibility

The panel uses three visibly distinct bullets matching the levels,
states the collection-wide facts ("for this question or any other in
this release"), and each listed name carries its tier group plus
publication count. No badges, scores, or percentages were added.
