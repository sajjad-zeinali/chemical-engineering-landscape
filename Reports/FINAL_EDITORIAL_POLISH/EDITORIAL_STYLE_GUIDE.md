# Editorial Style Guide

**Applies to:** `Site/src/**` (Astro templates, shared components and presentation plugins).
**Authority for content:** `Data/Releases/CONTENT-RELEASE-1.2/`. This guide governs presentation only.

## 1. Voice and audience

Write for students, researchers, academics and technically curious readers who are not part of this project. Explain the subject directly. Use natural academic English: precise, professional, unhurried and free of project-process language.

- **Prefer:** "The available sources support every quality check applied to this field."
- **Avoid:** "All ten Phase 1 quality gates were met from the retrieved evidence."
- **Prefer:** "This is a curated collection of evidence, not a representative survey."
- **Avoid:** "This static presentation layer derives from frozen canonical registries."

Never soften a qualification to improve flow. Terms such as PARTIAL, UNVERIFIED_ATTRIBUTION, PARTIALLY_SUPPORTED and DOI_NOT_AVAILABLE remain visible with their explanations.

## 2. Terminology

| Use | Avoid | Note |
|---|---|---|
| researcher, faculty member | professor (as a generic label) | "Faculty" remains the navigation/category label; prose uses "researcher". |
| publication link, linked publication | active publication association | Counts exclude unverified attribution; the reason is stated. |
| field, subfield, domain | node, record, entity | In prose; identifiers remain in metadata panels. |
| source, supporting source | registry entry, SRC record | Source detail pages keep the canonical ID. |
| claim, statement | CLM record | Evidence Explorer keeps claim IDs for traceability. |
| evidence status | audit status | Canonical codes are still displayed in badges. |
| research signal, qualitative finding | trend metric, popularity score | No quantitative implication is permitted. |
| mapping tier (PRIMARY/SECONDARY/OCCASIONAL) | quality grade | Tiers describe evidence strength. |
| data release, baseline | frozen dataset, parent evidence set | Version metadata can remain technical. |

## 3. Capitalisation and status labels

- Headings use title case (`Evidence Explorer`, `Researcher Explorer`, `Supporting sources`).
- Body prose uses ordinary sentence punctuation.
- Plain-language status labels use title case (`Verified authorship`, `Partially supported`).
- Canonical codes remain uppercase and are shown beside the label (`AUTHORSHIP_VERIFIED`, `DOI_NOT_AVAILABLE`). Never replace a code with a paraphrase.
- DOI states: `REAL_DOI` links only when a value exists; `DOI_NOT_AVAILABLE`, `DOI_NOT_VERIFIED` and `PLACEHOLDER_DOI_CONFIRMED` never produce a DOI link.

## 4. Spelling, punctuation and notation

- British English for general prose: *organisation*, *specialisation*, *behaviour*. Scientific terminology is never simplified.
- Use an en dash for numeric ranges and a middle dot (`·`) to separate compact metadata (year, journal, tier). Avoid decorative punctuation in explanatory sentences.
- Use `https://doi.org/{value}` only for verified DOIs. Never display a placeholder string as an identifier.
- Equations, units and symbols are reproduced from the release documents unchanged. KaTeX handles rendering.
- Identifiers (for example `FLD-SE-05`, `PUB-0113`) belong in metadata rows and reference lists, not in explanatory paragraphs, except for documented technical exceptions.

## 5. Interface wording

- Buttons and controls name their action: "Show all remaining sources", "Reset filters", "Search all sources".
- Empty states say what happened and what to try next; they never use "0 rows" alone.
- The same action uses the same wording everywhere ("Search", not a mix of "Find", "Browse" and "Query").
- Filter labels name the facet: "Filter by university", "Filter by evidence status", "Filter by DOI status".
- Breadcrumb labels mirror navigation labels (`Faculty`, `Taxonomy`, `Evidence`, `Trends`).

## 6. Structure of a page

1. Descriptive H1 and a short Abstract/lede that explains the subject.
2. Orientation or counts with plain-language denominators.
3. Limitations panel, expressed as scope notes rather than internal audit language.
4. Main content in a logical learning order: overview → fundamentals → methods and technologies → applications → open questions.
5. Separated evidence area: expandable references, evidence-status panel, supporting sources.
6. Concise provenance footer naming the data release and baseline.

## 7. Enforcement

Changes are listed in `CHANGE_MANIFEST.json`. Scientific content, equations, mappings, evidence statuses and identifiers are excluded from this editorial pass. Where the release-derived documents themselves contain internal markers or malformed notation, the limitation is documented in `CITATION_PRESENTATION_CHANGES.md` and `FINAL_QA_REPORT.md` rather than edited.
