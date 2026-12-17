# Faculty and Publication Review — Iteration 5

## 1. Faculty profiles (101)

Faculty pages already showed field mappings with tiers, confidence and attribution status, active and excluded publication links, and supporting sources. The previous initiative simplified the explanatory wording while preserving exact confidence phrases.

No faculty record was changed in this iteration. The main integrity rule remains: PRIMARY / SECONDARY / OCCASIONAL describe evidence strength, not research quality, and unverified attributions are shown in a separate excluded section.

## 2. Publication pages (219)

Previous pages showed metadata, authorship/DOI status and linked researchers, but no research context. A reader could not tell whether a field association came from the publication itself or from the researcher mapping.

Publication pages now include a **Research context** panel that:
- States the number of active researcher links.
- Lists the validated field mappings of those researchers with tier and confidence.
- Explicitly says these fields describe the researchers, **not** a classification of the publication.
- States that the recorded "research topic" text is retained exactly as in the source.

The excluded PUB-0113 ↔ SUT-019 link contributes no active researcher or field context; PUB-0113 still shows `AUTHORSHIP_UNVERIFIABLE`, `UNVERIFIED_ATTRIBUTION` and its exclusion note.

## 3. Defect found and fixed

The first build of this enrichment produced 40 broken `/fields/undefined/` links on publication pages. Cause: the imported faculty-link table was shadowed by the publication-link variable of the same name, so field IDs were read from the wrong array. The import was renamed to `facultyLinks`; `validate_website.py` then reported 0 broken links across 95,102 internal links.

## 4. Sampling

Checked in-browser: `PUB-0001` (normal active links), `PUB-0113` (excluded attribution), `faculty/UT-002/` (profile). The other publication/faculty pages share the same templates and were covered by build, link and regression validation, not individual visual inspection.
