# Iteration 69 Roadmap (recommendation)

## Primary: widen defensible topic evidence without lowering the bar

1. **Title-first discovery pass.** I67/I68 showed profile-label overlap
   generates most false candidates (3 audit rejections were label-only).
   Re-run discovery weighting publication *titles* (and, where records
   exist, verified titles) above labels; route label-only hits straight
   to preserved-insufficient. Expected: fewer, cleaner candidates.
2. **Abstract retrieval where already recorded.** Publication records
   carry Crossref/title-search identity notes but no abstracts. If the
   project later records abstracts with provenance, E1 (publication
   discusses topic) can be audited on abstracts instead of titles —
   the single biggest evidence-quality upgrade available. Do not fetch
   unrecorded web abstracts into evidence without a provenance rule.
3. **Adjudicate remaining queue selectively:** the 6 returned cases are
   mostly sibling-topic ambiguities that title evidence cannot separate;
   abstracts (item 2) are the honest unlock, not lowered thresholds.
4. **Duplicate-record hygiene in canonical publications:** PUB-0165/0166
   show the same work entering twice via different sample registers.
   A governed dedup pass (same authors + title containment + journal/year)
   would protect publication counts everywhere — owner-authorized
   canonical change, separate iteration.

## Presentation

- Faculty-profile “Recorded topics” block for the 4 activated faculty
  (deferred from I68 prototype) once question-page behaviour is accepted.
- Re-measure affected routes after any coverage growth; keep level-2
  groups publication-linked and single-hit wording explicit when
  provisional records are ever activated (currently none are).

## Platform / records (owner decisions pending)

- Approve/install `@astrojs/check@0.9.12` + `typescript@5.9.3`
  (devDependencies), classify first-run diagnostics.
- Commit the 41 recovered historical files in the internal repository
  (preservation step 1) — hashes verified intact in I68.
- Decide publication/relicensing path for the I66–I68 working-tree
  changes (all still uncommitted by constraint).

## Explicitly not next

- Question-level (level-1) relevance claims of any kind.
- Activating provisional/single-hit records to raise coverage.
- Bulk lexical promotion or score invention.
