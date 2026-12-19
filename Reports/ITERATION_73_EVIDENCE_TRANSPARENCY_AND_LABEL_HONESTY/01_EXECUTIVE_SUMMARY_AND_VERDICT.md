# 01 — Executive summary and final verdict

## Resolution by finding

| Finding | Status | Evidence |
|---|---|---|
| **FAC-C1** (P1) Faculty labels | **Resolved at presentation/derived layer; canonical-code limitation documented** | Displayed confidence capped by deterministic signal rule (15 of 149 release primaries High→Medium displayed); `DIRECT_PRIMARY` now displayed as "Primary link from matched publication"; empty-primary panel on 26 release-lineage faculty; canonical `confidence`/`evidence_strength` unchanged in release records, exposed in downloads alongside `display_confidence` |
| **SRC-C1** (P1) PS source visibility | **Fully resolved** | Field pages now render "Sources behind this document's cited claims, not named inline": PS-01 ×18, PS-02 ×13, PS-03 ×16, PS-04 ×16, PS-05 ×13, PS-06 ×8 (PS-07 ×2 additional). Derived solely from cited claims' recorded `source_ids`; no citation manufactured |
| **CON-C1** (P2) PI-08 stale pulp text | **Resolved** | §A now states SUB-PI-08-06 covered/closed-gap with CLM-PI00150/51 |
| **CON-C2 + ED-03** (P2/P3) Count rules | **Resolved** | One rule stated everywhere (distinct CLM/SRC in whole document); wrong-rule sentences corrected in FLD-PI-03/PI-08/TF-05/EM-02 notes + MA-07 footer (+ completed its claim list); genuine error FLD-EN-04 fm 7→6. Post-edit recount: **67/67 fields reconcile** |
| **DEN-C1** (P2) Cement denominators | **Resolved** | PI-08 §B.4 now states denominators/scopes differ and must not be averaged |
| **EVD-C2** (P2) Confidence semantics | **Resolved (text layer)** | Methodology claim-confidence row, faculty-tiers section, faculty-page limitation, About bullet, and shared badge hints now separate confidence from evidence status/depth/tier; no claim records edited |

**TOP-C1 / EDU-C1** untouched by design (Iterations 74–75).

## Final assessment

- **Evidence labels now accurately reflect supporting evidence at every student-facing surface checked** (researcher pages, field researcher tables, researcher index filter, publication context lines, downloads). Canonical codes retain their documented derivation semantics (`STATUS_SEMANTICS` Stages 8+10, `DATA_DICTIONARY.md` updated) — see limitation below.
- **PS sources visible and usable:** union-labelled references panel; per-claim source links already existed in the evidence-status details and remain unchanged.
- **Counts/denominators consistent:** single counting rule everywhere in release docs; 67/67 recount clean; cement percentages denominator-glossed.
- **Validation:** builder gate passes (125 release files verified after manifest amendment); `validate_website` 0 errors on rebuilt dist (3,005 pages built); phase1/phase2 0 errors; freeze verifier PASS; faculty-topic validator PASS; regression PASS; builder output deterministic across reruns (identical hashes).
- **Remaining systemic issues:** (1) canonical `DIRECT_PRIMARY`/recorded-confidence codes still carry derivation-based meanings — student honesty now comes from labels + derived display values; a future governed canonical recalibration would need an owner decision on tier↔strength semantics. (2) Frozen Phase-3 copies under `Global_Research_Taxonomy/` and root `Data/` retain superseded notes (builder does not read them). (3) Search facets still index canonical confidence. (4) One pre-existing `validate_phase3` error (freeze checksum for `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json`, amended in a prior release commit) — untouched, unrelated.
- **Ready for Iteration 74: yes.** Count/confidence conventions I74 depends on are now standardised and documented.
