# UX and User Journey Review — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative baseline:** `CONTENT-RELEASE-1.2` / successor `CONTENT-RELEASE-1.3`
**Review date:** 2026-12-16
**Reviewer role:** Educational-content designer / UX reviewer (student/researcher persona)

---

## 1. Method

The site was assessed from the perspective of a Chemical Engineering student or researcher who has never seen the project. Realistic student tasks were walked through:

1. Understand what a particular Chemical Engineering field involves.
2. Learn its fundamental concepts.
3. Discover its subfields.
4. Identify important methods and technologies.
5. Understand its industrial applications.
6. Explore current research directions.
7. Find meaningful research questions.
8. Follow supporting evidence and sources.
9. Navigate between related fields and topics.
10. Return to a useful starting point without getting lost.

The primary navigation and the field-page structure were inspected directly (`Site/src/layouts/BaseLayout.astro`, field page templates).

## 2. Navigation structure

Primary navigation (`BaseLayout.astro`):

| Label | Route | Matches |
|-------|-------|---------|
| Overview | `/` | home |
| Explore | `/explore/` | unified discovery (fields, subfields, topics, researchers, publications, trends, claims, sources) |
| Fields | `/taxonomy/` | `taxonomy/`, `fields/`, `subfields/` |
| People | `/faculty/` | `faculty/`, `publications/` |
| Evidence | `/evidence/` | `evidence/`, `claims/`, `sources/`, `topics/`, `questions/`, `methods/`, `technologies/` |
| Search | `/search/` | unified client-side search index |
| About | `/about/` | about & limitations |

Footer navigation additionally surfaces **Institutions** and **Research trends** (previously footer-only, per IS-007), plus Guided Discovery, Evidence Explorer, Search, and About.

## 3. IS-007 reassessment — navigation trade-offs

**Finding:** Institutions and Trends remain in the footer, not the primary navigation. This is a **deliberate, defensible trade-off** to limit primary-navigation choice overload (7 items is near the top of comfortable working-memory scope). The primary navigation already groups related content effectively:

- "Evidence" aggregates claims, sources, topics, questions, methods, technologies — the entire evidence/provenance layer.
- "Fields" aggregates taxonomy, fields, and subfields.
- "People" aggregates faculty and publications.
- "Explore" is the unified discovery entry point.

Institutions and Trends are cross-cutting reference/secondary sections and are one click away in the footer on every page. Important sections (fields, evidence, people, search) are all in primary navigation and are sufficiently discoverable.

**Resolution:** IS-007 is **intentionally accepted** — no primary-navigation change is warranted. Adding a "More" disclosure would add complexity without solving a demonstrated user problem, since all sections are reachable within one click (footer) or two clicks (via Explore/Fields/Evidence).

## 4. User journey assessment

| Student task | How the site supports it | Issues found |
|--------------|-------------------------|--------------|
| Understand what a field involves | Field pages (A. Overview and scope) define the field, what it studies, in/out of scope, and why it matters | None — clear and complete on reviewed pages |
| Learn fundamental concepts | Field pages (B. Foundations) present governing equations with symbols, units, assumptions, significance | Math rendering previously broke this on FLD-EN-07/EN-08 — **corrected** (IS-001/IS-002) |
| Discover subfields | Field pages (C.) list subfields with IDs, objects, and evidence status; subfield pages show parent-field context | Subfield pages lack dedicated prose (IS-004, accepted limitation) |
| Identify methods and technologies | Field pages (D./E.) list methods with limitations and technologies; links to method/technology pages | Methods/technologies lack definitions (IS-008, documented gap) |
| Understand industrial applications | Field pages (F.) with maturity distinctions (commercial / pilot / laboratory) | None |
| Explore current research | Field pages (G./H.) with open questions vs. known limitations and recent developments | None |
| Find research questions | Field pages list registered `QST-…` questions with status; question pages exist | None |
| Follow evidence and sources | Claim IDs `[CLM-…]` resolve to claim records; source IDs resolve to source records; topic pages list supporting sources | Previously 21 dangling source refs — **corrected** (IS-003 → release 1.3) |
| Navigate between related fields/topics | Cross-references table on each field page; Related component on topic/field pages; breadcrumbs | None |
| Return to a starting point | Skip-to-content link, brand home link, breadcrumbs, primary navigation on every page | None |

## 5. Clarity and discoverability

- **Unclear terminology:** minimal; terminology is defined on first introduction.
- **Excessive navigation choices:** primary navigation limited to 7 items; secondary sections in footer. Acceptable.
- **Repetitive or unhelpful content:** none found on reviewed field pages; each page has distinct, field-specific content.
- **Dead ends:** none — every field page has cross-references, Related links, and navigation back to home/taxonomy.
- **Pages with insufficient context:** subfield pages (301) show only parent-field context (IS-004, accepted); methods/technology pages show "(no definition recorded)" (IS-008, documented gap).
- **Difficult-to-understand tables:** field-page tables (subfields, claims, methods, cross-references) are well-formed with headers and scope attributes.
- **Unclear relationships between entities:** cross-references table states relation type and reason; Related component provides labelled links.
- **Information in the data but hard to discover:** the unified Explore search index covers fields, subfields, topics, questions, faculty, publications, trends, claims, sources, methods, technologies — mitigates discoverability.

## 6. Accessibility and responsive behavior

- Skip-to-content link present.
- `aria-label` on navigation, `aria-current` on active page, `aria-live` polite regions on search.
- Responsive design (mobile/tablet/desktop breakpoints in `global.css`; validated in prior iterations).
- No dedicated screen-reader testing (IS-006, documented limitation — no NVDA/JAWS/VoiceOver environment available; automated axe rules and keyboard traversal tested but no WCAG conformance claim).
- Search requires JavaScript (IS-005, documented limitation — all content reachable via static navigation).

## 7. UX verdict

**User experience: `PASS_WITH_QUALIFICATIONS`**

The site supports all ten realistic student tasks. Navigation is simple, predictable, and familiar; field pages provide clear context and discovery paths; there are no dead ends or unclear relationships on reviewed pages. The qualifications are the three documented limitations (subfield prose, method/technology definitions, JavaScript search) and the absence of dedicated screen-reader testing — none of which break the primary user journeys.
