# 05 — Critical Display Rules (Stage D)

**Date:** 2026-12-12 · **Implementation:** status component + page templates + `Scripts/regression_1_2.py`
**Regression result:** 22/22 checks PASS (run after generator + build).

A shared `Site/src/components/StatusBadge.astro` maps canonical release codes to concise labels, keeps the raw code visible in a muted monospace span, and attaches an explanatory `title`. Colours are never the sole signal: every status has a text label and, where needed, prose explanation.

## D1 — PUB-0113 / SUT-019

- `publications/PUB-0113/` renders **Unverified attribution** (`UNVERIFIED_ATTRIBUTION`) with the canonical attribution note and an explicit statement that the relationship is excluded from active statistics. It no longer renders a `Primary` association badge.
- `faculty/SUT-019/` shows the publication only inside an **Excluded unverified attribution** panel; the active-publication count comes from canonical links with `exclude_from_active_statistics == false`, so PUB-0113 contributes to no verified faculty statistic.
- The publication itself is retained because its DOI-derived identity is valid; only the faculty relationship is qualified.
- Regression checks R01a–R01f fail if the old `Primary` display or the old active-page inclusion returns.

## D2 — Authorship uncertainty

Every one of the 219 publication detail pages exposes an authorship-status badge with a plain-language label and a short explanation. Verified is explicitly defined as name-token verification, not full-text proof. The 35 records without author text and the 6 non-verified status classes are not hidden. Publication pages link to the stored Crossref verification record where present. R02 checks all 219 pages.

## D3 — PRIMARY mapping confidence

Faculty pages and field pages show a separate **Confidence** column using distinct badges for High, Medium and Low. The 79 records carrying `attribution_status`, `evidence_basis`, `audit_note` and `primary_evidence_review` are rendered verbatim in the "Audit note / basis" column; Medium-confidence retained mappings are visibly yellow and annotated, never equal to High confidence. R06/R06b check representative pages.

## D4 — Weak attribution

`ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` is labelled **Qualified attribution**, `UNVERIFIED_ATTRIBUTION` **Unverified attribution**, and `INSUFFICIENT_EVIDENCE_TO_ASSESS` **Insufficient evidence to assess**. Unverified faculty–publication links are not hyperlinked to the faculty profile as confirmed associations; the canonical code and meaning are displayed. R01/R06 cover this.

## D5 — DOI placeholders

Publication and source detail pages use `doi_status_normalized` / `doi_status`: only `REAL_DOI` with a non-empty `doi_value` produces an `https://doi.org/…` link. `DOI_NOT_AVAILABLE`, `DOI_NOT_VERIFIED` and `PLACEHOLDER_DOI_CONFIRMED` render structured badges with no DOI link. The legacy placeholder string is never presented as a DOI. R03 confirms no placeholder DOI link exists anywhere in the generated pages.

## D6 — PARTIAL fields

`FLD-RE-05` and `FLD-SE-07` retain `PARTIAL` front-matter status from the corrected release. Their pages display the PARTIAL badge, the explicit limitation paragraph and the evidence-status panel; the field footer states that the PARTIAL label and itemised gaps are preserved. R04 checks both pages.

## D7 — Scientific claims

Each field page now shows an **Evidence status of linked claims** panel with counts by canonical status and a disclosure that partially supported, qualified and gap records are never presented as fully verified. A collapsible, claim-by-claim list (first 80 with an explicit count and search link) shows each claim's status and links to its registered sources. Source detail pages show claim evidence status. R05 checks all 67 field pages.

## D8 — Trends

All 22 trend pages display the **QUALITATIVE** badge, dimension and maturity labels, the canonical support classification, supporting sources, the evidence-note limitation and the explicit statement that no global publication-growth rate, popularity ranking, market size or forecast is inferred. The trends explorer carries the same disclosure and a support-classification filter. R07 checks all 22 pages.

## Regression suite

`Scripts/regression_1_2.py` runs 22 deterministic checks against the built site and the release manifest. It exits non-zero on any failure. It was run after the migration build: **22 passed, 0 failed**. A deliberate negative control was performed by checking that the obsolete `1,093 source links` phrase and a `>Primary<` association badge on PUB-0113 are absent; both checks fail when those strings are reintroduced.
