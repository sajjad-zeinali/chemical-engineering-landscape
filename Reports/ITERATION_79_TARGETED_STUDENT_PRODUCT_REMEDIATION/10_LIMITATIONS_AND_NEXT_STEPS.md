# 10 — Limitations and recommended next steps

## Remaining limitations (all pre-existing, none introduced by I79)

1. **P2 (owner-blocked): DIF-C2.** 36 candidate-MTH passages remain on
   nine field pages pending the owner's A/B/C decision (audit recommends
   C hybrid, B fallback). I79 verified preservation; execution awaits
   authorization.
2. **PRC-006 provenance gap (release-level).** Its vocabulary entry has a
   definition but no `source_ids`; the card states this honestly. Backfill
   requires a governed release amendment with mined sources — not done here.
3. **Process relations remain sparse.** Cards list only recorded
   relation-table fields and document mentions (labelled by basis).
   Per-process topics/questions/claims do not exist as registered
   relations; standalone process detail pages remain unjustified until/if
   such relations are governed into existence.
4. **EN-05 PRC-004 parenthetical (F10)** still renders in frozen field-doc
   prose; linkification now gives readers the canonical PRC-004 definition
   one click away, but the wording fix itself is a release amendment.
5. **Deferred P3s** (F05 fragment repetition, F08 questions pagination,
   F09 microcopy, F11 mobile header, F12 root-copy provenance, F14 README)
   — see §06. None affects correctness of the remediated surfaces.
6. **Public deployment lag.** The live site still serves the `a2949f6`
   (I61–63) build. I66–I79 improvements — including this iteration — are
   visible only in the internal candidate until the owner publishes.

## Recommended next steps (in order)

1. **Owner commits the internal baseline** (I66–I79 working tree).
   Ready per §01: validated, deterministic, scoped diffs described in §08.
2. **Owner decides publication** of the baseline to the public repository
   (separate act; README deployment note refresh — F14 — can ride along),
   and the pending **DIF-C2 A/B/C** decision whenever ready.
3. **Begin the separately scoped code optimization/cleanup phase** under
   the I78 §11 conditions: freeze canonical semantics/release checksums/
   DIF-C2; gate on the full suite read completely (builder determinism +
   validate_website + regression 22/22 + navigation/discovery/gloss
   validators now in the gate set); treat the I79 builder seams
   (display-confidence derivation, PRC derived fields, process indexing)
   as behaviour to preserve, with the §09 acceptance cases as regression
   probes.
4. **Post-cleanup product pass (optional):** bundle deferred P3s
   (F05 presentation dedupe, F09 microcopy, F08 pagination) and reassess
   whether process detail pages are ever warranted by newly governed
   relations.

## Final statement

Iteration 79 implemented exactly the confirmed student-facing defects
within scope — search-confidence alignment, the processes index with
search/link integration, and mobile comparison — plus the two authorised
low-risk improvements, while preserving canonical semantics, protected
DIF-C2 content, and all unrelated working-tree state. The internal
baseline is validated and ready for the owner's commit decision before
code cleanup.
