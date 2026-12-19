# 04 — PS source visibility (SRC-C1): diagnosis and verification

## Diagnosis (three contributing causes, none of them missing evidence)

1. **Content authoring:** FLD-PS-01…06 release documents cite claims (`[CLM-…]`) but never name sources inline (`[SRC-…]` tokens = 0; PS-04 = 1 distinct). Other domains (TF/SE) cite both inline. Frontmatter `source_count: 0` was *accurate* under the distinct-in-doc rule — the documents genuinely name no sources.
2. **Builder extraction:** `field_citations.json` collects only bracketed tokens from document bodies (builder-derived copies). PS documents therefore produced claim/question references only; the page's "References in this document" panel never showed sources.
3. **Page rendering:** sources *were* technically reachable — the collapsed "Evidence status of linked claims" details list each claim's `source_ids` — but buried, unlabelled as the field's evidence base, and absent from the references panel students use to find literature. Underlying claim→source links were always intact (PS-01: 12 FLD-targeted sources; 18 distinct behind all doc-cited claims incl. subfield-targeted).

## Fix (presentation only; no document, claim, or source record changed)

`Site/src/pages/fields/[id].astro`: the references panel now has two honestly labelled groups computed from recorded data —
- "Cited by ID in the document text" (existing `field_citations` tokens), and
- "Sources behind this document's cited claims, not named inline" = union of `source_ids` of doc-cited CLMs minus inline SRC tokens.

No citation manufactured: every listed SRC is a recorded `source_ids` member of a claim the document cites. Inline-cited and claim-backed sources are never conflated.

## Verification (rebuilt dist, all six + controls)

| Field | Claim-backed sources now listed |
|---|---|
| FLD-PS-01 | 18 (panel total 47 incl. 29 inline CLM refs) |
| FLD-PS-02 | 13 |
| FLD-PS-03 | 16 |
| FLD-PS-04 | 16 |
| FLD-PS-05 | 13 |
| FLD-PS-06 | 8 |
| FLD-PS-07 (control, already inline-citing) | 2 additional |
| FLD-TF-01 (control) | 0 additional (none rendered) |

Rendered check: PS-01 page accessibility tree shows "References and sources for this document (47)"; mobile viewport renders readably. Per-claim provenance in evidence-status details unchanged (`validate_website` 0 errors; builder claim-source links recomputed 1,304, regression R08 pass).
