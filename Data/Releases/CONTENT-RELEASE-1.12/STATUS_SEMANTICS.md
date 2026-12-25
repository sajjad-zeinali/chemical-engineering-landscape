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

## Stage 6 semantics (CONTENT-RELEASE-1.8)

- `educational` (vocabularies.json): structured learning text synthesised for
  Iteration 16 from field-document statements and their linked claims/sources.
  It is **educational synthesis**, not a claim-level audit result; per-entry
  `source_ids` + `verification_status: REGISTERED_FROM_EXISTING_CLAIM_EVIDENCE`
  mean the entry is traceable to existing registry evidence at metadata level
  unless the linked source was inspected in full text under Iteration 16
  (see `AUDIT_OVERLAY.iteration_16_evidence_checks`).

## Stage 7 semantics (CONTENT-RELEASE-1.9)

- `uses_method` / `employs_technology` (relations.jsonl): registered only
  for direct application/explicit employment and for conditional or
  cross-cutting statements that name an in-field role (retained with an
  appended Iteration-18 caveat note). Explicit analogues, validation-data
  provision, capability-only wording and bare mentions are **not**
  registered under these relations: role-stated cases are `related_to`
  with an explanatory note, bare/negated/tag-mismatched cases are removed
  to review records (Iteration 18 A/B deliverables). A future `validates`
  relation type is proposed for validation-data edges; it is not
  introduced here. `related_to` FLD→MTH/TEC therefore means documented
  relevance with the historical employment wording superseded (see edge
  notes), not employment.
- `verification_status: REGISTERED_FROM_PRIMARY_SOURCE` (MTH-014 only):
  the definition is sourced directly to a newly registered primary source
  (SRC-EM0032) inspected at HTML-section level in Iteration 18, because no
  taxonomy field occurrence exists from which a claim could be derived.
  No field application is asserted for MTH-014.
- `AUDIT_OVERLAY.iteration_18_evidence_checks`: additive inspection record
  (official-page / HTML-section / abstract levels are distinguished
  there). It does not upgrade any `verification_depth` or source
  `verification_status`.

## Stage 8 semantics (CONTENT-RELEASE-1.10, Iteration 33)

- `subset_of` (relations.jsonl): direction is SUB -> FLD (the subfield is the subset). The 12 Release-1.9 records with FLD -> SUB direction were reversed in CORR-0038.
- `serves_application` / `implemented_as`: targets must be APP / PRC vocabulary entities. The 27 `serves_application` -> FLD and 2 `implemented_as` -> FLD edges were retyped to `related_to` in CORR-0038 (targets are fields acting as application context/home, or downstream process fields); `related_to` remains the generic documented-relevance relation and may target FLD/MTH/TEC/TOP/PRC entities.
- Tier `PRIMARY` (faculty_field_links): rests on publication-title match(es) against a representative (non-exhaustive) publication sample, usually with declared/core-area corroboration. 108 of the original 150 PRIMARY links rest on a single title match; this evidences a matching publication, not by itself a sustained current research programme. One link (SUT-016 -> FLD-EM-01) was demoted to SECONDARY in CORR-0040 because its sole supporting publication's Crossref author list excludes the faculty member.
- `VERIFIED_WITH_QUALIFICATIONS` (claim audit overlay): consistency with the source record(s) at the recorded verification depth; it does not imply full-text verification (see AUDIT_OVERLAY.iteration_33_evidence_checks: 649 of 693 at REGISTRY_METADATA_ONLY depth).
- `publication_count` (faculty.json): number of publication_links rows for the faculty member excluding UNVERIFIED_ATTRIBUTION (thus includes co-author associations; it can exceed the count of publications whose faculty_id is that member).

## Stage 9 semantics (CONTENT-RELEASE-1.11, Iteration 35)

- `attribution_status: UNVERIFIED_ATTRIBUTION` (publications + publication links): the recorded faculty attribution is contradicted or unsupported by the publisher/Crossref author list; `faculty_id` is null in the publication record, the original faculty member is preserved as `legacy_faculty_id`, and the link is excluded from active statistics (publication_count follows the publication_links-excluding-unverified rule). Applied to PUB-0132 and PUB-0133 (SUT-030) in CORR-0050, following the PUB-0113 precedent; publications themselves are retained as verified bibliographic records.
- Relations registered from field-document cross-reference rows that assert a field-to-field application context are typed `related_to` (FLD-PS-04 -> FLD-EN-02/FLD-EN-03, CORR-0051); `serves_application` requires an APP vocabulary target. The FLD-EN-06 -> APP-005 edge was removed in CORR-0052 (no supporting claim; document rationale itself records a different domain).
- Vocabulary `definition` fields for MTH-052/MTH-054/MTH-056 are complete definitions in this release (CORR-0048); terse fragment definitions elsewhere in MTH-035..056 remain short-form labels, with full explanations in the educational layer where promoted/fragment entries exist.

## Stage 10 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 73)

- Faculty `evidence_strength: DIRECT_PRIMARY` (168 PRIMARY links): denotes the recorded derivation defined in Stage 8 - a publication-title match in the recorded publication sample with a canonical source reference, usually with declared/core-area corroboration (recorded per link in `signals`). It does not denote direct verification of a sustained research programme in the field. The website displays this code in derivation-stating words ("Primary link from matched publication"); the code, rationale and signals are unchanged in release records and downloads.
- Faculty displayed confidence (derived website view only, `display_confidence`; canonical `confidence` unchanged): for PRIMARY title-match links, displayed `High` requires >=2 title hits with at least one corroboration flag (core-area or declared-area), or exactly 1 title hit with both flags; other such links display at most `Medium`. Applied by `Scripts/build_website_data.py`; the recorded value remains authoritative in the release and is exposed alongside the displayed value in downloads.
- Faculty with empty `primary_fields` (20 records): no field met the recorded primary derivation; secondary/occasional links and `mapping_status`/`coverage_status` are unchanged. Absence of a primary mapping is a coverage statement about recorded evidence, not a finding about the researcher. No link was created, removed, retiered or re-attributed in Iteration 73.
- Field-document count metadata: `claim_count`/`source_count` in field front matter denote distinct CLM/SRC IDs cited in the whole document (field- and subfield-targeted claims alike). Coverage-note sentences stating a target_id-based counting rule (FLD-PI-03, FLD-PI-08, FLD-TF-05, FLD-EM-02 and the FLD-MA-07 footer) were corrected to this rule in Iteration 73; FLD-EN-04 `claim_count` was corrected 7 -> 6 to match the distinct IDs actually cited. No other count values changed.

## Stage 11 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 74)

- Vocabulary `definition` + `educational` payloads completed for MTH-035..MTH-051, MTH-053 and MTH-055 (19 records) from the cited field documents and their recorded sources; these were the scope-phrase/limitation-phrase records excluded from published glosses since Iteration 53 (MTH-053's former definition, "Online computation and model fidelity [CLM-PS00029]", was a limitation listed in FLD-PS-03 §D, not a definition). Names, aliases, kinds, `source_ids` and `verification_status` unchanged. Published term-gloss inventory extended 51 -> 70 accordingly (`Scripts/validate_term_glosses.py` re-audited per its documented procedure; fingerprint regenerated).
- Website method pages: promoted educational entries remain the single panel; fragment-draft entries now additionally show the fuller vocabulary explanation. Educational Layer 1.2 package content and statuses unchanged.

## Stage 12 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 76)

- Vocabulary `definition` added to all process (PRC-001..010) and application (APP-001..009) records, summarising recorded field-document usage with claim-derived `source_ids` where the mined paragraphs cite supporting claims. PRC/APP records publish no term gloss (gloss inventory remains methods+technologies). No process/application record was created, renamed, merged or deleted.
- Field `scope_design` (taxonomy/fields.json) rewritten for 34 confusable fields to state the field's object plus its boundary against named neighbours/fields; subfield names unchanged (field-document Section C uses the same names). No taxonomy structure change.
- Field-document "candidate MTH addition" passages (FLD-MA-01..08, FLD-PS-07 Section D) unchanged pending an owner decision on registering vocabulary entries versus demoting to prose (DIF-C2).

## Stage 13 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 77)

- Trend signal TRD-0017: `maturity_label` and `assessment` clarified so the two bundled components carry separate maturities (established continuous-emission-monitoring regulation vs emerging thermal-storage materials); the components must not be averaged. No source, field-link or status change.
- Completeness calibration (Iteration 77 audit): field `status` COMPLETE (63) / PARTIAL (4: FLD-BI-07, FLD-EN-08, FLD-RE-05, FLD-SE-07) in field-document front matter remains accurate under its documented meaning (documentation gates met from retrieved evidence; not exhaustive scientific coverage). No status changed. Taxonomy `fields.json` `status: BASELINE` is a separate taxonomy-versioning field and is not a student-facing completeness label.

## Stage 14 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 88)

- DIF-C2 (field-document Section D "candidate MTH addition" passages, FLD-MA-01..08 and FLD-PS-07) resolved under the owner-approved hybrid option (Option C). Four candidate techniques with dedicated claim evidence registered as vocabulary methods MTH-057 (size-exclusion chromatography SEC/GPC, CLM-MA00009), MTH-058 (electrospinning, CLM-MA00029/00030/00038), MTH-059 (soft-sensor regression, CLM-PS00079/00080) and MTH-060 (kernel methods, CLM-PS00083).
- Four passages cross-reference existing records instead of creating duplicates: controlled-stress rheometry to MTH-026 (whose sources already include SRC-MA0062), anion-exchange characterisation to MTH-021/MTH-028, biocompatibility assessment to MTH-047, and SLS process parameter studies to MTH-006.
- The remaining 28 candidate passages are retained in Section D as named-but-unregistered technique prose: the "(candidate MTH addition)" workflow tags are removed and the scientific text, including every NO_CITABLE_DATA_FOUND limitation, is preserved verbatim. No unsupported method was registered; no citation was manufactured; no canonical ID was changed.
- The relations register gained seven `uses_method` rows documenting the four registrations and three new cross-references. The term-gloss inventory extends from 70 to 74 entries (MTH-057..060); the gloss fingerprint was regenerated under the documented re-audit procedure in `validate_term_glosses.py`.

## Stage 15 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 92)

- SEC/GPC evidence strengthening for MTH-057 (I91 assessment): two fully inspected sources registered — SRC-MA0065 (Striegel 2022, *Chromatographia* 85:307–313) and SRC-MA0066 (Gaborieau & Castignolles 2011, *Analytical and Bioanalytical Chemistry* 399:1413–1423) — with four claims added (CLM-MA00115 pore-access mechanism/elution order; CLM-MA00116 conventional calibration and detector integration; CLM-MA00117 ideal-vs-practical separation distinction; CLM-MA00118 branched-polymer calibration limitation, replacing reliance on CLM-MA00009 for that limitation). MTH-057 `limitations` and the closing sentence of `operating_principle` qualified exactly as assessed in I91; Mn/Mw/MMD support via CLM-MA00009 (SRC-RE0024, SRC-MA0003) unchanged.
- ISO 13885-1:2020 and ASTM D5296-19 were not registered (full provisions not inspected — deferred optional corroboration). No universal-calibration, viscometry or light-scattering claim was added; no existing ID changed.

## Stage 16 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 97)

- Reciprocal `related_to` relations FLD-PS-01 <-> FLD-PS-02 registered (I95-F03): each field's cross-reference table already listed the other field (FLD-PS-01: "uses_method (flowsheet simulation)", basis CLM-PS00005/CLM-PS00013; FLD-PS-02: "related_to; provides verified flowsheets", same basis), and each Section A scope states the sequential handoff (synthesis decides flowsheet structure; modelling/simulation builds and solves its equations; cf. CLM-PS00003 on the unified modelling/simulation/synthesis/optimization treatment). `related_to` is the narrowest valid register type for this field-to-field workflow association; the fields remain distinct and are not presented as interchangeable (PS-01 deciding what to build vs PS-02 solving the model remains stated in both scopes).
- Scope limit: only this pair was amended. Other cross-reference rows in the PS-01/PS-02 documents without register edges (PS-01<->PS-06, PS-01<->PS-03, PS-02<->PS-03, reverse PS-02->PS-07/EM-01, and the FLD-PS-04 "uses_method" rows needing type adjudication) are unchanged and deferred to a future governed amendment with their own evidence assessment. No canonical ID changed; no claim or source record added or altered.

## Stage 17 semantics (CONTENT-RELEASE-1.12, Scientific Content Quality remediation)

- `attribution_status: UNVERIFIED_ATTRIBUTION` on PUB-0106, PUB-0107 (legacy faculty SUT-016) and PUB-0097 (legacy faculty SUT-010): recorded faculty attribution is unsupported by the publisher/Crossref author list (PUB-0106/0107) or by any resolvable bibliographic identity (PUB-0097); `faculty_id` is null, links excluded from active statistics. Link tiers: SUT-016->FLD-PI-01 PRIMARY->SECONDARY (declared/core signals retained, publication evidence withdrawn), SUT-010->FLD-PI-02 PRIMARY->SECONDARY.
- Methods MTH-061..066 (molecular dynamics, Monte Carlo, grand-canonical Monte Carlo, density functional theory, COSMO-RS, SAFT) registered from existing claim evidence for FLD-EM-02/FLD-TF-03; no field application beyond the registered uses_method edges is asserted.
- `source_count` in field front matter denotes distinct SRC IDs reachable via claims cited in the document (O-4 definition adopted for corrected fields FLD-MA-01, FLD-PS-02, FLD-PI-08; corpus-wide adoption pending).
- Trend maturity labels TRD-0009/0010/0011/0018 narrowed to evidence-supported wording; TRD-0012 evidence note refreshed to verified-values state.

## Stage 18 semantics (CONTENT-RELEASE-1.12 amendment, Iteration 147)

- Research-question `status: OPEN` (questions.json): the Phase-1 field synthesis recorded this question as unresolved on the evidence available and documented in this collection at that time: no answer to the specific question is documented in its linked sources / field synthesis (linked sources may frame the topic without answering it). Documented limitations and established findings are claims, not questions, and are kept distinct.
- Research-question `status: PARTLY_ADDRESSED` (questions.json): the Phase-1 field synthesis recorded part of an answer documented in this collection (linked sources / claims cited in the field synthesis), with no complete resolution recorded in this collection; the remainder, as documented at synthesis time, remained open.
- Both statuses are evidence-relative field-synthesis judgements frozen at the Phase-1 synthesis point. They describe resolution only as documented in this collection at that historical point. Neither status measures source count or documentation volume (the two statuses' source-count distributions overlap), validates an active scientific research gap, or necessarily describes the current state of scientific knowledge. `PARTLY_ADDRESSED` is a research-question status and is distinct from field-document `PARTIAL` (documentation completeness), defined above.
- Scope limit: documentation only. No question record, status assignment, topic link or source link was changed; the 244 `OPEN` / 162 `PARTLY_ADDRESSED` assignments of CONTENT-RELEASE-1.12 stand as recorded.
