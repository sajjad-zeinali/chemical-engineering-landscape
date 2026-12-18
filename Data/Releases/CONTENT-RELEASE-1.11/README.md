# CONTENT-RELEASE-1.11 — Synchronisation and Adjudication Release (Iteration 34 Findings)

**Previous release:** `CONTENT-RELEASE-1.10` (left immutable)
**Baseline:** `PHASE3-FREEZE-2026-12-12` (unchanged)
**Integration:** Iteration 35, 2026-12-18 (Iteration 35 transfer record)

## Applied corrections

- **CORR-0046 — TEC-007/TEC-008 vocabulary sync (AUD34-01).** The `educational`
  blocks in `config/vocabularies.json` are synced clause-for-clause to the corrected
  EDUCATIONAL-LAYER-1.2 texts: TEC-007 part-load behaviour now distinguishes stack
  level (voltage efficiency typically improves at part load) from system level
  (balance-of-plant loads); TEC-008 voltage now reads operating ~0.6–0.8 V under
  load vs open-circuit ~0.9–1.0 V. No conflicting active definitions remain.
- **CORR-0047 — QST-EN-39 split sync (AUD34-02).** `taxonomy/topics_EN.json` now
  carries the canonical question (DOE ultimate onboard **system** target 6.5 wt.%
  usable, delivery −40/85 °C, SRC-EN0064+SRC-EN0049), identical to `questions.json`.
- **CORR-0048 — Method definitions completed (AUD34-03).** MTH-052 (flowsheet
  decomposition/tearing), MTH-054 (MINLP outer approximation / generalised Benders)
  and MTH-056 (composite/total site profiles) replace limitation/provenance
  fragments with complete definitions grounded in their field-document rows and
  claims (CLM-PS00004/22, CLM-PS00040/54, CLM-PS00070).
- **CORR-0049 — Meta-language remnants (AUD34-04).** Four remaining working-paper
  narration instances rewritten in finished landscape voice in FLD-BI-01, FLD-BI-02,
  FLD-BI-04 (frontmatter), FLD-MA-05 (body + frontmatter) and FLD-MA-07 (body +
  frontmatter), with no change to any evidence statement.
- **CORR-0050 — PUB-0132 attribution adjudication (AUD34-05).** Crossref/Wiley
  metadata (Chemie Ingenieur Technik 97(4):344–354, single author Roderich Wallrath)
  contradicts the recorded SUT-030 (Ehsan Vafa) attribution, which rests only on a
  Phase-2 profile assertion. Following the PUB-0113 precedent, PUB-0132 is retained
  as a verified bibliographic record with attribution UNVERIFIED_ATTRIBUTION
  (faculty_id null, legacy SUT-030) in both publication layers and publication
  links; no field link cited PUB-0132, so no tier mapping changes. PUB-0133
  (Crossref authors Gibson/Liu/Harris/McAuley, likewise excluding SUT-030) adjudicated
  identically on the same evidence pattern. SUT-030 publication_count 2 → 0;
  institution SUT publications 54 → 52.
- **CORR-0051 — FLD-PS-04 edges registered (AUD34-06).** Two `related_to` edges
  (FLD-PS-04 → FLD-EN-02, FLD-EN-03) registered from the field document's
  cross-reference row with CLM-PS00055 evidence; doc row relabelled to match.
- **CORR-0052 — FLD-EN-06 → APP-005 removed (AUD34-07).** The serves_application
  edge had no supporting claim and its own document rationale records a different
  domain with no dedicated APP ID; registry edge and doc row removed.

Relations: 874 → 875. No educational-layer successor was required (Layer 1.2 texts
were already correct; synchronisation ran layer → vocabularies). Historical
releases, the Phase3 freeze and EDUCATIONAL-LAYER-1.1/1.2 are unchanged.

See `VERSION.json`, `CORRECTION_HISTORY.jsonl` (CORR-0046…0052),
`RELEASE_MANIFEST.json`, `MANIFEST_SELF_SHA256.txt`, and the Iteration 35 report directory.
