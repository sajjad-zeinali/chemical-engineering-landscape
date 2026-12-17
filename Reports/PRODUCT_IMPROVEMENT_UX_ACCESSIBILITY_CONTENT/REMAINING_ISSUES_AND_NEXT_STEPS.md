# Remaining Issues and Next Steps

## 1. Data-level issues left transparently unresolved

- **42 topic→source references have no canonical source node** (e.g. `TOP-BI-06 → SRC-BI0010`). They remain disclosed by `validate_discovery_relationships.py` as one warning. No source record was invented and the authoritative release was not edited.
- **Subfields have no subfield-specific prose, equations, methods, faculty or publications** in the release. Their pages present only recorded claims plus explicitly labelled parent-field context. Do not generate fabricated descriptions.
- **No claim-to-claim relationships are registered**, so claim pages do not show related claims. This is a data limitation, not a UI omission.

## 2. Accessibility limitations

- No dedicated screen reader (NVDA/JAWS/VoiceOver) was available. Testing covered axe rules, keyboard traversal, ARIA names, landmarks, heading order, table scopes, target sizes and reduced motion; this is **not** a WCAG conformance claim.
- Inline links inside dense evidence tables remain small but are exempt from WCAG 2.5.8 as inline text links.
- Full 200%/400% zoom and text-spacing overrides were not systematically tested.
- Automated scanning covered 15 representative routes; the other 2,960 pages inherit the same templates but were not individually scanned.

## 3. Content coverage

- All 67 field pages gained Quick orientation from derived records; all 1,000 claim pages and 301 subfield pages gained template-level clarifications. Individual claim and subfield pages were not editorially reviewed one by one.
- Field documents themselves remain release-derived and were not line-edited; inherited malformed display math in `FLD-EN-07`/`FLD-EN-08` is unchanged.

## 4. UX trade-offs accepted

- Institutions and Trends were removed from the primary navigation but remain on the homepage and in the footer. This reduces choice overload; if analytics later show they are hard to find, consider a single "More" disclosure rather than restoring two top-level items.
- The "More about this collection" statistics are collapsed on the homepage; the information is preserved, not deleted.
- Guided Discovery remains list-based; no graph was added.

## 5. Recommended next steps (priority order)

1. Resolve the 42 unresolved topic→source references through a **new documented content release**, then remove the relationship-validation warning. Do not edit CONTENT-RELEASE-1.2 in place.
2. Run a dedicated screen-reader pass (NVDA/Firefox and VoiceOver/Safari) on homepage, field, search, evidence and claim pages; fix any announcement-order issues found.
3. Add plain-language definitions for the 56 methods and 14 technologies on their existing detail pages, derived from their release definitions, to complete the terminology layer.
4. Re-run the full axe scan across a larger sample (e.g. 60 routes including every page type) and record results as a regression baseline.
5. If user feedback shows continued confusion between Search and Explore, add a one-line example query/path to each destination rather than adding another section.

## 6. Final status

No deployment or publication was performed. Iteration 4 or a follow-up content initiative has not been started.
