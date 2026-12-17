# Automated Scan Results — Iteration 10

**Tool:** axe-core (latest, installed into a temp directory only — *not* a project
dependency, not shipped), injected into headless Chromium via CDP and run with
default rules (`resultTypes: ['violations']`) against the production preview build.

## Results — before and after Iteration 10 changes

| Page | axe violations (baseline) | axe violations (after) |
|---|---|---|
| Homepage | 0 | 0 |
| Search | 0 | 0 |
| Fields (taxonomy) | 0 | 0 |
| Explore | 0 | 0 |
| Evidence Explorer | 0 | 0 |
| Field page (FLD-TF-01) | 0 | 0 |
| Topic page (TOP-BI-06) | 0 | 0 |
| Question page (QST-BI-11) | 0 | 0 (baseline set; claim page added after: 0) |
| Claim page (CLM-BI00001) | — | 0 |
| Researchers index | 0 | 0 |
| About | 0 | 0 |

No rule fired on any sampled page in either run — including `color-contrast`,
`label`, `button-name`, `link-name`, `heading-order`, `landmark-*`, `region`,
`aria-*`, `tabindex` related rules.

## What this does and does not prove

- **Does prove:** no axe-detectable barrier (missing names, contrast failures on
  rendered text, duplicate IDs, invalid ARIA, skipped headings) on the sampled
  templates, before or after.
- **Does not prove:** skip-link focus delivery (axe cannot), `title`-attribute hint
  accessibility (axe does not flag it — this was the iteration's main defect, found
  by keyboard testing), announcement quality, tab-order sanity, or screen-reader
  comprehensibility. Per the brief, no compliance claim is based on scans alone;
  the WCAG matrix (`WCAG_MATRIX.md`) grades each criterion on its actual evidence.
- **Coverage limit:** 10–11 representative templates scanned; the remaining record
  templates (sources, methods, technologies, publications, trends, faculty detail,
  subfields, institutions) share the same layout/components and were covered by
  DOM-semantics probes + title/link validator rather than axe runs.

## Throwaway test artefacts (not shipped)
axe-core lives only under the machine's temp folder (`…\Temp\opencode\a11y`) and was
loaded over a localhost static server during CDP sessions. The built site contains
no reference to it (verified: no `axe` strings in templates; build output unchanged
in structure — 2,960 pages as before).
