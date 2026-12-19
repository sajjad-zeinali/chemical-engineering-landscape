# Question and Faculty Integration

## Decision: presentation DEFERRED (no public change in I67)

The register is ready for controlled activation review, but public
integration is premature for three evidence-based reasons:

1. **Thin eligible set.** 4 eligible mappings cover 7 of 406 questions.
   A level-2 group appearing on 7 pages and absent on 399 would encode
   coverage accident as if it were relevance geography.
2. **Review depth.** Eligible records are AI-audited, not
   human-reviewed; 12 sibling-ambiguity records await adjudication.
   Activating now would present machine judgment as collection fact.
3. **I66 guarantees.** The I66 panel promises students that topic-level
   researcher evidence is not recorded. Flipping that promise requires
   the governance gate below, not a rendering tweak.

Public output is therefore byte-unchanged by I67 (validator F10 proves
no FTM/topic-group content in dist; site diff remains only the I66 work).

## Specced future integration (I68, after review gate)

Question pages gain, **above** the existing parent-field section and
visually/panel-separate from it:

> **Researchers recorded for this topic** — derived from activated
> faculty–topic mappings where `topic_id` = this question's topic.
> Each entry: name → profile (wiring unchanged), supporting publication
> titles/IDs linked to publication pages, single-hit flag rendered
> visibly where applicable, and the standing sentence: "Recorded for
> the topic, not shown as working on this specific question." The I66
> level-3 parent-field section remains, mutually exclusive in wording.

Faculty profile pages gain a "Recorded topics" block listing activated
mappings with supporting publications and basis — same evidence already
shown in field rows, no new claims. Questions/topics with no activated
mapping show nothing (no placeholder group): the I66 panel text must be
updated in the same iteration to describe level 2 as "recorded for a
small number of topics in this collection" with a link to the coverage
accounting, or the panel and data will contradict each other.

## Activation gate (all required)

1. Human/governance review accepts/rejects each of the 4
   ELIGIBLE_AI_AUDITED records (outcomes recorded in register).
2. The 12 REVIEW_QUEUE records are adjudicated (sibling topic chosen,
   half-scope ruled) or formally deferred with reasons.
3. Register regenerated with reviewer decisions; validator extended to
   assert accepted records' `active=true` path and public-group exactness
   (mirror of I66 V07 style: listed set == activated set per question).
4. I66 relevance validator expectations updated for the new level-2
   wording so panels, groups, and validator cannot drift apart.
5. Page-size re-measured on affected routes only.

## Q5 reassessment

Against the recovered I63 Q5 definition ("Relevant professors/
publications, how strongly?"): I67 improves the *evidence position*
behind Q5 (a governed, auditable faculty–topic register exists; basis
per mapping is inspectable) but does **not** yet improve the student-
facing journey, because nothing renders. Claiming Q5 progress at the
product surface before activation would repeat the overstatement I66
removed. Scored honestly: Q5 preparation — advanced; Q5 surface — unchanged.
