# Initial Audit — UX, Accessibility & Content Quality Initiative

**Date:** 2026-12-16
**Scope:** Current Astro static site including all Iteration 3 features (`/explore/`, `/subfields/`, `/claims/`, updated Research Explorer and Evidence Explorer).

## Baseline established before editing

| Check | Result |
|---|---|
| `verify_freeze_checksums.py` | 109 verified, 0 problems |
| `validate_website.py` | 0 errors, 0 warnings; 2,960 pages; 67,865 links, 0 broken |
| `regression_1_2.py` | 22/22 pass |
| `validate_discovery_relationships.py` | PASS; 0 errors; 1 warning (42 skipped topic→source edges) |
| `npm run build` (current HEAD state) | 2,960 pages, 0 errors |
| axe-core 4.14.1 scan, 15 representative routes | 1,540 violation instances across 4 rule IDs |

Tooling: axe-core was installed **only in the temporary QA environment** (`<project-root>/AppData\Local\Temp\opencode\qa\`), not in the website project. Playwright-core was already present there. No project dependency was added.

## Prioritized issues found

### Critical / high
1. **Links inside prose are not visually distinguishable.** `link-in-text-block` produced 808 instances across homepage, field, subfield, claim, faculty, trend, evidence, institutions and about pages. Links are blue-on-dark but have no underline, so first-time readers cannot tell which words are interactive.
2. **Evidence status codes fail contrast.** 709 `color-contrast` instances, almost all the small `.status-code` text inside badges (`opacity: .72` reduces already-muted colours below 4.5:1). This affects field, faculty, publication, trend and evidence pages.
3. **Claim pages have no `<h1>`.** The scientific statement is a paragraph; only `<h2>` panels exist. Screen-reader heading navigation and the page's semantic outline are broken.
4. **Faculty index jumps from `<h1>` to `<h3>`.** One heading-level violation.

### Medium
5. **Navigation has nine near-equal items** with overlapping mental models: `Taxonomy`, `Explore`, `Research Explorer`, `Evidence`, `Trends`, `Institutions` are present without explaining which one answers which user need. The success criterion from the previous iteration (distinguish browsing/searching/evidence/guided discovery) is still not met on first sight.
6. **Homepage leads with eight statistics** and six competing entry cards; the purpose is understandable but the path forward is not prioritized.
7. **Evidence Explorer shows 733 filterable rows with long raw statuses** and no plain-language legend for claim types versus audit statuses; it is hard for a student to read.
8. **Field pages have strong documents but no quick orientation** summarizing subfields, topics, methods, applications, questions and mapped researchers before the long document begins.
9. **Touch targets:** standalone navigation links are ~17–35 px tall and chip remove buttons are 18 px. Inline links in text are exempt from WCAG 2.5.8, but standalone controls need ≥24 px.
10. **Table headers lack `scope` attributes**, reducing screen-reader table navigation quality.

### Lower
11. Footer has no wayfinding links, so users cannot reach secondary sections (Institutions, Trends) after they are removed from the primary navigation.
12. Some field-level context on subfield pages is useful but not clearly labelled in the heading itself; needs a consistent "parent field context" prefix.

## What is already working (do not regress)

- Skip link, sticky header, breadcrumbs, reduced-motion rule, visible focus outline, client-side search with URL state, canonical subfield/claim routes, 42 skipped edges disclosed, no fabricated relationships, all release checksums intact.
- Guided Discovery list interface is accessible in structure (no axe violations on `/explore/`), but its purpose relative to Search/Evidence is unclear.

## Method limits

Automated axe scanning covered 15 representative routes; manual keyboard and screen-reader-oriented checks are reported separately. No assistive technology was used for the baseline; this initiative adds practical keyboard and accessibility-tree checks.
