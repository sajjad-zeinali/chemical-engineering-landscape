# Educational Layer 1.2 — public package

Versioned public-facing package derived from **EDUCATIONAL-LAYER-1.2**
(successor to Layer 1.1; independently audited).
The internal repository remains the authoritative scientific source and is
never modified by the transfer. This package supersedes the Layer 1.1 public
package; the stale `educational-layer-1.1.json` data file is removed by the
transfer.

## Contents

- `Site/src/data/educational-layer-1.2.json` — the public package
  (`EDUCATIONAL-LAYER-1.2-PUBLIC`, package version `1.2.0`): 28 promoted
  entries, 16 fragment drafts, guide metadata (7 worked examples shown as 8
  display units because WE-4 splits WE-4a/WE-4b, 8 comparisons, 6 pathways).
- `Site/src/content/guides/*.md` — worked-example, comparison and pathway
  bodies transferred from the source guide documents with the specified
  corrections, the logged sanitisations, and the guide-body replacements
  (C-2 steady-state wording, C-2 closing, C-6 closing, LP-1 guardrail,
  WE-5 STP convention note and superlative removal).
- `TRANSFER_MANIFEST.json` — source/output SHA-256 inventory, counts,
  exclusions and the sanitisation log for this transfer.
- `Scripts/archive/transfer_educational_layer_1_2.py` — the fail-closed
  transfer (hash verification, audit-verdict gate, token census), archived
  in Iteration 125 (see `Scripts/archive/README.md`). Re-running it
  regenerates the outputs deterministically.
- `Scripts/validate_educational_layer.py` — public-side fail-closed
  validation of the package, guide bodies and (after a build) rendered HTML.

## Mapping rules (contract G)

- Displayable promoted fields only: definition, intuitive summary, operating
  principle, purpose, inputs/outputs, assumptions, applications, limitations,
  disentangle note, basis label, caveat, structured prerequisites.
- Fragment drafts render explanation-first; the duplicated scope phrase
  (`core_definition` == `engineering_purpose`) is not carried into the public
  package, and the empty applications section is omitted, never back-filled.
- The six deferred concepts (MTH-038/045/046/048/054/056) have no educational
  entry and no guide content.
- No internal claim/source identifiers (`CLM-`, `SRC-`) appear in any
  student-facing field or rendered educational section. Taxonomy IDs
  (MTH-/TEC-/FLD-) are intentional cross-references and render as links.
- Caveats stay adjacent to their statements: TEC-002 after its definition,
  TEC-008's basis label with its operating principle, TEC-010's
  necessary-but-not-sufficient limits with its operating principle.
- TEC-008's structured numeric basis is kept in the package as non-displayed
  traceability only; the page shows the basis label, never the raw statement.
- Worked examples keep their illustrative/synthetic labelling; synthetic
  values are teaching assumptions, not measurements.
- MTH-047 renders as endpoint-selection logic only (no test protocols).

## Version note

Layer 1.2 was authored against CONTENT-RELEASE-1.10 vocabulary and is paired
with CONTENT-RELEASE-1.11 on this site. Explanations are attributed to the
educational layer, not to the site's data release, and no registry claim
status is upgraded by displaying them. Educational explanations are labelled
as textbook synthesis or educational drafts; they are not independent
scientific verification of the underlying claims.
