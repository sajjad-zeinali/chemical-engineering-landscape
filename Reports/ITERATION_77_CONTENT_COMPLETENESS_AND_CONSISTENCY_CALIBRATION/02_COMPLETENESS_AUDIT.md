# 02 — Completeness-status audit and recalibration register

## Semantics as documented (judged against these, not textbook completeness)
Field COMPLETE = all Phase-1 documentation gates met from retrieved evidence (coverage_notes + publicLabels hint: "fully documented in this collection; does not mean the science is complete"). PARTIAL = core documented, named parts unavailable. Method completeness = definition + educational explanation present (promoted > vocabulary > fragment draft). Trend DOCUMENTED = qualitative synthesis from curated registry, `quantitative_claim: false`.

## Field audit (67 reviewed)
| Group | Finding |
|---|---|
| PARTIAL ×4 (BI-07, EN-08, RE-05, SE-07) | **All remain accurate.** BI-07: nutraceutical review + numeric D/z absent (CLM-BI00147/148). EN-08: waste-share denominator contradiction (ISS-0001 UNRESOLVED) despite new Eurostat series. RE-05: Nu/Sh correlations + flow-regime maps absent (NO_CITABLE). SE-07: no named full-scale plant dataset/cost cases. I74–76 added no evidence — correctly not promoted. |
| COMPLETE sampled deep (PI-01, PI-03, BI-06, EM-06, PI-08, MA-07) | Limits disclosed in notes (PI-01 MEDIUM-qualified LBM claim; PI-03 open debates preserved; EM-06 maturity deliberately unassigned; BI-06 setting-dependence stated). Labels honest. |
| COMPLETE corpus | Frontmatter recount 67/67 (whole-doc distinct rule, I73 standard) after all edits; `field_status.json` 63/4 matches frontmatter (builder-derived, R09 pass). Subfield-direct-claim counts vary by domain registration practice (MA registers at subfield level; most others at field level) — therefore **not** used as a completeness proxy; chips idea from I72 roadmap rejected on this evidence (would mislead). |
| Taxonomy `fields.json` status=BASELINE ×67 | Versioning field, never student-labelled as completeness; Stage-13 semantics now states this explicitly. |

**Recalibration register outcome: 0 status changes.** Fields reviewed 67, corrected 0 (labels accurate). Before/after for the two I77 corrections: `correction_register.csv`.

## Other content types
- **Methods (56):** all have ≥15-word definitions + glosses (I74); 53 have vocabulary educational payloads; 28 promoted edu entries VALIDATED (±caveats TEC-002/008/010 documented). Fragment badges (16) remain honest provenance labels; pages now also show complete vocabulary explanations — badge-vs-completeness tension documented §04, no status invented.
- **Technologies (14):** definitions + educational 14/14 (vocab), promoted 7. Complete for intended role.
- **Topics (248):** no status field; enriched ×247 (I75); TOP-BI-33 zero-source stated in-text; TOP-BI-37 curation topic honestly framed.
- **Processes/Applications (19):** no status field; definitions added I76; APP-009 zero serving relations stated on page.
- **Questions (406):** OPEN 244 / PARTLY_ADDRESSED 162 — statuses not re-adjudicated in I77 (would need claim-level review per question; flagged as residual limit, not silently trusted).
- **Trends (22):** DOCUMENTED ×22; TRD-0017 corrected (split maturity). Others spot-consistent (qualitative, vendor-flagged).
- **Guides (22):** complete worked/comparison/pathway texts; no status labels to calibrate.
