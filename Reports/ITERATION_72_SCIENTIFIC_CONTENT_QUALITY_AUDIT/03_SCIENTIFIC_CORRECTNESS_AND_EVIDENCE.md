# 03 — Scientific correctness and evidence findings

## Headline: no confirmed false science in the audited sample; the risk is label calibration, not fabrication

Claim governance is the corpus's strongest feature. Contradictions are preserved rather than averaged (Haber–Bosch 450 °C/10 MPa vs 350–550 °C/100–450 bar, CLM-PI00130/CLM-PI00152; graphene barrier-vs-galvanic-accelerator, CLM-MA00081; solution–diffusion adequacy, CLM-SE00045; catalysis-GDP scope spread, CLM-RE00064). Dated figures are flagged in place (1995 US H₂SO₄ tonnage, CLM-PI00141, explicitly "not current global data"). Vendor material is attributed in claim wording ("Vendor documentation states…", CLM-PS00016). Quantitative claims sampled (EN-02, RE-03, BI-06, PI-08) carry correct units, denominators mostly stated, and values consistent with their cited sources. **No P0 finding is recorded.** Per §02, this is a sampled conclusion.

### P1 — SRC-C1: PS-domain provenance invisible at student level (evidence transparency)
FLD-PS-01/02/03/05/06 cite **zero** inline SRC in the document (`source_count: 0`); FLD-PS-04 cites one. Underlying claims are properly sourced (7–13 distinct sources each), so this is a *surfacing* failure, not an evidence absence — but a student reading PS fields sees COMPLETE + 0 sources, the opposite transparency standard to TF/SE fields (4–14 inline sources). **Why it matters:** process-design students cannot learn literature habits from pages that hide their literature. **Correction (existing evidence):** surface claim-linked sources inline or in a Sources box on PS field pages (builder change, no new claims); align frontmatter note with the TF-style count definition. **Confidence: high. Needs new sources: no.**

### P1 — FAC-C1: faculty–field confidence overstates keyword inference
All **168 primary faculty–field links** carry rationale *"publication-title match"*, yet `evidence_strength: DIRECT_PRIMARY` on all 168 and confidence High on 139. A title keyword hit is indirect evidence of a research field; labelling it DIRECT/High teaches students to over-trust bibliometric guessing — precisely the failure mode Iterations 67–71 governed against at topic level (only 5 topic links released). ISS-0019/0020 accept the mapping limitations internally, but student-facing labels do not reflect them. Additionally 20/101 faculty have **empty `primary_fields`** (e.g. UT-001: four secondary links, no primary) with no student-visible explanation. **Correction (existing evidence):** relabel strength/confidence to match rationale (title-match ⇒ indirect, capped confidence); render "no primary field assigned — see secondary/occasional links" note. **No new mappings.** **Confidence: high.**

### P2 — EVD-C2: confidence semantics on weak-source claims
~23 sampled HIGH-confidence VERIFIED_FACT claims rest solely on snippet/vendor/partial-metadata sources (e.g. CLM-RE00002/03/09–11 on `VERIFIED_CONTENT_SNIPPET` lecture companions; CLM-PS00014/16/66 on `VERIFIED_VENDOR_CLAIM`; CLM-PI00088/89/98 on a vendor page). Claim *wording* usually attributes correctly, mitigating harm, but `confidence: HIGH` conflates "faithfully extracted" with "strongly evidenced". **Correction:** split or rename confidence semantics in the legend (extraction fidelity vs evidence strength) — documentation-level, existing data. **Confidence: medium-high.**

### P2 — DEN-C1: cement CO₂ denominators unreconciled in place
FLD-PI-08 §B.4 places "1.50 ± 0.12 Gt (~4% of fossil-fuel emissions)" (CLM-PI00136) beside "cement represents roughly 8% of global CO₂ emissions" (CLM-PI00137) without naming the differing denominators (fossil-only vs all-GHG/CO₂, year/boundary). Both figures trace to cited sources; the *juxtaposition* misleads. **Correction (existing evidence):** one-line denominator gloss per figure. **Confidence: high.**

### P3 — evidence hygiene (grouped)
- 12 orphan claims never cited in field docs (CLM-BI00018/19, CLM-BI00193–200, CLM-EN00103, CLM-PS00053): either cite or retire to a visible register; currently unreachable dead records.
- 7 registry sources lack `year` (RE textbooks/lecture companions); `verification_status` uses ~60 distinct strings — normalise vocabulary prospectively (no retroactive rewriting needed).
- 15 source-less claims are all legitimate gap records (ISS-0011) — **no action**; recorded here to close the dimension.
- FLD-EN-04 frontmatter `claim_count: 7` vs 6 distinct CLM cited — off-by-one.

## What requires stronger evidence before any strengthening (do not "fix" by writing)

Accepted-exception quantitative gaps: FLD-BI-07 (nutraceutical/D-z-F0 values, ISS-0030), FLD-RE-05 (ISS-0028), FLD-SE-07 (ISS-0029), FLD-EN-08 waste denominators (ISS-0001, UNRESOLVED), FLD-SE-05 pore-regime scope (ISS-0006, UNRESOLVED), FLD-SE-08 power-number definitions (ISS-0005, UNRESOLVED). Each is currently handled correctly (uncertainty stated, numbers withheld). Any future completion needs targeted primary literature, not paraphrase of neighbouring fields.
