# Evidence and Source Quality Review — Iteration 8

## Structural integrity (verified by recomputation)

- **1,000 claims, 516 sources, 1,301 claim→source links.** Every claim's `source_ids` resolve
  in `sources.json` (0 missing). Every CLM/SRC marker cited in any of the 67 field documents
  resolves in the registries (0 unresolved). Frontmatter `claim_count`/`source_count` match the
  distinct IDs cited in each document (0 mismatches across 67 pages).
- **Audit overlay distribution:** 693 `VERIFIED_WITH_QUALIFICATIONS`, 291 `PARTIALLY_SUPPORTED`,
  9 `UNVERIFIABLE`, 7 `UNSUPPORTED` (total 1,000). No claim is presented as unqualifiedly
  verified; the website renders these statuses verbatim.
- **Verification depth is the key qualification:** 921 of 1,000 claims carry
  `REGISTRY_METADATA_ONLY` depth; only 37 carry `REGISTRY_FULL_TEXT_STATUS` and a handful carry
  abstract/publisher-level depths. In plain terms: for most claims, the existence and metadata
  of the supporting source were checked, but the source's full text was not independently
  re-read to confirm it supports the statement. This was true in Release 1.3, is disclosed in
  the overlay, and is **now also disclosed on the website** (Iteration 8 website change:
  depth shown on field evidence panels and claim pages). Any "verified" reading of this
  collection must be understood with that boundary.
- **The 16 source-less claims are all legitimate gap/assumption/governance records**
  (9× `UNVERIFIABLE` gap records, 7× `UNSUPPORTED` assumption/interpretation records,
  incl. the Higuchi ASSUMPTION row CLM-BI00097, which the overlay itself notes is separately
  sourced by CLM-BI00179/180). None asserts a numerical value without a source; the website
  badges them UNSUPPORTED/UNVERIFIABLE rather than hiding them.
- **DOIs:** of 516 sources, 375 `REAL_DOI`, 136 `DOI_NOT_AVAILABLE`, 5 `DOI_NOT_VERIFIED`.
  No DOI was fabricated; placeholders are retained in data and never displayed as identifiers
  (website DOI badge renders the status honestly).
- **Wrong-marker defect found and fixed:** FLD-EN-04 cited CLM-EN00016 (IRENA bioenergy
  generation statistics; registry target FLD-EN-03) five times for PCM statements. This is
  exactly the failure mode the brief warns about (title-similarity ≠ support). The registry
  statement comparison made it unambiguous. Corrected in 1.4 (markers removed or replaced with
  CLM-EN00024, whose statement matches salt-PCM challenges). A full-text-vs-marker audit of all
  1,000 claims was not performed; this defect was found by reading, and similar defects could
  exist undetected at low frequency. Recorded in ISSUE_REGISTER (I8-05) with that caveat.

## Citation-style inconsistency (PS domain)

PS-01/02/04/05/06 cite CLM markers only, with frontmatter `source_count: 0` (PS-04: 1; PS-07:
14 via its literature pathway). Every statement remains traceable — claim → registry →
source_ids — and the website's evidence panels derive sources from the claims, so users are
not disadvantaged. But the documents are internally less transparent than the other domains
(where SRC markers sit next to statements in the source, stripped at render time into the
"References in this document" list). This is a style inconsistency, not an integrity defect;
normalising it would be a large editorial change across six documents. Documented (I8-09),
not corrected in this iteration.

## The removed references and the "42" question

The Iteration-8 brief states that 42 previously unresolved topic→source references were removed
in Release 1.3. The Release 1.3 record (CORR-0021) documents **21** (9 topics + 12 questions,
canonical files). Iteration 8 found the same 21 still present in the per-domain split files —
21 + 21 = 42 reference instances across the release, which reconciles the brief's number with
the record. In Release 1.4 both sets are removed: every taxonomy file now has 0 dangling
references, verified by recomputation. Historical mentions of the six IDs survive only in
provenance contexts (CORRECTION_HISTORY, README, crosswalk notes), never as active references.
No replacement sources were fabricated, per the mandate; the underlying evidence gap (the six
source records never existed in the registry) remains a future retrieval task, now recorded in
REMAINING_LIMITATIONS.md.

## Source-to-claim support

Within the boundary stated above (registry-level verification), spot checks performed during
the full reads found statements matching their claims' scope: quantitative figures carry the
same qualifiers in prose as in the registry (system-specific, review-level, pilot, simulated),
contradictions marked UNCERTAIN in the registry are presented as contradictions in prose
(SE-03 cost figure, PI-08 Haber–Bosch conditions), and `NO_CITABLE_DATA_FOUND` records are
narrowed correctly in most places — the five stale-sentence exceptions are corrected in 1.4.
No claim's evidence status or confidence was upgraded anywhere in this iteration.
