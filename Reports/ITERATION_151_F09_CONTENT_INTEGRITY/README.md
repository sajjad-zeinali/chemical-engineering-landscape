# Iteration 151 — F-09 Stage 1: Consolidation Readiness and Content Integrity

**Status:** **VERIFICATION COMPLETE — no page, route, redirect or content changed.** Of the 183 proposed Consolidate pages: **181 Ready, 1 Ready with noted exception (`SUB-PI-04-05`), 1 requiring a preservation decision (`SUB-TF-01-05`, non-blocking gloss placement)**. No classification reconsideration is proposed. Route-migration (Stage 2) not started.
**Baseline:** `HEAD = b5ae9a1`; I137–I150 preserved. Reference design: `Reports/ITERATION_150_F09_MIGRATION_DESIGN/README.md`.

## Method (independent of I150 aggregates)

For every subfield (301; focus 232 zero-claim), recomputed from current built output and canonical sources: parent field from `fields.json`; rendered scope on the built subfield page vs builder-stored scope (`subfield_scopes.json`) vs parent field page Section C (all 67 built field pages) and vs the canonical field-document §C line (`Global_Research_Taxonomy/fields/`); destination-anchor presence on the parent; extra editorial headings on the subfield page; parent-context rail links vs parent page hrefs; scope-panel gloss triggers; and (for the sensitivity set) every cited claim's existence, target, presence on the parent page, and absence as direct evidence on the subfield page. Classification sets were recomputed under the I150 v2 rules and matched to the I150 report IDs exactly before verification.

## Part A — Verification of all 183 Consolidate mappings

- **Parent fields:** exact for all 183 (fields.json mapping recomputed; §C anchor `c-subfields-and-research-topics` present on all 67 parent pages — 67/67 built field pages checked).
- **Scope equivalence:** 176/183 rendered scopes occur verbatim (whitespace-normalized) in the parent's built §C section. The remaining 7 (`SUB-EN-06-01, SUB-PS-01-02, SUB-RE-05-04, SUB-TF-01-03, SUB-TF-02-01, SUB-TF-05-02, SUB-TF-05-03`) fail only the strict built-text substring test because of field-document rendering transforms — F10 linkification inserting topic/claim links inside the phrase, KaTeX math splitting (`SUB-TF-02-01` `$Nu(Re,Pr)$`), hyphen/token normalization, or duplicate-phrase removal. For each, the canonical §C source line was inspected and contains the scope content (in two cases interleaved with a `(TOP-…)` parenthetical that the builder strips). Verdict for all 7: **content preserved on parent; rendering artifact only** (table column marks this).
- **Unique editorial content:** none in the cohort. Heading scan of all 232 zero-claim pages finds exactly one non-generic heading — the hand-authored special panel on Retain page `SUB-PS-01-04` (not in this cohort). Every Consolidate page otherwise consists of name/ID, scope panel, generic "No direct claims" panel, parent-field rail, sibling list and shortlist toggle.
- **Generic deltas that apply to all 183 (known, non-blocking):** (1) the "No direct claims for this subfield" honesty panel has no per-subfield counterpart on the parent (absence becomes implicit — §C rows carry no claim-status claim for the subfield); (2) the rail's four publication links are not linked directly from the parent page on 214/232 zero-claim pages (publications remain reachable via field faculty pages; rail is parent context, not subfield evidence); (3) the rail's `questions/?field=<FLD>/` link carries a pre-existing trailing-slash quirk (parent records-map link omits it) — observed, not introduced by this design, and moot after consolidation since the parent page's own Explorer link is correct. No other rail link is subfield-specific: rail records are parent-registered topics/methods/technologies/faculty, all represented on the parent page or its field document.
- **Glosses:** only two zero-claim pages render gloss triggers inside the scope panel: `SUB-TF-01-05` (Consolidate; below) and Retain `SUB-PS-02-02` (protected, unaffected).

| Subfield | Parent | Scope equivalence | Anchor | Unique content beyond parent | Readiness |
|---|---|---|---|---|---|
| `SUB-BI-01-01` | `FLD-BI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-01-02` | `FLD-BI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-01-03` | `FLD-BI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-01-04` | `FLD-BI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-02-01` | `FLD-BI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-02-02` | `FLD-BI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-02-03` | `FLD-BI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-02-04` | `FLD-BI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-03-01` | `FLD-BI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-03-02` | `FLD-BI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-03-03` | `FLD-BI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-03-04` | `FLD-BI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-04-01` | `FLD-BI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-04-02` | `FLD-BI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-04-03` | `FLD-BI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-04-04` | `FLD-BI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-05-01` | `FLD-BI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-05-02` | `FLD-BI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-05-03` | `FLD-BI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-05-04` | `FLD-BI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-05-05` | `FLD-BI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-06-01` | `FLD-BI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-06-02` | `FLD-BI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-06-03` | `FLD-BI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-06-04` | `FLD-BI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-06-05` | `FLD-BI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-07-01` | `FLD-BI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-07-02` | `FLD-BI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-07-03` | `FLD-BI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-07-04` | `FLD-BI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-BI-07-05` | `FLD-BI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-01-02` | `FLD-EM-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-01-04` | `FLD-EM-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-01-05` | `FLD-EM-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-02-01` | `FLD-EM-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-02-04` | `FLD-EM-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-05-02` | `FLD-EM-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EM-05-04` | `FLD-EM-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-01-01` | `FLD-EN-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-01-02` | `FLD-EN-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-01-03` | `FLD-EN-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-01-04` | `FLD-EN-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-01-05` | `FLD-EN-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-02-01` | `FLD-EN-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-02-02` | `FLD-EN-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-02-03` | `FLD-EN-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-02-04` | `FLD-EN-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-02-05` | `FLD-EN-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-03-01` | `FLD-EN-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-03-02` | `FLD-EN-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-03-03` | `FLD-EN-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-03-04` | `FLD-EN-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-04-01` | `FLD-EN-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-04-02` | `FLD-EN-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-05-01` | `FLD-EN-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-05-02` | `FLD-EN-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-05-03` | `FLD-EN-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-06-01` | `FLD-EN-06` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-06-04` | `FLD-EN-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-07-03` | `FLD-EN-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-07-04` | `FLD-EN-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-07-05` | `FLD-EN-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-08-03` | `FLD-EN-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-08-04` | `FLD-EN-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-09-02` | `FLD-EN-09` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-EN-09-03` | `FLD-EN-09` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-01-01` | `FLD-PI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-01-02` | `FLD-PI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-01-04` | `FLD-PI-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-02-01` | `FLD-PI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-02-02` | `FLD-PI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-02-03` | `FLD-PI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-02-04` | `FLD-PI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-02-05` | `FLD-PI-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-03-02` | `FLD-PI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-03-03` | `FLD-PI-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-04-01` | `FLD-PI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-04-02` | `FLD-PI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-04-03` | `FLD-PI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-04-04` | `FLD-PI-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-04-05` | `FLD-PI-04` | Verified — verbatim in §C | Present | Cites CLM-PI00116 targeting FLD-PI-07 (linked from parent §C row) | Ready with note |
| `SUB-PI-05-01` | `FLD-PI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-05-02` | `FLD-PI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-05-03` | `FLD-PI-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-06-01` | `FLD-PI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-06-02` | `FLD-PI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-06-03` | `FLD-PI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-06-04` | `FLD-PI-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-07-01` | `FLD-PI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-07-02` | `FLD-PI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-07-03` | `FLD-PI-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-08-01` | `FLD-PI-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PI-08-02` | `FLD-PI-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-01-01` | `FLD-PS-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-01-02` | `FLD-PS-01` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-02-01` | `FLD-PS-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-02-03` | `FLD-PS-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-02-04` | `FLD-PS-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-03-04` | `FLD-PS-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-03-05` | `FLD-PS-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-04-02` | `FLD-PS-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-04-03` | `FLD-PS-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-05-01` | `FLD-PS-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-05-03` | `FLD-PS-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-05-04` | `FLD-PS-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-06-01` | `FLD-PS-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-06-02` | `FLD-PS-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-PS-07-03` | `FLD-PS-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-01-01` | `FLD-RE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-01-02` | `FLD-RE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-01-03` | `FLD-RE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-01-05` | `FLD-RE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-02-01` | `FLD-RE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-02-02` | `FLD-RE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-02-03` | `FLD-RE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-02-04` | `FLD-RE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-03-01` | `FLD-RE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-03-02` | `FLD-RE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-03-03` | `FLD-RE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-04-01` | `FLD-RE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-04-02` | `FLD-RE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-04-03` | `FLD-RE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-05-01` | `FLD-RE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-05-02` | `FLD-RE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-05-03` | `FLD-RE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-05-04` | `FLD-RE-05` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-06-01` | `FLD-RE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-06-04` | `FLD-RE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-07-01` | `FLD-RE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-07-02` | `FLD-RE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-RE-07-03` | `FLD-RE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-01-01` | `FLD-SE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-01-03` | `FLD-SE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-01-04` | `FLD-SE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-01-05` | `FLD-SE-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-02-01` | `FLD-SE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-02-02` | `FLD-SE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-02-03` | `FLD-SE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-02-04` | `FLD-SE-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-03-01` | `FLD-SE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-03-02` | `FLD-SE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-03-03` | `FLD-SE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-03-04` | `FLD-SE-03` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-04-01` | `FLD-SE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-04-02` | `FLD-SE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-04-03` | `FLD-SE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-04-04` | `FLD-SE-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-05-01` | `FLD-SE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-05-02` | `FLD-SE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-05-03` | `FLD-SE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-05-05` | `FLD-SE-05` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-06-01` | `FLD-SE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-06-02` | `FLD-SE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-06-03` | `FLD-SE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-06-04` | `FLD-SE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-06-05` | `FLD-SE-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-07-01` | `FLD-SE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-07-02` | `FLD-SE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-07-03` | `FLD-SE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-07-04` | `FLD-SE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-07-05` | `FLD-SE-07` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-08-01` | `FLD-SE-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-08-02` | `FLD-SE-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-08-03` | `FLD-SE-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-08-04` | `FLD-SE-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-08-05` | `FLD-SE-08` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-09-01` | `FLD-SE-09` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-09-02` | `FLD-SE-09` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-SE-09-03` | `FLD-SE-09` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-01-01` | `FLD-TF-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-01-02` | `FLD-TF-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-01-04` | `FLD-TF-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-01-05` | `FLD-TF-01` | Verified — verbatim in §C | Present | DEM scope gloss at mention (parent: gloss elsewhere on page, not at §C mention) | Preservation decision (gloss placement) |
| `SUB-TF-01-07` | `FLD-TF-01` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-02-01` | `FLD-TF-02` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-02-02` | `FLD-TF-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-02-03` | `FLD-TF-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-02-04` | `FLD-TF-02` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-04-01` | `FLD-TF-04` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-05-02` | `FLD-TF-05` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-05-03` | `FLD-TF-05` | Verified — md §C line (dist rendering transform) | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-06-03` | `FLD-TF-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |
| `SUB-TF-06-05` | `FLD-TF-06` | Verified — verbatim in §C | Present | None beyond generic panels/rail | Ready |

## Part B — The 61 sensitivity cases

Exact I150-definition set (5–9-word scopes with ≥1 `CLM-` token in the §C line, Retain excluded) recomputed: **61 pages**. For every cited claim (123 token occurrences): claim exists; **122 target the parent field and are linked from the parent page; none is linked as direct evidence on the subfield page** (zero-claim template renders no claims section; scope brackets are stripped by the builder). **One exception:** `SUB-PI-04-05` cites `CLM-PI00116`, which targets `FLD-PI-07`, not its parent `FLD-PI-04` — the claim is nonetheless linked from FLD-PI-04's §C row on the parent page, so access is preserved; classification unchanged (Ready with note, table above). No sensitivity page contains additional unique material (heading/gloss/rail scans above; the sole gloss case is `SUB-TF-01-05`, which is in this sensitivity set — its cited claims behave as described, and its only delta is gloss placement, Part D).

## Part C — Protected groups

- **Retain (8):** all built pages present and unchanged; `SUB-PS-01-04` special panel verified present in browser. `SUB-PS-02-02`'s scope is builder-truncated at 260 chars on its own page — parent §C contains the fuller line; no action (protected page untouched).
- **Uncertain (29) and Retire candidates (12):** all built pages present and independently accessible; no route, index or sitemap entry changed (sitemap still 301 subfield URLs; search shard still 301 records; dist subfield pages 301/301).
- **No current route or reference changed:** this iteration made zero source/content edits (build output regenerated only); navigation integrity passes with the identical link census as I145–I150 (132,120 links).

## Part D — Migration readiness

- **Ready for consolidation (181):** every table row marked "Ready" above — scope verified on parent (verbatim or source-line-confirmed), anchor present, no unique content beyond the generic deltas listed in Part A.
- **Ready with noted exception (1):** `SUB-PI-04-05` — cross-field claim target (`CLM-PI00116` → FLD-PI-07), linked from parent §C; no preservation work needed, noted for Stage-2 link retargeting awareness.
- **Preservation decision required before Stage 2 (1, non-blocking for the other 182):** `SUB-TF-01-05` — its scope renders "DEM" as an inline gloss button (MTH-003) on the subfield page; on the parent page the same DEM gloss exists elsewhere on the page but **not attached at the §C mention**. No content leaves the collection; the decision is whether Stage 2 should restore an inline gloss at that §C mention or accept the placement difference. Not silently fixed here, per scope restrictions.
- **Classification reconsideration:** none proposed. All 183 scopes, anchors and uniqueness checks support the I150 v2 Consolidate assignment; the two noted pages remain Consolidate for the reasons given.
- **Blockers before route redirects (Stage 2):** (1) owner decisions carried from I150 — D2 redirect target, D3 search exclusion vs retarget, D4 compare/shortlist warn-and-prune acceptance, D5 F10 link remapping vs plain text — plus the `SUB-TF-01-05` gloss decision above; (2) no content blockers: every Consolidate scope is verified present on its parent, so Stage 2's link retargeting (records map, F10 route map, sibling lists) has a confirmed destination for all 195 migrated URLs (183 Consolidate + 12 Retire share the same §C destination mechanic; Retire scopes were verified null-equivalent in I150 and their §C rows likewise remain on parents).

## Validation performed

| Check | Result |
| --- | --- |
| Per-page verification (scripted, all 183 + protected cohorts) | Scope equivalence, anchors (67/67 fields), heading/rail/gloss scans complete; exceptions itemized above |
| Production build | **PASS** — 3,022 pages |
| Navigation integrity | **PASS** — 132,120 links, 0 broken; 3,019 search records, 0 broken |
| Regression suite | **PASS** — 27/27 |
| Browser (desktop + 390px, local built site) | `SUB-TF-01-05` scope gloss present at mention; `FLD-TF-01` §C anchor present with scope text (DEM unglossed at mention, gloss elsewhere on page); Retain `SUB-PS-01-04` special panel present; `FLD-BI-02` anchor present, no overflow; mobile `SUB-BI-02-03` loads with no-direct panel, no overflow (375px). **0 console errors** on visited pages |

## Remaining risks and dependencies

- Stage 2 must land redirects and link retargeting in the same release as page removal (I150 sequencing); verified content equivalence removes the content risk, leaving only the I150-listed route/index/shortlist decisions.
- Parent §C rows are canonical content: future field-document amendments must not delete the descriptive cells of migrated subfields (several rendered scopes are fragments of richer rows — the row, not the fragment, is the preserved content).
- The generic deltas (no-direct-claims panel, rail publication links, exact-name landing) are presentation losses inherent to consolidation, quantified above; if the owner wants any of them mitigated (e.g. a §C footnote), that is a Stage-2 content decision — none was made here.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); 26 tracked modifications (all pre-existing; zero source files edited by this iteration — build output under `Site/dist` is generated and untracked/ignored as before).
- Untracked addition: this report only (366 → 367 `git status --porcelain -uall` lines expected). Temporary audit scripts and the local validation server (PID-tracked, verified stopped) were removed.

**Stop condition:** Stage-1 verification complete. Await explicit approval before starting the route-migration stage; no redirects or retirements implemented.
