# 01 — Relationship assessment

## 1. Canonical records inspected

| | FLD-PS-01 | FLD-PS-02 |
|---|---|---|
| Name | Process Synthesis and Design | Process Modelling and Simulation |
| Domain | DOM-PS Process Systems, Design and Control | DOM-PS |
| Scope (taxonomy) | "deciding flowsheet structure and equipment selection before detailed simulation (FLD-PS-02) and optimisation (FLD-PS-04)" | "flowsheet simulation (steady/dynamic, equation-oriented and sequential-modular); choosing what to build is FLD-PS-01" |
| Subfields (4) | conceptual design; heat/mass integration; debottlenecking; process simulation (SUB-PS-01-04) | equation-oriented/sequential; compartmental models; digital twins; model validation |
| Registered methods | 4 (MTH-051 shortcut/hierarchical, MTH-034 pinch, MTH-054 MINLP, MTH-032 TEA) | 2 (MTH-052 tearing, MTH-017 surrogate) |
| Registered technologies | 4 (TEC-001/003/004/006) | 1 (TEC-014 digital twin) |
| Topics / questions | 3 / 5 | 4 / 5 |
| Register relations (pre-amendment) | outgoing: 4 uses_method + 4 employs_technology; **related_to: none in either direction** | outgoing: 2 uses_method + 1 employs; incoming related_to from EM-01, EM-06, PS-07, RE-01, SE-01, SE-06 |

## 2. Identity correction: the brief's polymer labels

The brief's "PS-01 Polymer Synthesis / PS-02 Polymer Simulation" do not
match any canonical record (taxonomy verified above). Polymer synthesis
science is **FLD-MA-01** ("polymerization reactor engineering is
FLD-RE-06"); molecular/multiscale simulation is **FLD-EM-02** (general,
not polymer-specific). Assessment of the literal pair FLD-MA-01 ↔
FLD-EM-02:

- Neither field document mentions the other field (0 occurrences each,
  full-text counted).
- FLD-MA-01's cross-reference table lists exactly its registered
  neighbours (RE-06, RE-01, TF-05, MA-02, MA-06, PRC-010) — no EM-02 row.
- No field named or scoped as "polymer simulation" exists; polymer
  molecular simulation sits inside EM-02's general subfields
  (coarse-graining etc.) without a polymer-specific home.

**Literal-reading verdict: C (reject as stated).** There is no canonical
pair to amend, and inventing MA-01↔EM-02 would require fresh evidence
assembly beyond I95-F03's scope. The amendment below therefore addresses
the pair I95-F03 actually evidenced — FLD-PS-01 ↔ FLD-PS-02 — whose IDs
the brief also states correctly.

## 3. Is the PS-01 ↔ PS-02 relationship meaningful?

Yes — it is the textbook sequential dependency of process design:

- **PS-01 §A:** synthesis "supplies the structural decisions that
  FLD-PS-02 (modelling), FLD-PS-03 (control) and FLD-PS-04 (optimization)
  then analyse and refine [CLM-PS00003]"; §E schematic ends "verified
  flowsheet -> handed to FLD-PS-02/03/04".
- **PS-02 §A:** "Where FLD-PS-01 decides the flowsheet, this field builds
  the equations that describe it and the numerical strategies that solve
  them."
- **Both cross-reference tables list each other** (§4 evidence below) —
  the documents assert the relationship in their own governance format;
  only the register extraction is missing.
- **CLM-PS00003** (target FLD-PS-01, HIGH confidence, SRC-PS0033):
  Biegler/Grossmann/Westerberg unified treatment "linking modelling,
  simulation, synthesis and optimization" — the canonical PSE reference
  tying the two activities together.

Conceptual overlap alone would not suffice; here the *documents
themselves* record the directed workflow (decide → simulate → refine),
in both directions (simulation results feed back into synthesis choices:
PS-01 §D lists steady-state flowsheet simulation as a verification step
for candidate flowsheets).

## 4. Reciprocal, directional, or context-dependent?

**Reciprocal `related_to` pair**, with direction-specific rationales
preserved in each row's note/evidence:

- PS-02 → PS-01: document states `related_to; provides verified
  flowsheets` — use the stated type directly.
- PS-01 → PS-02: document states `uses_method (flowsheet simulation)`.
  Register semantics restrict `uses_method` to MTH targets (every
  existing uses_method row targets MTH-; discovery/compare layers map
  FLD→FLD only via related_to). The narrowest valid representation of
  "synthesis uses flowsheet simulation (PS-02's domain)" as a
  field-to-field link is therefore `related_to`, with the document's
  wording preserved in the row note. Method-level simulation methods
  remain separately registered on their own records (MTH-052 etc.).

Reciprocity is evidence-based, not cosmetic: each document lists the
other, mirroring 77 existing symmetric related_to pairs. It does **not**
imply equivalence — both scope statements retain the boundary
(deciding what to build ≠ solving the model), and `related_to` asserts
association only, consistent with all 347 existing edges of this type.

## 5. Evidence sufficiency

- **Cross-reference tables (both docs):** each lists the other field with
  basis [CLM-PS00005], [CLM-PS00013]. Precedent: the register's
  `related_to` edges overwhelmingly derive from exactly these tables
  (note text "Extracted from field document cross-reference table",
  most with empty evidence arrays).
- **Claims:** CLM-PS00005 (target PS-01; Grossmann & Harjunkoski 2019 on
  SPEED-UP/flowsheet computation ordering, SRC-PS0043) and CLM-PS00013
  (target PS-02; SPEED-UP 1964, SRC-PS0007+SRC-PS0043) support the
  simulation activity both rows cite; CLM-PS00003 supports the unified
  synthesis–simulation workflow. No claim asserts anything false if the
  edge exists — the edge records the documented workflow association,
  not a new scientific claim. **No new claim/source was needed**, so
  none was created (avoiding duplication per brief).
- **Indirect representation today:** scope cross-mentions (taxonomy +
  §A prose, linkified IDs in document body) and SUB-PS-01-04's bespoke
  panel pointing to PS-02. These explain in prose but are invisible to
  graph surfaces (Explore had no Related group for PS-01; compare's
  Related-fields row was empty for both). The amendment closes exactly
  that gap without touching prose.

**Decision: A (Amend)** — evidence and semantics justify a canonical
reciprocal `related_to` pair at DOCUMENTED confidence, via the
established I88/I92 in-place amendment workflow (`03_AMENDMENT_RECORD.md`).

## 6. Student-facing suitability

Post-amendment (browser-verified, `04_VALIDATION_RESULTS.md`): PS-01's
related rail gains "Process Modelling and Simulation"; PS-02's gains
"Process Synthesis and Design"; Explore PS-01 shows a "Related fields 1"
group before Faculty/Publications with the neutral note from I96;
compare PS-01↔PS-02 shows each in the other's Related-fields row. The
distinction remains stated wherever the link appears (scope texts
unchanged), so students see *connected but distinct* — precisely the
boundary-semantics the finding required.
