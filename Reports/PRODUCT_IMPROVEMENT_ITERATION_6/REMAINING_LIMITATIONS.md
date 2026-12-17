# Remaining Limitations — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Document date:** 2026-12-16
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable)

---

## 1. Limitations requiring future content release (frozen release immutable)

| # | Limitation | Impact | Required action |
|---|-----------|--------|-----------------|
| L-001 | **42 unresolved topic→source reference edges** — 42 topic→source reference edges cite source IDs not present in `sources.json` (e.g., TOP-BI-06 → SRC-BI0010). Skipped during index building; no placeholder source invented. | Moderate — some topics lack source resolution in the discovery index. | Resolve through a new documented content release. Do not edit CONTENT-RELEASE-1.2 in place. Do not invent source records. |
| L-002 | **Subfield pages lack dedicated prose** — 301 subfields have no separate narrative document. Pages show only parent-field context (topics, faculty, publications explicitly labelled as field-level context only). | Moderate — subfield pages provide limited standalone scientific content. | Future content release could add dedicated subfield prose. No fabricated descriptions were generated. |
| L-003 | **Methods and technologies lack definitions** — Some method and technology vocabulary records show "(no definition recorded)" or "(no description recorded)". | Low — vocabulary pages are less informative. | Future data enrichment could add plain-language definitions for the 56 methods and 14 technologies. |

---

## 2. Limitations requiring website-level investigation

| # | Limitation | Impact | Required action |
|---|-----------|--------|-----------------|
| L-004 | **Broken LaTeX rendering in FLD-EN-07 (lines 51–52) and FLD-EN-08 (lines 53–54)** — Newlines inside `$$…$$` display math delimiters may cause KaTeX rendering failures. | Moderate — two chemical equations may not render as formatted chemistry. | A rehype plugin (`Site/src/plugins/normalize-math.mjs`) was added before `rehypeKatex` to normalize internal newlines. If this does not fully resolve the issue, further pipeline investigation is needed. |
| L-005 | **Search requires JavaScript** — Search runs entirely in the browser. Visitors with JavaScript disabled cannot use search. | Low — all content remains reachable through static navigation (taxonomy, field pages, faculty, evidence, About). | Optional: add noscript fallback or server-side search. |

---

## 3. Limitations requiring external testing

| # | Limitation | Impact | Required action |
|---|-----------|--------|-----------------|
| L-006 | **No dedicated screen-reader testing** — No NVDA/JAWS/VoiceOver available. Automated axe rules, keyboard traversal, ARIA names, landmarks, heading order, table scopes, target sizes, and reduced motion were tested, but this is not a WCAG conformance claim. | Low — cannot claim WCAG conformance without screen-reader validation. | External accessibility audit with NVDA/Firefox and VoiceOver/Safari on homepage, field, search, evidence, and claim pages. |

---

## 4. Limitations accepted by design

| # | Limitation | Rationale |
|---|-----------|-----------|
| L-007 | **Institutions and Trends only in footer navigation** | Deliberate trade-off to reduce choice overload in primary navigation. Both remain on homepage and in footer. |
| L-008 | **No knowledge graph** | List-based related records are provided on all entity pages. No graph is required to understand the content. |
| L-009 | **Trend signals are qualitative, not quantitative** | No growth rates, rankings, market sizes, or forecasts are computed. Correctly labelled as qualitative. |
| L-010 | **Publication pages lack abstracts/summaries** | Publication pages show source metadata (title, year, journal, DOI status, authorship status) but no paper abstracts. Source records do not provide abstracts beyond titles. |

---

## 5. Issues intentionally left unresolved

| Issue | Reason |
|-------|--------|
| L-001 through L-006 | Require either frozen release modification (prohibited), external testing environment (unavailable), or future data enrichment (out of scope for this iteration). |
| L-007 through L-010 | Accepted design decisions or minor limitations that do not affect core functionality. |

---

## 6. Audit coverage and sampling limitations

**Complete inspection (automated):**
- All 133 release files in CONTENT-RELEASE-1.2 (SHA-256 checksums verified)
- All 67 field documents (structural review)
- All 1,000 claims (audit status distribution)
- All 516 sources (DOI status, verification status)
- All 101 faculty records and 488 field links
- All 219 publications and 234 publication links
- All 22 trend signals
- All 2,960 built pages (build verification)
- All 26,384 internal links (0 broken)

**Representative sampling (manual):**
- 9 of 67 field documents reviewed in depth (FLD-SE-05, FLD-PS-07, FLD-EN-06, FLD-EN-07, FLD-EN-08, FLD-BI-05, FLD-PS-03, FLD-MA-02, FLD-TF-01)
- Remaining 58 field documents reviewed through prior audit reports (Iteration 5 independent content audit)
- Prior iteration reports treated as claims to verify, not as authority

**Not performed:**
- Line-by-line proof of every sentence in all 67 field documents
- Full-text verification of every cited source
- Dedicated screen-reader testing (NVDA/JAWS/VoiceOver)
- Browser testing beyond the 16 pages / 16 interactions / 12 viewports from prior QA reports
- 200%/400% zoom and text-spacing override testing
