# 01 — Executive summary

## Overall assessment

The existing content is **scientifically careful and structurally coherent, but educationally uneven**. A student who reads a full field document (sections A–I) gets a genuinely good research-oriented explanation: scope and boundaries, governing equations with assumptions, methods vs topics separated, established vs emerging distinguished, contradictions preserved, and gaps labelled instead of papered over. Deep-read samples (FLD-TF-01, FLD-TF-06, FLD-PI-08, FLD-MA-07, FLD-EM-01) confirm this standard in all nine domains' neighbourhoods.

The weaknesses appear **between** the field documents — at the entry points, indexes, and labels a student touches first:

1. **Topic pages are stubs.** 248 topics (median description 151 chars) function as noun-list indexes, not explanations. The depth exists one click deeper in field docs; a student landing from search sees the thinnest version of the corpus first.
2. **A 16-method cluster is educationally hollow.** MTH-035–MTH-053 (bioprocess analytics, flux analysis, HACCP, thermal processing, MPC…) carry 3–7-word scope phrases as "definitions", no vocabulary explanation, and fragment/absent educational panels — while niche methods (LBM, DNS/LES) have promoted validated entries. One definition (MTH-053) is literally a limitation phrase.
3. **Labels overstate certainty in two places:** faculty–field links derived from publication-*title* keyword matches are labelled `DIRECT_PRIMARY` / High confidence (168 links); and 63/67 fields carry binary `COMPLETE` status whose internal count definitions are described three different ways across field documents.
4. **Provenance is invisible in one domain.** FLD-PS-01…06 cite zero inline sources (`source_count: 0`) despite COMPLETE status and 7–13 underlying sources per field behind claim badges — an inconsistent student-facing evidence standard.

Offsetting strengths are real and should be preserved verbatim: contradiction preservation (Haber–Bosch conditions, graphene barrier-vs-galvanic, solution–diffusion debate), dated-snapshot flagging (1995 US sulfuric-acid figures), vendor-claim attribution in claim wording, trend signals that refuse quantitative claims (`quantitative_claim: false` ×22), and educational guides (C-1, WE-1) written to a textbook standard with dimensional checks.

## Severity counts (audited sample — see §02 for coverage bounds)

| Severity | Count | IDs |
|---|---|---|
| P0 | 0 confirmed | — (sampled; corpus not claim-by-claim verified) |
| P1 | 4 | EDU-C1, FAC-C1, SRC-C1, TOP-C1 |
| P2 | 10 | STD-C1, EDU-C2, TREND-C1, EVD-C2, DEN-C1, DIF-C1, DIF-C2, CLAR-C1, CON-C1, CON-C2 |
| P3 | 6 | ED-01 orphan claims · ED-02 registry hygiene · ED-03 EN-04 count · ED-04 topics.json duplication · ED-05 acronym glosses · ED-06 PRC/APP bare tags |

## What is already strong — preserve, do not rewrite

- Claim architecture: 1,001 claims (738 VERIFIED_FACT, 144 QUANTITATIVE_EXTRACTED, 99 INTERPRETATION, 17 UNCERTAIN, 2 ASSUMPTION, 1 DERIVED); every field-md CLM reference resolves; only 12 orphan claims corpus-wide.
- Evidence honesty: 15 source-less claims are all explicit `NO_CITABLE_DATA_FOUND` / gap records (ISS-0011), not stealth assertions.
- Boundary writing: FLD-EM-01's object-of-study rule, FLD-TF-06's "methods are not topics" — the differentiation model other fields should copy.
- Guides: C-1 (fidelity ladder + LBM category-error warning) and WE-1 (LMTD worked example with checks and failure modes) are exemplary.
- Trends discipline: qualitative synthesis labelled as such; vendor sources flagged `INDUSTRY_CLAIMED`; no invented deployment counts.

## Bottom line for sequencing

Every P1 correction except topic enrichment can be completed **from evidence already in the repository** (claim wording, field-doc passages, existing signals). No new sources, mappings, pages, or taxonomy changes are required for Iteration 73. The roadmap therefore front-loads trust/label fixes, then spends new-writing effort only where passages already exist (topics, thin methods).
