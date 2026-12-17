# Content Improvements — Iteration 8

All improvements below were implemented either in successor release `CONTENT-RELEASE-1.4`
(CORR-0022, authoritative field documents + taxonomy splits) or in the website presentation
layer. Nothing was rewritten for style alone; every change traces to a finding in
FIELD_BY_FIELD_SCIENTIFIC_AUDIT.md / EQUATIONS_AND_MECHANISMS_REVIEW.md.

## A. Scientific corrections (Release 1.4, field documents)

| Page | Change | Why |
|------|--------|-----|
| FLD-PS-07 §B.5 | SHAP equation → f(x) ≈ φ₀ + Σφᵢ; φᵢ redefined as instance attribution | Was mathematically wrong (E-1) |
| FLD-PI-04 §B.4 | Skin radius r_e (drainage) → r_d (damaged zone), Hawkins form named | Was the wrong radius in a named formula (E-2) |
| FLD-PS-05 §B.2 | Incompressible-discharge assumption added to orifice source term; choked-gas exclusion stated | Missing load-bearing assumption (E-3) |
| FLD-EN-04 (5 places) | CLM-EN00016 markers removed (×3) or replaced with CLM-EN00024 (×2) | Wrong claim cited for PCM statements (I8-05) |
| FLD-TF-06 §B.2 | Stray `/1` removed from pressure-balance | Typographic (E-4) |
| FLD-EN-04 §B.2/§B.3 | Closing parenthesis restored; "sensible sensible" → "sensible" | Typographic (E-5) |
| FLD-SE-03 §E, FLD-EN-01 §B.2, FLD-EN-03 §D | Missing spaces restored ("and Oldshue–Rushton", "with activities", "and biochar") | Typographic |

## B. Internal-consistency repairs (Release 1.4, field documents)

Stale "superseded gap" sentences — correct at an earlier evidence stage, contradicted by newer
verified content in the same document — aligned with each document's own retained gap claim
(gap claims themselves unchanged, retained for provenance):

| Page | Location | Alignment |
|------|----------|-----------|
| FLD-BI-05 | §G limitations | "no verified half-life retrieved" → "no *universal* value exists; formulation-specific values verified in §B.1" (matches CLM-BI00112's actual scope + CLM-BI00185) |
| FLD-BI-04 | §G limitations | "no verified titer/yield retrieved" → narrowed to *commercial deployment* (CLM-BI00089's actual scope; §F titers are laboratory/fed-batch) |
| FLD-MA-07 | Closing uncertainty note | Adhesives/inks/detergents `NO_CITABLE_DATA_FOUND` → "now evidenced in §B–§D; gap records retained" |
| FLD-PI-03 | §C table, §D table, cross-reference table | TGA-FTIR `NO_CITABLE_DATA_FOUND` → evidenced via CLM-PI00146/47 (§E/§H already said so) |
| FLD-EN-09 | §C table, §I gap note | Green-solvent `NO_CITABLE_DATA_FOUND` → DES data evidenced (§B.6); ISO-via-secondary caveat retained |
| FLD-BI-06 | Claim-ID footer | Completed with CLM-BI00187–00192 (frontmatter count 24 was already correct) |

## C. Taxonomy synchronisation (Release 1.4)

Removed the 21 CORR-0021 dangling references from `taxonomy/topics_BI.json` (5),
`topics_MA.json` (12), `topics_PI.json` (2), `topics_RE.json` (2). Canonical records untouched.

## D. Website presentation improvements (no authoritative-data change)

1. **Verification depth displayed.** Field evidence panels and claim pages now show each
   claim's `verification_depth` (data already present in `audit_semantics.json`
   `claim_audit_status_raw`), with an explicit gloss that `REGISTRY_METADATA_ONLY` means the
   registry metadata was checked, not the source full text. This closes the most consequential
   transparency gap found: statuses alone could be misread as full-text verification.
2. **Dynamic release reference.** Field-page footer previously hardcoded
   `CONTENT-RELEASE-1.2/fields/…` while the site tracked 1.3; now renders `meta.release_id`.
3. **Builder repointed.** `Scripts/build_website_data.py` hardcoded Release 1.2 in its source
   path, generated metadata and notes; regenerated data now derives from 1.4, so future builds
   cannot silently regress the site to 1.2.

## E. Deliberately NOT changed

- **No prose rewrites.** The 54 pages read well: uniform A–I structure, scoped claims,
  labelled speculation. Rewriting correct content to sound different was explicitly avoided.
- **No new equations added** (e.g., RE-06 Smith equation remains prose-described).
- **No evidence-status or confidence upgrades** anywhere; the 16 source-less gap claims keep
  their UNSUPPORTED/UNVERIFIABLE badges.
- **PS-domain citation style** (claims-only inline) left as-is; normalisation is a future
  editorial release, recorded as I8-09.
- **PI-domain Mermaid schematics** render as code text (readable flowchart source). Converting
  7 pages to another diagram format, or adding a Mermaid dependency, was judged disproportionate;
  recorded as I8-13.
- **RE-02 plain-text equations** left in place (correct mathematics; presentation note I8-18).
