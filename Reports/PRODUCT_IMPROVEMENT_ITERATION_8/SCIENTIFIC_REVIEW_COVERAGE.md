# Scientific Review Coverage — Iteration 8

**Baseline:** Iteration 7 reviewed 13 of 67 field pages in depth
(`Reports/PRODUCT_IMPROVEMENT_ITERATION_7/SCIENTIFIC_CONTENT_AUDIT.md`); 54 pages carried prior
audit status only. Iteration 7.1 independently re-verified 2 of the 13 (FLD-EN-07, FLD-EN-08);
Iteration 7.2 verified the math-rendering repair on those two pages.

## Coverage achieved in Iteration 8

| Tier | Pages | Method |
|------|-------|--------|
| **Full read in Iteration 8** | **54** (all previously unreviewed pages) | Every line read in the authoritative Release 1.3 field documents; each displayed equation checked for structure, dimensions, variables/units, assumptions; every quantitative or maturity claim checked against its cited claim/source and scoped (commercial / pilot / laboratory) |
| **Iteration 7 full review, retained** | 13 | Prior verdicts carried forward; rechecked only for shared issues (see below) |
| **Structural verification (all 67)** | 67 | Sections A–I present on every page; frontmatter claim/source counts match distinct cited IDs; every CLM/SRC marker resolves in the registries; site-wide math scan (0 KaTeX errors, 0 raw `$$`, 0 KaTeX-in-`<pre>`); site copies identical to release (modulo EN-01 YAML quoting, RE-06 line endings) |

**Documented scientific review coverage is therefore 67 of 67 field pages**: 54 read in full in
this iteration plus the 13 reviewed in Iteration 7. This report does not claim the 13 were
re-read in full here.

### The 54 pages read in full

TF-04, TF-05, TF-06 · RE-02, RE-03, RE-05, RE-06, RE-07 · SE-02, SE-03, SE-04, SE-05, SE-06,
SE-07, SE-08, SE-09 · PS-01, PS-02, PS-04, PS-05, PS-06, PS-07 · MA-02, MA-03, MA-04, MA-05,
MA-07, MA-08 · BI-01, BI-03, BI-04, BI-05, BI-06, BI-07 · EN-01, EN-02, EN-03, EN-04, EN-05,
EN-06, EN-09 · PI-01, PI-02, PI-03, PI-04, PI-05, PI-06, PI-07 · EM-01, EM-02, EM-03, EM-04,
EM-05, EM-06.

### The 13 Iteration-7 pages and Iteration-8 rechecks for shared issues

FLD-EN-07, FLD-EN-08, FLD-TF-01, FLD-TF-02, FLD-TF-03, FLD-RE-01, FLD-RE-04, FLD-MA-01,
FLD-MA-06, FLD-SE-01, FLD-PI-08, FLD-BI-02, FLD-PS-03.

Shared-issue rechecks performed:
- **Lone-line display math (`$$\n…\n$$`, BI/EM/PI pattern):** present on BI-02 and PI-08 among
  the 13. Built HTML verified: PI-08 renders 8 KaTeX spans, 0 errors; site-wide scan finds
  0 KaTeX errors and 0 raw `$$` on all 67 pages. The 7.2 repair pattern is not regressed.
- **PS-domain citation style (claims cited, no inline SRC markers):** PS-03 shares the style of
  PS-01/02/04/05/06. Traceability verified through the claim registry for all PS pages
  (0 unresolved markers; every cited claim resolves to source records).
- **EN-07/EN-08 post-7.2 structure:** sections A–I present as HTML headings; EN-07 renders
  4 KaTeX spans including the recovered multi-line block.
- **Cross-page consistency:** SE-05's SWRO specific-energy figure (~1.8 kWh/m³, review-level
  modern best) vs EN-07's 2.5–4.0 kWh/m³ membrane-step range — different system boundaries and
  vintages, both qualified in place; recorded as a boundary-definition note, not an error
  (see TAXONOMY_AND_RELATIONSHIP_FINDINGS.md).

### Risk-based depth allocation

Deeper equation-by-equation verification was concentrated where errors carry consequences:
pages with displayed governing equations (TF, SE, PS, PI, EM-02), quantitative performance or
cost claims (EN-01–06/09, SE-02/04/05/09, BI-01/03/05, PI-05/06), emerging-technology maturity
statements (EM-01–06, RE-03/05, MA-03/04/05/08), and contested mechanisms (RE-03 plasma synergy
and Cu C–C coupling; PI-02 low-salinity; PI-03 asphaltene models). Every page nevertheless
received a full read; the tiering affected only how much external cross-checking each claim
received (two corrections were verified against external standard references — SHAP and
Hawkins — the rest against dimensional analysis, internal consistency, and the documents' own
cited claims).

### Known limitations of this review

- Source-support verification was performed at registry level (claim ↔ source linkage, tiers,
  DOI status, overlay assessments) plus internal-consistency reading of the field prose. The
  full texts of the 516 sources were **not** re-read; consistent with the overlay itself
  (921/1,000 claims at `REGISTRY_METADATA_ONLY` depth). A correct citation therefore does not
  by itself prove the source supports the claim — this boundary is now stated on the website.
- No browser-based visual inspection was performed (no browser automation used).
- Faculty–publication mappings were checked for presentation honesty (link-level, derived
  through researchers), not re-audited at publication level; authorship overlay stands as-is
  (144 verified / 40 partial / 20 placeholder-DOI / 7 ambiguous / 5 unverifiable / 3 identity).
