# Evidence Audit Results (AI-led, Iteration 67)

Method: for each of the 27 screened candidates, publication titles, label
segments, authorship/association statuses, and topic name+scope were read
and judged against spec rules R1–R6. Verdicts with per-record rationale
are stored in `faculty_topic_candidate_register.json` (builder:
`Scripts/build_faculty_topic_register.py`, AUDIT_VERDICTS). This was an
AI-led audit — **not human-reviewed, not expert-certified**.

## ELIGIBLE_AI_AUDITED (4) — multi-publication title support

| Mapping | Faculty → Topic | Supporting publications |
|---|---|---|
| FTM-0004* | AUT-009 → TOP-EN-03 Low-carbon hydrogen production | PUB-0165, PUB-0166 (both blue-hydrogen titles) |
| FTM-0006* | AUT-022 → TOP-EM-02 Hybrid/interpretable surrogate modelling | PUB-0197/0198/0199 (interpretable ML, hybrid model, surrogate optimisation) |
| FTM-0013* | SUT-019 → TOP-PI-02 Pore-scale flow & upscaling | PUB-0114, PUB-0115 (both pore-scale simulation titles) |
| FTM-0027* | UT-038 → TOP-MA-27 Hydrogel network design | PUB-0070, PUB-0071 (double-network hydrogel titles) |

*IDs as generated in register order; see register JSON for authoritative IDs.

## SINGLE_HIT (8) — effective support collapses to one publication

AUT-005→TOP-SE-15 (PUB-0150 only; siblings are gas separation) ·
SUT-004→TOP-EN-02 (PUB-0085; PUB-0086 is CO2 capture) ·
SUT-010→TOP-PI-06 (PUB-0096; PUB-0097 removed — identity unverified) ·
SUT-013→TOP-PI-06 (PUB-0100) · SUT-023→TOP-SE-14 (PUB-0121) ·
UT-022→TOP-PI-16 (PUB-0042 exact title match) · UT-031→TOP-EN-03
(PUB-0060) · UT-034→TOP-TF-13 (PUB-0065).

## REVIEW_QUEUE (12) — ambiguity or half-scope

Sibling-topic sharing: SUT-014→TOP-EN-04/TOP-EN-20 (one MOF paper);
UT-002→TOP-EM-18/TOP-PS-05 (one digital-twins paper); UT-005→TOP-EN-04/
TOP-EN-20/TOP-PI-29 (underground H2 papers shared across three topics);
SUT-024→TOP-PS-11/TOP-PS-12 (one multi-agent paper).
Weak/half-scope: AUT-010→TOP-SE-13 (membrane techno-economics ≠ transport
theory); SUT-016→TOP-PI-01 (simulation yes, history matching no);
UT-034→TOP-MA-08 (melt behaviour ≠ processing rheology, indirect only).

## EXCLUDED after audit (3) — screen passed on labels, titles refute

- AUT-006→TOP-RE-05 photocatalytic water splitting: titles are CO2
  capture, diclofenac degradation, meshes, water flooding.
- AUT-007→TOP-PS-13 reinforcement learning: titles are methanol
  reforming optimisation; "ML" profile label is generic.
- UT-004→TOP-PI-01 reservoir simulation/history matching: titles are
  underground-hydrogen site selection (also grounds UT-005 queue records).

## Audit findings about the evidence base itself

1. `research_topic_source` labels are **faculty-profile area lists**
   repeated across that faculty's publications — useful for discovery,
   inadmissible as per-publication topic proof (3 exclusions above are
   label-only artifacts).
2. Sibling topics with near-identical names (two digital-twin topics,
   three underground-storage topics) are the dominant ambiguity source;
   publication titles rarely discriminate them.
3. Field-mapping PUB evidence (signals) converged for most screened
   records but did not discriminate topic scope — it evidences the
   field, as designed.
