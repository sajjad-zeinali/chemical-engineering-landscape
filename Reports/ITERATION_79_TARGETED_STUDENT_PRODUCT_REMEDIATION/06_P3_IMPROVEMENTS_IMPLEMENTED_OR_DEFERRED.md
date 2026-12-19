# 06 — P3 improvements: implemented or deferred

Per I79 §3, only the two authorised low-risk items were implemented; all
other P3 findings from I78 are explicitly deferred to post-cleanup product
assessment. Nothing below was silently half-done.

## Implemented

### I78-F06 — Derived-publication label in Search cards

`Site/src/pages/search/index.astro` (`pathwayLine`): when the record type
is `field`, the publications rel group is now labelled
**“Publications by mapped researchers”** (these entries are derived via
faculty–field links in the builder, unlike a Researcher card's direct
publication links, whose label is unchanged).

Verified live: Search `distillation` → FLD-SE-01 card reads
“Publications by mapped researchers: CFD–DEM investigation…, Insulin
Signaling Pathway Model…” — the exact I78-F06 example, now correctly
qualified.

### I78-F07 — SUB-PS-01-04 cross-reference to FLD-PS-02

`Site/src/pages/subfields/[id].astro`: a targeted panel renders only on
SUB-PS-01-04 (“Simulation as a field in its own right”), linking
FLD-PS-02 Process Modelling and Simulation and stating that the subfield
remains registered under FLD-PS-01 §C. Wording is factual from the two
records' scopes (PS-02's own scope notes synthesis is PS-01); no new
relationship is asserted as evidence — it is a navigational cross-reference,
labelled as such by placement under the scope section.

Verified: panel text + `fields/FLD-PS-02/` link present on the rendered
page (screenshot 04); no other subfield page carries the panel (conditional
on the exact subfield ID).

## Deferred (explicitly, with reasons)

| Finding | Disposition |
|---|---|
| I78-F05 fragment-method repetition/badge tension | Deferred — presentation dedupe is safe but touches the educational-panel governance boundary (edu-layer re-audit); belongs with cleanup-phase presentation work, not this targeted pass |
| I78-F08 Questions Explorer eager rendering | Deferred — performance polish (show-more pagination pattern exists on /evidence/); no student correctness impact |
| I78-F09 microcopy (maintainer note, “Tier-3”, stale applications sentence) | Deferred — wording-only; batch with next copy pass. (The stale-sentence half is now arguably more visible since /applications/ + /processes/ exist; still P3.) |
| I78-F10 EN-05 PRC-004 parenthetical | Deferred — field-document wording is release content; needs governed amendment, not a presentation patch. F02 linkification softens it (PRC-004 now resolves to its canonical definition). |
| I78-F11 mobile header height | Deferred — usable as-is; collapse control is a design trade-off for cleanup assessment |
| I78-F12 stale root topics.json | Deferred — release-governance act (provenance marking), zero student impact |
| I78-F13 PI-08 structure | No action recommended (protected by brief; low student impact) |
| I78-F14 README staleness | Deferred to publication act (owner-gated) |
