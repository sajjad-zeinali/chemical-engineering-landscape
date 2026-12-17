# Taxonomy and Relationship Findings — Iteration 8

All counts below were recomputed from Release 1.4 files in this iteration (scripts retained in
this directory as `_work_*.py`).

## Counts (all verified)

9 domains · 67 fields · 301 indicative subfields · 248 topics · 406 questions · 56 methods ·
14 technologies · 10 processes · 9 applications · 22 trends · 1,000 claims · 516 sources ·
101 faculty · 219 publications · 488 faculty–field links · 234 publication links ·
585 relations · 1,301 claim–source links. These match `AUDIT_OVERLAY.authoritative_counts`
and the site `meta.json` counts exactly.

## Integrity results

- **Topics → fields:** 0 invalid `field_id` (248/248 resolve). **Questions → topics:** 0 invalid
  (406/406 resolve). **Topics/questions → sources:** 0 dangling in canonical files (Release 1.3)
  and, after CORR-0022, 0 dangling in every per-domain split file as well (verified by
  recomputation over `taxonomy/topics_*.json`).
- **Claims → sources:** 0 missing (1,301 links). **Field-document markers:** every CLM/SRC/MTH/
  TEC/PRC/APP/TOP/QST identifier cited in any of the 67 documents resolves (0 missing in each
  class — this includes MA-domain "proposed TOP IDs," which do exist in the canonical taxonomy).
- **Relations:** all 585 edges resolve against the complete entity set (fields, topics,
  questions, claims, sources, faculty, trends, plus vocabulary MTH/TEC/PRC/APP). No dangling
  endpoints.
- **Faculty mapping presentation:** the site correctly derives publication counts *through*
  researchers (field page: "publication links derived through those researchers (not a direct
  field–publication relationship)"), tiers PRIMARY 150 / SECONDARY 214 / OCCASIONAL 124 are
  displayed with attribution/confidence qualifiers, and no publication-level field
  classification is claimed anywhere. Authorship overlay: 144 verified, 40 partial,
  20 placeholder-DOI-confirmed, 7 ambiguous, 5 unverifiable, 3 identity-unverified (of 219).

## Findings

1. **Split-file/canonical divergence (corrected in 1.4).** Release 1.3's CORR-0021 cleaned the
   canonical `topics.json`/`questions.json` but not the per-domain splits, leaving the same 21
   dangling references in `topics_BI.json` (TOP-BI-06, TOP-BI-27, QST-BI-11/44/45),
   `topics_MA.json` (TOP-MA-01/02/03/05/29, QST-MA-01/02/03/05/09/10/57), `topics_PI.json`
   (TOP-PI-31, QST-PI-034) and `topics_RE.json` (TOP-RE-08, QST-RE-15). The website was never
   affected (it derives from canonical files), but the release was internally inconsistent and
   would have poisoned any consumer of the splits. Fixed by CORR-0022; the brief's "42
   references" reconciles as 21 canonical + 21 split instances.
2. **Vocabulary incompleteness (documented, open).** Methods discussed centrally in EM-02
   (MD, MC/GCMC, DFT, COSMO-RS/SAFT), EM-03 (microscopy, soft lithography), EM-04 (mechanical/
   electrical characterisation, FEA) and EM-06 (Bayesian optimisation) have no MTH entries;
   the pages state this rather than inventing IDs. Definitions remain absent for all existing
   vocabulary entries (IS-008). No incorrect associations result — the gap is missing entries,
   not wrong ones.
3. **Cross-page boundary note (no action).** SE-05 cites modern SWRO specific energy "near
   1.8 kWh/m³" (review-level, best modern plants with energy recovery) while EN-07 cites a
   2.5–4.0 kWh/m³ membrane-step range. These describe different system boundaries and vintages
   and are each qualified in place; a reader comparing them directly could be misled, but
   neither statement is wrong within its stated scope. Recorded here so a future editorial pass
   can add cross-references.
4. **Trend qualifications are displayed.** Overlay trend classification: 5 SUPPORTED,
   12 SUPPORTED_WITH_QUALIFICATIONS, 4 WEAKLY_SUPPORTED, 1 UNSUPPORTED (TRD-0009). Trend pages
   expose the classification; the field-page "trend signals" summaries carry assessments.
   No trend is presented as a measured growth rate.
5. **No taxonomy restructuring was needed or performed.** Topic-to-field assignments, question
   scope, and method/technology associations were spot-checked during the full reads (e.g.,
   PI-02 EOR-damage coupling to PI-04, EN-05 Rule-3 application tagging) and are scientifically
   appropriate. The 42-reference evidence gap behind the six non-existent sources (their
   original retrieval failure) remains a future research task; no sources were fabricated.

**Verdict:** taxonomy and relationship consistency `PASS_WITH_QUALIFICATIONS` — structurally
clean after CORR-0022, with vocabulary completeness the standing qualification.
