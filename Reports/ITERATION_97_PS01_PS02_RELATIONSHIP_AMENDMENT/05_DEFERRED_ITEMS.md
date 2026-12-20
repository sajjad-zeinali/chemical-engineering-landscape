# 05 — Deferred items and remaining limitations

## Deferred (same defect class, deliberately not amended here)

Census of PS-01/PS-02 document cross-reference rows still without
register edges (recomputed against the amended register). Each needs its
own evidence/type assessment in a future governed amendment; none was
touched in I97 to keep scope to the I95-F03 pair:

| Document row | Register state | Notes |
|---|---|---|
| PS-01 → PS-06 (related_to; shares pinch targeting) [CLM-PS00007/78] | missing both directions | Straightforward candidate, same pattern as I97 |
| PS-01 → PS-03 (related_to; design controls degrees of freedom) [CLM-PS00078] | missing both directions | Candidate |
| PS-02 → PS-03 (related_to; supplies dynamic models) [CLM-PS00030/33] | missing both directions | Candidate |
| PS-02 → PS-07 / PS-02 → EM-01 (related_to) | reverse edges exist (PS-07→PS-02, EM-01→PS-02); forward missing | Reciprocity adjudication needed |
| PS-01 → PS-04, PS-02 → PS-04 ("uses_method" rows) | missing | FLD→FLD uses_method needs the same type adjudication as I97 (related_to vs MINLP method records MTH-054 already registered on PS-01) |
| PS-01 → RE-01/SE-01..09 ("employs_technology (unit operations)") | represented via TEC records, not field edges | Likely correctly unregistered as field edges; confirm in future census |

Recommended vehicle: one future amendment batch for the PS-domain
cross-reference census above, with per-row evidence in the I97 format.

## Literal polymer reading

FLD-MA-01 ↔ FLD-EM-02 was **rejected as stated** (no canonical
"polymer simulation" field; neither document mentions the other; see
`01_…md` §2). If a future iteration wishes to represent polymer
molecular simulation, the correct targets to assess would be EM-02's
subfields vs MA-01/MA-04 topics — a new assessment, not an I97 amendment.

## Other limitations (unchanged by I97)

- Claim basis honesty: CLM-PS00005/13 support the flowsheet-simulation
  activity/history cited on both rows; the workflow-semantics support
  rests on the field documents' own §A/cross-reference statements plus
  CLM-PS00003. This meets the register's DOCUMENTED bar (most peer
  related_to rows carry no claim citations at all) but is release-internal
  documentary evidence, not external expert validation — none is claimed.
- I95-F08 (vocabulary coverage), fragment repetition, and mobile header
  remain deferred per prior iterations; untouched here.
- Live GitHub Pages still serves the pre-I96 build; publishing the
  I96+I97 state remains the owner's separate act. This report and the
  amendment are uncommitted in the working tree.
