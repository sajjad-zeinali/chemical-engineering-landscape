# 04 — Canonical Data Reconciliation (Stage C)

**Date:** 2026-12-12 · **Source:** `Data/Releases/CONTENT-RELEASE-1.2/` only
**Artifact:** `03_DATA_RECONCILIATION.csv` (59 metrics, recomputation method and result for each).

Every figure below was recomputed from canonical release records by `_working/reconcile.py`. No previous report number, website hard-coded value or obsolete count was reused. Expected baselines in the brief matched the recomputed values except where explicitly noted.

## 1. Taxonomy

| Metric | Expected | Recomputed |
|---|---|---|
| Domains | 9 | 9 |
| Fields | 67 | 67 |
| Indicative subfields | 301 | 301 |
| Field documents | 67 | 67 |
| Field status COMPLETE / PARTIAL | — / 4 | 63 / 4 (`FLD-RE-05`, `FLD-SE-07` remain PARTIAL) |
| Methods / Technologies | — | 56 / 14 |

## 2. Faculty, publications and mappings

| Metric | Expected | Recomputed |
|---|---|---|
| Unique faculty | 101 | 101 |
| Publications | 219 | 219 |
| Publication links | 234 | 234 |
| Faculty–field mappings | 488 | 488 |
| PRIMARY / SECONDARY / OCCASIONAL | 150 / 214 / 124 | 150 / 214 / 124 |
| Fields with ≥1 PRIMARY | 47 | 47 |
| Fields with any-tier mapping | 63 | 63 |
| Fields with PRIMARY or SECONDARY | 60 | 60 |
| Fields without any mapping | 4 | 4 (`FLD-EM-05`, `FLD-PI-06`, `FLD-RE-07`, `FLD-SE-07`) |
| Fields without PRIMARY/SECONDARY | 7 | 7 (the four above plus `FLD-BI-02`, `FLD-BI-03`, `FLD-BI-07`) |
| Links with `attribution_status` | — | 79: 51 VERIFIED, 17 QUALIFIED, 10 UNVERIFIED, 1 INSUFFICIENT_EVIDENCE |
| Mapping confidence | — | High 80, Medium 284, Low 124 |
| Excluded unverified attribution | 1 | 1 (`PUB-0113` / `SUT-019`) |

The 68 Medium-confidence PRIMARY mappings retained in Stage 5.1 are present in the release and are displayed with a distinct yellow "Medium confidence" badge plus their audit note and evidence basis; they are not displayed as equivalent to High confidence.

## 3. Publications: authorship and DOI statuses

Authorship (all 219 records retain `authorship_status`):

| Status | Count |
|---|---|
| AUTHORSHIP_VERIFIED | 144 |
| AUTHORSHIP_PARTIALLY_VERIFIED | 40 |
| PLACEHOLDER_DOI_CONFIRMED | 20 |
| AUTHORSHIP_AMBIGUOUS | 7 |
| AUTHORSHIP_UNVERIFIABLE | 5 |
| PUBLICATION_IDENTITY_UNVERIFIED | 3 |

184 records have an author string; 35 have none. Verified here means CrossRef name-token overlap, **not** full-text proof; the site says so explicitly.

DOI:

| Scope | Status | Count |
|---|---|---|
| Sources (516) | REAL_DOI | 375 |
| Sources | DOI_NOT_AVAILABLE | 136 |
| Sources | DOI_NOT_VERIFIED | 5 |
| Publications (219) | REAL_DOI (normalised) | 96 |
| Publications | DOI_NOT_AVAILABLE (normalised) | 123 |

All 516 sources and all 219 publications carry a structured DOI status. Placeholder strings are never rendered as links.

## 4. Claims and evidence

| Metric | Expected | Recomputed |
|---|---|---|
| Claims | 1,000 | 1,000 |
| Sources | 516 | 516 |
| Unique claim–source pairs | 1,301 if confirmed | **1,301 confirmed** (`sum(len(source_ids))` = distinct pairs = 1,301) |
| Claims with no source (gap records) | — | 16 |
| Topics | 248 | 248 |
| Research questions | 406 | 406 |
| Relations | 585 | 585 |
| Contradiction/evidence-gap issues | 30 | 30 |

Claim audit status from `AUDIT_OVERLAY.json`: `VERIFIED_WITH_QUALIFICATIONS` 693, `PARTIALLY_SUPPORTED` 291, `UNVERIFIABLE` 9, `UNSUPPORTED` 7 (total 1,000). The 15 `NOT_APPLICABLE` reclassifications discussed in Stage 5.2 were **proposals, not integrated release data**; they are intentionally not attributed to the release. The 16 source-less records remain visible as evidence-gap records. The obsolete 1,093 claim–source figure is absent from the build.

## 5. Trends

22 signals. Support classification recalculated from `AUDIT_OVERLAY.trend_classification`:

| Classification | Count |
|---|---|
| SUPPORTED_WITH_QUALIFICATIONS | 12 |
| SUPPORTED | 5 |
| WEAKLY_SUPPORTED | 4 |
| UNSUPPORTED | 1 (`TRD-0009`) |

**Release-specific finding:** Stage 5.2 reported 0 unsupported signals, but the corrected release overlay classifies `TRD-0009` as `UNSUPPORTED`. Per the brief, the release value is not forced to the earlier expectation; the site displays the canonical classification and the qualitative limitation. All 22 signals remain qualitative; no growth rates, rankings, market sizes or popularity scores are computed.

## 6. Display consequences

All counts above feed `Site/src/data/meta.json`, which is recomputed by the generator, and the verified/recomputed values are mirrored in the reconciliation CSV. The website's overview, about, faculty, institution, field and evidence pages render these recomputed values rather than any stored constant from an earlier release.
