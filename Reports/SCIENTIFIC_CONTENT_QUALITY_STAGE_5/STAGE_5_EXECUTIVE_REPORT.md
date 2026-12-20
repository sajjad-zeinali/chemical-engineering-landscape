# Stage 5 — Independent Post-Remediation Verification: Executive Report

**Verdict: `SCIENTIFIC_QUALITY_ACCEPTABLE_WITH_DOCUMENTED_LIMITATIONS`** (reasoning in
`FINAL_QUALITY_VERDICT.md`). Independent, read-only verification across both repositories;
AI-led, not human/expert review. Structural validators passing is **not** treated as proof
of scientific correctness — every verdict below rests on record inspection.

## Baseline re-established independently
- Internal 1.11: manifest `7c19042e…`, 133/133 verify ✓. Internal 1.12: `409fd521…`,
  133/133 verify, self-checksum ✓. Public 1.12: manifest `57bbc773…`, 125/125 verify;
  **all 125 transferable files hash-equal internal↔public**; 8 internal-only files
  (same names as precedent) absent publicly; `CORRECTION_HISTORY.jsonl` not in public set ✓.
- Public HEAD `608c434…` unchanged; internal HEAD `38a1653…` unchanged; no tracked
  modification in internal repo from this stage (294 untracked = 293 + this report dir).

## All 25 package verdicts (detail in REMEDIATION_EFFECTIVENESS_AUDIT.md)
- **RESOLVED 24:** R-01, R-03, R-04, R-06, R-10, R-14, R-16*, R-17, R-18, R-22, R-23, R-24,
  R-25, R-26, R-27, R-28, R-29, R-30, R-31, R-32*, R-33, R-39, R-43, R-44 (*with recorded nuances)
- **PARTIALLY_RESOLVED 1:** R-02 (see below)
- **NOT_RESOLVED 0 · NOT_VERIFIABLE 0** among the 25.

## P1 challenge (second pass)
- **R-01 SUT-016: RESOLVED.** Attribution risk fully removed (pubs detached, excluded,
  count 0; surname census now **147/147 PRIMARY clean**). Residual: SECONDARY tier rests on
  declared/core signals + PSRC profile sources not re-inspected — defensible per the
  SUT-019 precedent; tier choice recorded as judgement, attribution substance closed.
- **R-02 SUT-010/PUB-0097: PARTIALLY_RESOLVED.** Identity remains unverifiable; the link
  keeps PUB-0097 in `evidence[]` at SECONDARY tier while the publication is excluded from
  counts — risk reduced (demotion + exclusion + explicit notes) but the tier still leans
  on signals rather than a verifiable publication. UNVERIFIED tier would be the stricter
  option; flagged for owner awareness, not a blocker (no count inflation, no false claim).
- No other P1 exists or was reclassified.

## Scientific / evidence findings (fresh checks)
All Stage-3 spot targets verified in-place (EM-02 methods registered with educational
payloads; TEC-002 harmonised; trend labels narrowed; PI-08 related_to; PRC-006 wired;
SEC/GPC claims+sources intact; MA-01/PS-02 counts recompute). The 14 Stage-2 UNVERIFIABLE
claims are **byte-identical in statement and sources** — neither upgraded nor worsened;
they remain evidence-depth limitations, correctly labelled. Relations `evidence[]` gap
persists at exactly 540 empty (composition shifted by +1 retype / −1 PRC-006 edge) —
documented limitation, not a regression. No new evidence-integrity problem introduced.

## Page-count question resolved
3022 (Astro build log) vs 3023 (validator): dist contains **3,023 HTML files incl.
`404.html`**; Astro's page count excludes the 404 page. Legitimate counting distinction
— no discrepancy, no missing/extra route beyond the explained 404.

## Remaining issues by severity
P1: none open (R-01 resolved; R-02 partially). P2: 16 deferred evidence items
(full texts, author lists, years, dedup) + evidence[] schema policy. P3: spelling/
typesetting bundles, TF-03 currency, WE remainder. None invalidates the scoped conclusion
(see FINAL_QUALITY_VERDICT.md). **The five-stage program can be considered complete within
its audited scope**, with the deferred register as the honest carry-forward.
