# Remaining Limitations — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` / successor `CONTENT-RELEASE-1.3`
**Date:** 2026-12-16

This document records issues that are **accepted**, **partially corrected**, **unresolved**, or **intentionally left open** after Iteration 7, with the exact blocker and the next required action for each. Nothing here is concealed; limitations are stated plainly so users and future maintainers know the boundaries of the product.

---

## 1. Accepted limitations (intentionally not fixed)

| ID | Limitation | Why accepted | Blocker / next action |
|----|-----------|--------------|----------------------|
| IS-004 | Subfield pages (301) lack dedicated prose; show only parent-field context | Generating subfield-specific prose would fabricate content with no evidence, violating the provenance policy. Subfields remain navigable via parent field with field-level context explicitly labelled. | Next required action: retrieve evidence-backed subfield content in a future release; do not fabricate. |
| IS-005 | Search requires JavaScript; visitors with JS disabled cannot use search | All content remains reachable through static navigation. No demonstrated user problem requires server-side search for the primary audience. | Next required action: optional — add `<noscript>` note or server-side search only if user demand is demonstrated. |
| IS-006 | No dedicated screen-reader testing (NVDA/JAWS/VoiceOver) | No external testing environment available. Automated axe rules and keyboard traversal tested; skip-to-content, aria-labels, aria-current, polite live regions present. No WCAG conformance claim is made. | Next required action: obtain screen-reader testing environment; then claim WCAG conformance only if testing supports it. |
| IS-007 | Institutions and Trends in footer, not primary navigation | Deliberate trade-off to limit primary-navigation choice overload. Primary navigation covers fields, evidence, people, search; Institutions/Trends one click away in footer and via Explore. | Next required action: none — reviewed and judged not a demonstrated user problem. |
| IS-008 | Methods (56), technologies (14), processes (10), applications (9) lack definitions | No source-backed definitions available to add without fabrication. | Next required action: future enrichment release with evidence-backed definitions; do not fabricate. |

## 2. Partially corrected items

| ID | Item | What was done | What remains |
|----|------|---------------|--------------|
| IS-001 / IS-002 | Math rendering on FLD-EN-07 / FLD-EN-08 | Fully corrected — 0 KaTeX errors site-wide, equations render, sections C–I visible | None (fully corrected) |
| IS-003 | Dangling topic→source / question→source references | Fully corrected — 21 removed, 0 remaining, via release 1.3 | None (fully corrected) |

No partially corrected scientific-content items remain: the 13 field pages reviewed were scientifically correct and required no content corrections.

## 3. Unresolved items (blockers documented)

| ID | Item | Blocker | Next required action |
|----|------|---------|----------------------|
| None | — | — | — |

All identified issues from IS-001…IS-008 have a resolution (corrected or intentionally accepted). No item is blocked without a path forward.

## 4. Audit scope limitation (important)

The scientific content review in this iteration was a **representative sample of 13 field pages** out of 67, spanning all 7 domains. All 13 reviewed pages were scientifically correct and well-qualified. The remaining 54 field pages were not re-read in full in this iteration; they carry their prior audit status (from the Independent Content Audit and Post-Correction Audit Stage 5.2). No errors were found in the reviewed sample, but this is not an exhaustive re-verification of every page.

**Next required action:** If exhaustive per-page scientific verification is required, schedule a full 67-page review in a future iteration.

## 5. What is NOT a limitation (ruled out)

| Item | Why not a limitation |
|------|----------------------|
| Relationship integrity | Verified clean: 0 dangling relation endpoints with complete entity set |
| Release/freeze integrity | `CONTENT-RELEASE-1.2` immutable; successor 1.3 properly versioned with checksums |
| Build integrity | 2,960 pages, 0 errors |
| Mathematical rendering | 0 KaTeX errors site-wide |
| Evidence/provenance distinction | Exact distinction between scientific statements, audit assessments, evidence statuses, and source records preserved; no claim status upgraded |

---

## Bottom line

The product's remaining limitations are all **documented, intentional, or scope-bounded** — none undermine the scientific reliability of the field pages, which is the product's central purpose. The two concrete defects found (math rendering, dangling references) are fully corrected and verified.
