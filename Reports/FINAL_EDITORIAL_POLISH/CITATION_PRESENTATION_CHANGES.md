# Citation Presentation Changes

## 1. Problem

The 67 field documents derived from `CONTENT-RELEASE-1.2` contain **5,668 inline markers** in their prose: 5,177 `CLM-…`, 430 `SRC-…` and 69 `QST-…`. Rendered directly, these turn ordinary explanatory paragraphs into source-annotated working notes. The underlying source files are part of the immutable release-derived data and cannot be edited without changing scientific content.

## 2. Approach: presentation-only separation

| Layer | Change | Scientific data touched? |
|---|---|---|
| `Site/src/plugins/strip-inline-citations.mjs` (new) | Rehype plugin removes `[CLM-…]`, `[SRC-…]` and `[QST-…]` tokens from rendered text nodes only. Text inside inline code (for example `FLD-RE-01` cross-references) is left intact. | No |
| `Site/astro.config.mjs` | Plugin registered before `rehype-katex` in the markdown pipeline. | No |
| `Scripts/build_website_data.py` | New derived index `Site/src/data/field_citations.json` collects the unique marker IDs from each derived field document. | No — reads derived copies only |
| `Site/src/pages/fields/[id].astro` | Adds an expandable **References in this document (n)** panel. Each ID links to its record: `CLM-…` → Evidence Explorer filtered by claim ID and entity; `SRC-…` → source detail; `QST-…` → question detail. | No |
| `Site/src/pages/methods/[id].astro` | Strips one inline `CLM-PS00029` token from a vocabulary definition at display time. | No — stored definition unchanged |

No marker was deleted from the release, from the derived Markdown, or from any JSON record. Claim-to-source relationships, evidence-status panels, source links and publication metadata are unchanged.

## 3. Evidence traceability after the change

- A reader sees continuous prose in the main narrative.
- The expandable reference panel lists every ID that appeared in that document, with a working link to the record. Browser verification clicked one such link and landed on the Evidence Explorer with the claim filter applied.
- Source detail pages continue to list the claims supported by each source; field pages continue to show claim-by-claim status and source links in the evidence panel.
- Status badges and explanatory text (PARTIAL, UNVERIFIED_ATTRIBUTION, PARTIALLY_SUPPORTED, DOI states, confidence) are untouched.

## 4. Verification

- Deterministic scan of all **1,658** built HTML pages, excluding collapsed reference panels and scripts: marker occurrences fell from 5,668 in source documents to **96 in two pages** (documented exceptions below). The isolated `MTH-053` occurrence was removed at display.
- Browser pass over 29 page visits from all nine domains: **0** inline markers in ordinary narrative; reference panel present on all tested field pages; **0** console errors and **0** failed non-icon requests.
- Regression suite `Scripts/regression_1_2.py`: **22/22 PASS** (one string assertion updated because the PARTIAL explanation was reworded; the status itself is unchanged).

## 5. Exceptions that could not safely be changed

`FLD-EN-07.md` and `FLD-EN-08.md` contain multi-line display-math blocks whose `$$` delimiters are parsed in a way that leaves subsequent prose inside KaTeX. In the built pages this produces red KaTeX error text, literal `**` emphasis markers and **96 visible marker tokens** (60 and 36 respectively). Correcting this would require editing equation delimiters in release-derived scientific documents, which this stage prohibits. The documents and equations were left unchanged; the affected pages are documented here and in `FINAL_QA_REPORT.md`.

Two further field pages (`FLD-PI-03`, and minor literal emphasis in `FLD-RE-02`, `FLD-RE-05`, `FLD-RE-07`) show KaTeX or emphasis artefacts inherited from the same source documents; they contain no inline citation markers and were left unchanged for the same reason.
