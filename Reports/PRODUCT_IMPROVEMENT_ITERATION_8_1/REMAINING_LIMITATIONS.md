# Remaining Limitations — Independent Audit of Iteration 8 (Iteration 8.1)

**Project:** Chemical Engineering Research Landscape  
**Audit:** Product Improvement — Iteration 8.1 (Independent Verification)  
**Date:** 2026-12-17  
**Purpose:** Record limitations identified by this independent audit, distinguishing limitations of the project (Release 1.4 / website) from limitations of the audit itself.

---

## A. Limitations of Release 1.4 / the project (carried from Iteration 8, re-confirmed)

These are limitations of the product, documented honestly in Iteration 8's `REMAINING_LIMITATIONS.md` and `ISSUE_REGISTER.md` and re-confirmed by this audit.

| ID | Limitation | Location | Next required action |
|---|---|---|---|
| L1 | Verification depth: 921/1,000 claims are REGISTRY_METADATA_ONLY (registry metadata checked, not source full text re-read); only 37 REGISTRY_FULL_TEXT_STATUS | `AUDIT_OVERLAY.json`; field & claim pages disclose depth | Progressive full-text verification programme, prioritized by claim risk; upgrade depths only with documented re-reads |
| L2 | No exhaustive claim↔statement semantic audit of all 1,000 claims; one wrong-marker set (EN-04) found by reading | `ISSUE_REGISTER` I8-05 | Systematic target-consistency pass (claim target domain vs citing document) before stronger verification claims |
| L3 | Six alias source IDs (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020) exist as aliases of real records but are unresolvable via the builder's primary-ID-only lookup; documentation calls them "non-existent" | `registry/sources.json`; CORR-0021/CORR-0022 | Either map alias IDs to primary IDs to preserve traceability, or remove references consistently; correct the "non-existent" documentation |
| L4 | PS-domain field documents cite claims only (no inline SRC); frontmatter `source_count: 0` on PS-01/02/05/06 | `ISSUE_REGISTER` I8-09 | Future editorial normalisation pass (add SRC anchors from claims' source_ids) |
| L5 | PI-domain Mermaid schematics render as code text, not diagrams | `ISSUE_REGISTER` I8-13 | Convert to site's text-schematic convention or add a renderer |
| L6 | RE-02 equations in plain text rather than KaTeX; RE-06 Smith's equation prose-only | `ISSUE_REGISTER` I8-18, I8-19 | Future presentation/educational pass (no equation invented, per mandate) |
| L7 | IS-004: 301 subfield pages lack dedicated prose; IS-008: method/technology definitions absent; several EM methods lack vocabulary entries | `ISSUE_REGISTER` I8-14, I8-15 | Future evidence-backed enrichment release; do not fabricate |
| L8 | Search requires JavaScript (IS-005); no screen-reader testing (IS-006) | `ISSUE_REGISTER` I8-15 | Optional, on demonstrated user demand |

## B. Limitations of this audit (read-only scope)

These are limitations of the audit itself, not defects in Release 1.4.

| ID | Limitation | Why | Consequence |
|---|---|---|---|
| M1 | Did not independently re-read all 67 field pages or re-derive their scientific content | Read-only audit; page-level scientific reading is the previous agent's work | Page-level scientific judgments rest on Iteration 7 & 8 audit reports; documentary evidence (detailed per-page findings) exists for all 67 but was not independently re-performed |
| M2 | Did not re-run `Scripts/validate_website.py` (full link validation over 95,101 links) | Read-only constraint; time-consuming | "0 errors / 0 warnings / 95,101 links" is reported by Iteration 8, not independently reproduced; page count (2,960) and math rendering independently confirmed |
| M3 | Did not re-read source full texts for any of the 516 sources | Consistent with project policy; outside audit scope | DOI status (375 REAL / 136 NOT_AVAILABLE / 5 NOT_VERIFIED) accepted as reported; no source full-text verification performed |
| M4 | No browser visual inspection or user testing | Read-only audit; no browser tooling installed | Rendering confirmed via HTML inspection (0 katex-error, 0 raw $$), not visual |
| M5 | Cannot prove historical immutability of Releases 1.2/1.3 | No pre-Iteration-8 baseline hash was available | Confirmed 1.2/1.3 internally self-consistent and unchanged during this work; cannot prove they were never altered at any earlier point |

## C. Bottom line

All project limitations (L1–L8) are documented, bounded, and mostly evidence-availability limits rather than correctness defects. The most significant project issue is L3 (six alias IDs mischaracterized as "non-existent"), which is a documentation-accuracy issue rather than a data defect. The most significant audit limitations are M1–M2, meaning the page-level scientific judgments and full link validation rest on Iteration 8's reported evidence rather than independent re-performance.
