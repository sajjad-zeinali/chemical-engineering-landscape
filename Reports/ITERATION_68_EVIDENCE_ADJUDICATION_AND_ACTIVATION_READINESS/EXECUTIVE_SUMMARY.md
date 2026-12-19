# Iteration 68 — Executive Summary

**Verdict: PARTIALLY_READY** — 4 of 16 deeply-audited mappings are ready
for AI-governed activation and are implemented in the presentation
layer (working tree only; no commit/push/deploy). The rest remain
provisional, queued, rejected, or insufficient with reasons preserved.

## Deep audit headline: independence matters

The I67 eligible set did not survive unchanged. **AUT-009→TOP-EN-03 was
demoted to provisional**: its two supporting publications (PUB-0165,
PUB-0166) are the same paper recorded twice — identical authors,
PUB-0166's title is the full form of PUB-0165's truncated title, same
journal/year; only one is Crossref-verified. Effective independent
support = 1, below the activation rule. The other three I67-eligible
mappings passed with genuinely independent publications (AUT-022: 3,
SUT-019: 2, UT-038: 2), and one queued case resolved upward:
**UT-005→TOP-PI-29** (2 independent verified publications discriminating
to underground-storage scope) joins the ready set.

Queue outcomes (12): ready 1 · provisional 2 (SUT-014→TOP-EN-20,
SUT-024→TOP-PS-12, both discriminated but single-publication) ·
rejected 2 · insufficient 1 (SUT-016: empty canonical authors field) ·
returned to review 6 (mostly sibling-topic ambiguity that title-level
evidence cannot separate). No threshold was lowered anywhere.

Evidence availability, stated plainly: **no full texts or abstracts
exist in either repository** — the deep audit rests on verified
bibliographic metadata (Crossref/title-search identity notes), titles,
and topic scope. That basis is sufficient for the 4 ready mappings
under the documented rule; it is the binding constraint on the rest.

## Activation + presentation

Activation rule (valid refs, active attributions only, ≥2 independent
supporting publications, field consistency, explicit approved status,
recorded rationale) is encoded in the builder and enforced by the
validator (F03/F06/F10). Activated: AUT-022→TOP-EM-02, SUT-019→TOP-PI-02,
UT-005→TOP-PI-29, UT-038→TOP-MA-27 — 7 question pages gain a distinct
“Researchers recorded for this topic” section with linked supporting
publications, basis line, and the standing not-this-question disclaimer.
Verified in a real browser at desktop and 390px. Level-1 (direct
question) evidence remains absent everywhere; I66 guarantees intact
(relevance validator 11/11, regression 22/22, navigation/website/freeze
green, two builds byte-identical over 3,118 files).

## Preservation + tooling

The 41 recovered historical files are hash-intact (41/41 vs I67
manifest), untracked but not ignored in the internal repo — single-copy
risk documented with a concrete owner-approval preservation action
(commit them internally; do not publish). `@astrojs/check@0.9.12`
proposal reconfirmed, not installed; no lockfile change.

## Counts

Deeply audited 16 · ready 4 · provisional 11 register-wide (3 new +
8 carried) · returned to review 6 · rejected 5 · insufficient 1 ·
preserved not-registered 154. Canonical `Data/` untouched. Q5 surface
improved on 7/406 questions (1.7%) with inspectable evidence; the other
99.3% keep the honest I66 parent-field treatment.
