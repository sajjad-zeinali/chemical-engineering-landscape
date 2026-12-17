# Editorial Review Report

**Date:** 2026-12-13 · **Stage:** 6.1 — final editorial, linguistic and user-experience pass.
**Execution:** one main agent, sequential only. No subagents, delegation or background research workers.

## 1. What was edited

`CHANGE_MANIFEST.json` lists **32** modified or added files with SHA-256 before/after and change category.

| Category | Files | Examples |
|---|---|---|
| Page prose and interface labels | 17 | Overview, taxonomy, faculty explorer and profile, field page, publication, source, trends, evidence, search, About, 404, methods, technologies, topics, questions, institutions |
| Shared component wording | 6 | `Limitations`, `Related`, `TrendCard`, `FieldCard`, `FacultyCard`, `StatusBadge` |
| Shared layout wording | 1 | `BaseLayout` navigation label, header and footer |
| Citation presentation | 2 | new `strip-inline-citations.mjs`, `astro.config.mjs` wiring |
| Derived reference index | 1 | `field_citations.json` (generated) |
| Pipeline / validator refinement | 3 | `build_website_data.py`, `validate_website.py`, `regression_1_2.py` |
| Generated manifest | 1 | `website-data-manifest.json` (regenerated) |

No file inside `Data/Releases/CONTENT-RELEASE-1.2/` was modified. All 133 release checksums still verify. The Phase 3 freeze, historical releases, historical reports and the parent faculty project remain untouched. No scientific claim, number, equation, classification, confidence level, mapping or evidence status was edited.

## 2. Page categories covered

- **Homepage and overview:** rewritten for a visitor — what the platform covers, who it is for and how to explore it. Counts now carry plain-language denominators; the scope panel explains rather than inventories.
- **Taxonomy and field pages:** intro text, statistics labels, limitations and section headings rewritten. Field prose now reads without inline claim codes; separate reference and evidence panels remain available.
- **Faculty and publication pages:** neutral professional profiles; "active" internal wording replaced with plain descriptions; attribution, authorship and DOI qualifications preserved verbatim in badges and notes.
- **Trends:** domain name shown alongside its ID; qualitative framing and support labels retained, including `UNSUPPORTED` for `TRD-0009`.
- **Evidence Explorer and source pages:** filter descriptions, table labels, tooltips, empty states and truncation notices clarified; technical metadata retained.
- **Navigation, filters, buttons and interface text:** consistent labels ("Faculty explorer", "Researcher", "Reset filters", "Show all remaining…", "Data release"), rewritten search instructions and 404 message.
- **About/methodology:** rewritten in plain English while preserving the authority policy, status vocabulary and all limitations.

## 3. Consistency checks applied

- Terminology: "researcher" in prose, "Faculty" as the category/navigation label; "source", "claim", "field", "mapping tier" used consistently.
- Header/footer and breadcrumbs use the same navigation labels.
- Status labels are title case with uppercase canonical codes beside them.
- British spelling convention (*organisation*, *specialisation*) applied to newly written prose; scientific terms unchanged.
- Repeated boilerplate reduced (for example, distinct field-limitations text instead of a universal "Phase 1 quality gates" sentence).
- Metadata separators and units follow the style guide; verified DOI links unchanged.

## 4. How inline citations were handled

See `CITATION_PRESENTATION_CHANGES.md`. In short: removed from rendered narrative by a rehype plugin, collected by the generator into a per-field reference index, and presented in an expandable panel with working links. The source Markdown and all evidence records are untouched.

## 5. Exceptions

1. `FLD-EN-07` and `FLD-EN-08`: 96 marker tokens remain inside malformed display-math blocks; fixing them would require editing equations in release-derived documents.
2. Minor KaTeX/emphasis artefacts in `FLD-PI-03`, `FLD-RE-02`, `FLD-RE-05`, `FLD-RE-07` are inherited and unchanged.
3. Field cross-references such as `FLD-RE-01` remain as inline code in the field documents; they are structured cross-references, not citations, and were left untouched.

## 6. Editorial limitations

- The 67 field documents were not line-edited; this pass changed their presentation, not their prose. Repetitive phrasing inside those documents therefore remains.
- One browser pass was performed over representative pages, not a human read-through of all 1,658 pages. Human acceptance review is still required.
- The validator's "frozen" disclosure term was updated to "release" to match the editorial vocabulary; the underlying check for disclosure terms remains.

## 7. Overall

The interface now reads as a public scientific knowledge platform rather than an internal research record system, while evidence remains one click away. Final QA results are in `FINAL_QA_REPORT.md`.
