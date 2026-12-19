# Next Iteration Roadmap (recommendation for Iteration 67)

## Recommended primary product step: govern topic-level researcher evidence

I66 proved levels 1–2 cannot be shown honestly from current canonical
data. The smallest governed change that unlocks real student value —
without inventing relationships — is one canonical register addition,
in a future iteration with explicit data-change authorization:

1. **Faculty↔topic mapping register** (mirroring `faculty_field_links`):
   `faculty_id, topic_id, tier, confidence, evidence_strength,
   source_ids, rationale, unresolved` — derived only from recorded
   publication-title matches and declared/core areas, with the same
   audit discipline (signals, single-hit flags, human review queue for
   thin evidence). Publications already carry free-text topic labels;
   mapping those to topic IDs is a governed curation task with an
   auditable decision per (faculty, topic), never a runtime string
   match.
2. **Presentation:** insert the level-2 group ("Researchers recorded
   for this topic") above the level-3 parent-field list, keep both
   panels, and extend `validate_question_researcher_relevance.py`
   before release. Level 1 (question-specific) should remain
   unimplemented until publication↔question evidence exists; do not
   let topic mappings be relabelled as question relevance.
3. **Content QA:** sample-audit low-confidence/single-hit topic
   mappings on profile pages (signals already expose hit counts).

Expected benefit: students can distinguish "recorded for this topic"
from "in this field" — the exact confusion I66 had to disclose but
could not resolve with data. Cost driver is curation/audit of
101 faculty × 248 topics candidates, pruned by existing publication
lists; no site-architecture change needed.

## Carry-over code hygiene (small, sequenced)

1. **Install `@astrojs/check`** (pinned, devDependency, user-approved)
   and run `astro check`; classify and fix only new findings. Removes
   the one diagnostics blind spot documented in I66.
2. **Recover or supersede the missing I63–I65 artifacts:** locate the
   originals outside this tree if they exist, or formally record in
   I67's preflight that the constructed equivalents (I66 battery +
   validator) are the canonical replacements. Do not let absent
   reports keep being cited as read.
3. **Browser spot-check** of mobile navigation + search/compare/
   shortlist interactions (the one verification class I66 covered only
   statically), ideally via the existing Playwright setup if available.
4. **Builder modularization:** continue only if a measured need appears
   (e.g. a second consumer of the context object); I66 required no
   structural change and the zero-diff regeneration discipline should
   be kept as the acceptance test for any future refactor.

## Explicitly not recommended

- Inventing question↔faculty links, relevance scores, or confidence
  percentages from field proximity or free-text labels.
- Cosmetic line-count refactoring of the builder without a consumer.
- Republishing/landing I66 changes without the usual release process
  (I66 made no commit/push/deploy, per constraints).
