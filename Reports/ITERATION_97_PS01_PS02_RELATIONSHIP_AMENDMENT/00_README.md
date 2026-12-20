# Iteration 97 — PS-01 / PS-02 Governed Relationship Assessment and Amendment

**Outcome: A — AMEND (for the canonical pair FLD-PS-01 ↔ FLD-PS-02), with a
naming correction.** Two reciprocal `related_to` relations were registered
in `CONTENT-RELEASE-1.11` under the established in-place governed-amendment
workflow (I88/I92 precedent), with claim-cited evidence, manifest re-hash,
and builder regeneration. No commit/publish was performed.

## Identity correction (material)

The brief names the pair "PS-01 — Polymer Synthesis / PS-02 — Polymer
Simulation". **No such canonical records exist.** Verified against
`Data/Releases/CONTENT-RELEASE-1.11/taxonomy/fields.json`:

- **FLD-PS-01 = Process Synthesis and Design** (DOM-PS Process Systems,
  Design and Control) — "deciding flowsheet structure and equipment
  selection before detailed simulation (FLD-PS-02)…"
- **FLD-PS-02 = Process Modelling and Simulation** — "choosing what to
  build is FLD-PS-01"

Polymer synthesis science is FLD-MA-01; there is no polymer-simulation
field. I95-F03 (the finding this iteration resolves) concerns exactly
FLD-PS-01/FLD-PS-02, so the assessment and amendment address that pair.
The literal polymer reading (FLD-MA-01 ↔ FLD-EM-02) was separately
assessed and **rejected as stated** — neither document mentions the other
field, MA-01's cross-reference table (which accurately mirrors its
registered edges) has no EM-02 row, and no canonical "polymer simulation"
field exists to relate to. Details in `01_RELATIONSHIP_ASSESSMENT.md` §2.

## Verdict summary

- **Relationship justified:** both field documents' cross-reference tables
  already list each other with the same claim basis (CLM-PS00005,
  CLM-PS00013); both §A scopes state the sequential handoff (synthesis
  supplies structural decisions → simulation analyses/refines them);
  CLM-PS00003 supports the unified modelling/simulation/synthesis
  treatment. The register simply never extracted these two rows — PS-01
  had zero outgoing `related_to` edges despite listing four related
  fields in its own table.
- **Type:** reciprocal `related_to` (narrowest valid field-to-field type;
  PS-01's document wording "uses_method (flowsheet simulation)" describes
  an activity and cannot target a field record under register semantics).
  Fields remain distinct; nothing implies interchangeability.
- **Evidence quality:** release-internal documentary evidence at
  DOCUMENTED confidence (both cross-reference tables + §A statements +
  cited claims), exceeding the bar of most existing `related_to` edges
  (many carry empty evidence arrays).

| File | Content |
|---|---|
| 01_RELATIONSHIP_ASSESSMENT.md | Scientific/semantic assessment incl. identity correction |
| 02_EVIDENCE_REGISTER.csv | Evidence rows with provenance |
| 03_AMENDMENT_RECORD.md | Exact changes (files, rows, hashes) |
| 04_VALIDATION_RESULTS.md | Schema/manifest/builder/browser checks |
| 05_DEFERRED_ITEMS.md | Other unregistered PS cross-refs + limitations |
| evidence/ | `apply_amendment.py` + pre-edit backups (local, uncommitted) |
| screenshots/ | PS-02 related rail, PS-01 Explore trail (desktop) |
