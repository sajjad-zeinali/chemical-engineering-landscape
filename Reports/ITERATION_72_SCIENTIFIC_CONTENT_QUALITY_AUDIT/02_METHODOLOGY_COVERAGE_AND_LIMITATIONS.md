# 02 — Methodology, coverage, and limitations

## Architecture established first

Student-facing content resolves to five layers: (1) canonical taxonomy `Data/taxonomy/*` (9 domains, 67 fields, 248 topics, 406 questions); (2) field documents `Site/src/content/fields/*.md` (67, sections A–I, claim-linked); (3) claim/source registry `Site/src/data/claims.json` (1,001 claims) + `Data/registry/sources.json` (516 sources); (4) vocabulary + educational layer (`Site/src/data/vocab.json`, `educational-layer-1.2.json`: 28 promoted + 16 fragment entries; 22 guides); (5) faculty/publications (101 faculty, 219 publications, 5 governed topic mappings) and trends (22 signals). Prior audits (INDEPENDENT_CONTENT_AUDIT, POST_CORRECTION_AUDIT_5_2, Iterations 66–71) were reused only where re-verified against current files.

## Full-corpus automated checks (all records)

- Field frontmatter `claim_count`/`source_count` vs distinct IDs cited in each document: **66/67 match** (FLD-EN-04 off by one claim).
- Every CLM cited in field docs resolves in `claims.json` (0 dangling); 12 claims never cited in any field doc.
- Topic↔question referential integrity: 0 topics without questions; 0 questions pointing to unknown topics; 406/406 distinct question IDs.
- Topic description lengths (248 distinct; `topics.json` duplicates domain files identically — verified content-identical, no student-facing duplication: Site topics = 248).
- Vocabulary coverage: definitions ≥10 words (methods 39/56), educational payloads (34/56 methods, 14/14 technologies, 0/10 processes, 0/9 applications), scope-phrase-only set enumerated.
- Educational layer: promoted vs fragment field completeness (all 16 fragments have empty `core_definition`/`operating_principle`).
- Faculty integrity: publication counts match `publications.json` exactly (0 mismatches); all 168 primary links' rationale/strength/confidence tallied.
- Claim-type/confidence/source linkage tallies; source registry DOI/URL/year completeness; `field_status.json` vs md frontmatter (0 mismatches; 63 COMPLETE / 4 PARTIAL).

## Representative deep reviews (not full-corpus)

- **Field documents read in full:** FLD-TF-06, FLD-PI-08, FLD-MA-07, FLD-EM-01; FLD-TF-01, FLD-PS-01, FLD-BI-06 read substantially (frontmatter + §§A–B + structure). Coverage_notes and section scaffolds compared across all 67 programmatically.
- **Claims spot-verified for scientific plausibility/units:** EN-02 hydrogen targets (DOE 5.5/6.5 wt%, −40/85 °C; MgH₂ 7.6 wt% theoretical — consistent with cited DOE/IRENA sources), RE-03 (Fujishima–Honda ~415 nm / 3.0 eV rutile edge — correct), BI-06 viability ranges (scoped to tested conditions), PI-08 cement/ammonia figures (denominator issue logged, values trace to cited guidebooks).
- **Guides read:** C-1, WE-1 in full; remaining 20 inventoried (titles, lengths, related IDs).
- **Educational entries read:** LBM (MTH-004, promoted) and MPC (MTH-053, fragment) in full JSON; vocab educational payloads for MTH-001/002/003/021/026/034 sampled.
- **Trends:** all 22 records tallied; TRD-0005/TRD-0008 read in full.
- **Questions:** status tallies + random samples both statuses (well-formedness only; OPEN/PARTLY adjudication records not re-litigated).

## Explicit limitations — claims this audit does NOT make

1. **Not claim-by-claim verified.** 1,001 claims were tallied and sampled (~40 read closely), not individually re-derived from source full texts. Downloading/collecting full texts was out of scope and unauthorized. "P0 = 0" therefore means *no false statement found in the audited sample*, not corpus-wide certification.
2. **Deep field reading covers 4–7 of 67 documents.** Systemic conclusions (boilerplate, stale text, candidate-MTH language) rest on corpus-wide text searches + samples; per-field scientific verdicts for unread fields (e.g. SE-01…09 foundations prose) are not asserted.
3. **External verification was minimal by design:** only well-established constants/targets (DOE storage targets, TiO₂ band edge, MgH₂ capacity) were cross-checked from domain knowledge; no new literature was collected. Findings requiring primary-source adjudication are routed to future iterations, not resolved here.
4. **Website rendering** was assessed from Astro source + data payloads, not live browser QA (Iteration 72 excludes design/code audit).
5. OPEN vs PARTLY_ADDRESSED question statuses were not independently re-adjudicated; only form and internal consistency were checked.
