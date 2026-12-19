# Iteration 68 Roadmap (recommendation)

## Primary: governed activation review of the faculty–topic register

1. **Human/governance review** of the 4 ELIGIBLE_AI_AUDITED records
   (AUT-009→TOP-EN-03, AUT-022→TOP-EM-02, SUT-019→TOP-PI-02,
   UT-038→TOP-MA-27): accept/reject each on the recorded titles;
   decisions appended to the register with reviewer + date.
2. **Adjudicate the 12 REVIEW_QUEUE records**: sibling-topic choices
   (digital twins ×2, hydrogen storage ×3 topics, scheduling vs
   multi-agent) and half-scope rulings (history matching, rheology).
   Default if undecidable: keep queued — do not force resolution.
3. **Decide SINGLE_HIT policy**: keep flagged-invisible, or display with
   explicit "single supporting publication" wording. Recommendation:
   display only after step 1, flagged — students benefit from seeing
   thin evidence labelled thin.
4. **Expand eligible coverage honestly** (optional, same iteration or
   I69): re-run discovery with title-first signals (drop label-only
   candidates earlier), and consider using faculty *signals* evidence
   (publication-title hits per field mapping) as an additional
   convergence signal. Target quality, not count; expect attrition.

## Presentation activation (only after review gate in
`QUESTION_AND_FACULTY_INTEGRATION.md` steps 1–5)

- Level-2 group on question pages ("Researchers recorded for this
  topic… not shown as working on this specific question"), separate
  from I66 level-3 parent-field context; faculty "Recorded topics"
  block; I66 panel wording updated in the same change.
- Validators extended first (listed set == activated set per question),
  page sizes re-measured on affected routes.

## Tooling (approve + execute early in I68)

- Install `@astrojs/check@0.9.12` + `typescript@5.9.3` as devDependencies
  (proposal in `ASTRO_DEPENDENCY_PROPOSAL.md`); classify first-run
  diagnostics; fix only I68-introduced issues initially.
- Commit/archive the recovered internal report directories (owner
  action) so record recovery is durable.

## Explicitly not next

- Question-level (level-1) relevance derivation — still no evidence
  type exists for it; do not relabel topic mappings as question work.
- Bulk lexical promotion of the 154 preserved candidates.
- Builder refactor without a measured consumer need.
