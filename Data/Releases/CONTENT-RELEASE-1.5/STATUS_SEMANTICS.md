# Status Semantics — CONTENT-RELEASE-1.1

These definitions prevent a status label from being mistaken for an audit outcome (accepted correction `CORR-0023`).

| Label | Meaning | Does NOT mean |
|---|---|---|
| `status: COMPLETE` (field document) | All ten Phase 1 quality gates were met from the retrieved evidence | No evidence gaps remain; industrial-scale validation exists |
| `status: PARTIAL` (field document) | One or more quality gates not met; gaps documented in `coverage_notes` | The field is scientifically invalid |
| `status: DOCUMENTED` (trend signal) | A trend record exists with sources; support is assessed separately | The trend is supported or quantitative |
| `claim_type: VERIFIED_FACT` | Registry self-description of the claim class | An independent audit outcome |
| `confidence: HIGH` (original claim) | Original author's confidence label | Full-text verification was performed |
| `AUDIT_OVERLAY.claim_audit_status` | Stage 5 independent audit result | A change to the original claim record |
| `authorship_status` (publication) | Result of bibliographic verification of the publication's author list | The linked professor's authorship is confirmed |
| `association_type: UNVERIFIED_ATTRIBUTION` | Link retained for provenance but excluded from active tier statistics | The publication was deleted |
| Tier `PRIMARY` with `audit_note` | Retained on declared/core-area corroboration; sole publication anchor is weak | Publication-level verification exists |

The original claim, source, publication and faculty records are preserved verbatim; audit results are overlays so that provenance remains reversible.

## Stage 5.3 additive semantics (CONTENT-RELEASE-1.2)

- `attribution_status` (faculty–field links): `VERIFIED_ATTRIBUTION` = canonical author-token match; `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS` = partial/uncertain author match; `UNVERIFIED_ATTRIBUTION` = no author-token match; `INSUFFICIENT_EVIDENCE_TO_ASSESS` = weak corroboration. These describe the **attribution**, not the scientific validity of the publication.
- `authorship_status` is inherited unchanged from 1.1; `AUTHORSHIP_VERIFIED` means CrossRef name-token overlap, not full-text proof.
- `doi_status` (sources): `REAL_DOI`, `DOI_NOT_VERIFIED` (Crossref 404, doi.org resolves), `DOI_NOT_AVAILABLE`. The legacy `doi` string is retained for provenance; use `doi_value` as the identifier.
- `schema_classification: NOT_APPLICABLE` marks intentional evidence-gap/governance records exempt from "claim without source" validation; the original `audit_status` is preserved.
