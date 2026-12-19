# Activation Governance

## Status model (existing schema extended minimally, no new machinery)

Register record lifecycle now carried by three existing-style fields:

| Field | Values | Meaning |
|---|---|---|
| `candidate_class` | ELIGIBLE_AI_AUDITED / SINGLE_HIT / REVIEW_QUEUE / EXCLUDED | I67 screen+audit class (historical, immutable in builder) |
| `adjudication.final_class` | READY_FOR_AI_GOVERNED_ACTIVATION / RETAIN_AS_PROVISIONAL / RETURN_TO_REVIEW_QUEUE / REJECTED / INSUFFICIENT_EVIDENCE | I68 deep-audit outcome |
| `activation_status` + `active` | APPROVED_FOR_GOVERNED_ACTIVATION ⇒ active=true; else NOT_ACTIVATED ⇒ active=false | the only path to public rendering |

No further statuses were added; provisional and review-required are
represented by `final_class` + `active=false`, which the validator and
export both enforce.

## Reproducible activation rule (all must hold)

1. Valid faculty/topic/publication references (validator F05).
2. Active publication links only; no excluded/unverified attribution in
   any supporting set (F05 active-link check).
3. `independent_supporting_publications ≥ 2` after duplicate collapse,
   recorded in the adjudication block (F06).
4. Field-consistency: topic field ∈ faculty's mapped fields (F06).
5. Explicit `activation_status=APPROVED_FOR_GOVERNED_ACTIVATION` with a
   recorded audit rationale (builder ADJUDICATION dict; F06).
6. Presentation export contains activated records only; public output
   must present exactly the activated set (F10).

Any record failing a condition cannot be exported: the builder derives
`active` solely from `final_class`, and the validator fails on mismatch.

## What activation does and does not claim

Activation asserts: "the collection records ≥2 independent publications,
attributed to this faculty member, whose titles/subjects support this
topic's scope, adjudicated 2026-12-19 by AI-led deep audit."
It does **not** assert direct work on any question under the topic,
current activity beyond the recorded 2025–2027 publications, supervision
availability, or human/expert certification. Template wording carries
these limits verbatim.

## Change control

Register mutations occur only by editing the builder's verdict tables
and re-running it (deterministic, hash-checked). Canonical
`Data/Releases` scientific data is untouched; the presentation export
(`Site/src/data/faculty_topics.json`) is a derived artefact of the
builder, regenerated on each run. Deactivation = changing a verdict and
re-running; the export and site follow automatically.
