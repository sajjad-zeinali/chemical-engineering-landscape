# CONTENT-RELEASE-1.5 — Compatibility

- **Entity IDs:** all taxonomy, field, subfield, topic, question, claim, source, faculty, publication and trend IDs from 1.1 are preserved. No canonical entity was removed.
- **Claim records:** `registry/claims.jsonl` remains byte-identical to the frozen baseline; audit annotations live in `AUDIT_OVERLAY.json`. New overlay keys are additive.
- **Faculty relationships:** `faculty/faculty_field_links.json` remains the canonical relationship table. `faculty.json` arrays were deterministically synchronised from it.
- **Publications:** canonical `publications/publications.json` keeps all author strings and `authorship_status` values; `derived/publications.json` now carries the same status fields. The legacy `doi` string is retained; consumers should use `doi_value`/`doi_status` (sources) and `doi_status_normalized`/`doi_value` (publications).
- **PUB-0113:** active `faculty_id` is null in both publication layers; `attribution_status: UNVERIFIED_ATTRIBUTION` and `legacy_faculty_id: SUT-019` are provided. Canonical and derived links both use `UNVERIFIED_ATTRIBUTION` and are excluded from active statistics.
- **Manifest:** `RELEASE_MANIFEST.json` is written last and excluded from its own checksum list; its SHA-256 is in `MANIFEST_SELF_SHA256.txt`. Validators must follow this policy.
- **Out of scope:** website source, `Site/`, parent project, frozen baseline and `CONTENT-RELEASE-1.1` were not modified. No website migration or deployment was performed.

- **1.4 note:** canonical records are unchanged from 1.3. CORR-0022 synchronises the per-domain taxonomy split files with CORR-0021 and applies documented field-document corrections only; no entity ID, evidence status or confidence level changed.
- **1.5 note:** CORR-0023 restores 21 topic->source and question->source relationships by normalizing six alias source IDs to their canonical primary source IDs (SRC-RE0019, SRC-EM0013, SRC-RE0024, SRC-EM0016, SRC-SE0022, SRC-BI0056). Canonical `taxonomy/topics.json` / `taxonomy/questions.json` and the per-domain split files were updated consistently. No entity ID, evidence status or confidence level changed.

- **1.8 note:** CORR-0027 populates `definition`/`source_ids`/`verification_status`
  on MTH-001..MTH-034 (except MTH-014) and TEC-001..TEC-014 and adds one additive
  key, `educational` (operating_principle, engineering_purpose, applications,
  limitations, related_concepts, prerequisites), to those entries. Existing
  consumers that read name/kind/definition/source_ids are unaffected; consumers
  must tolerate the additional key. TEC-014's recorded name loses its trailing
  full stop (identifier unchanged). CORR-0028 appends uses_method/
  employs_technology edges to relations.jsonl (existing 585 lines byte-identical);
  `AUDIT_OVERLAY.authoritative_counts.relations` updated accordingly and the
  additive key `iteration_16_evidence_checks` records full-text verification
  attempts. Claim records, audit statuses and entity identifiers are unchanged.

- **1.9 note (corrective):** CORR-0029…0031 modify `registry/relations.jsonl`
  records (12 removed, 37 retyped `uses_method`/`employs_technology` →
  `related_to`, 40 retained with appended caveat notes; total 874).
  Consumers must not assume append-only growth or a byte-identical prefix
  vs 1.8/1.7: preservation is record-level with LF endings (the 1.8 note
  above claiming byte-identical lines at byte level was incorrect —
  1.7 relations are CRLF, 1.8/1.9 LF — see Iteration 17 Audit G V-3 and
  Iteration 18 F). CORR-0032…0034 modify `config/vocabularies.json`
  entries listed in the Iteration 18 definition CSV, add one additive
  educational block to MTH-014 (no consumer-visible key change elsewhere),
  and register SRC-EN0063/SRC-EM0032 + CLM-EN00103 (sources 516→518,
  claims 1000→1001). Existing identifiers are unchanged.

- **1.10 note (Iteration 33 corrective):** CORR-0038 reverses 12 `subset_of` edges to SUB -> FLD and retypes 27 `serves_application` -> FLD and 2 `implemented_as` -> FLD edges to `related_to` (total relations unchanged at 874; field-document cross-reference labels updated to match). CORR-0036 corrects CLM-EN00062 to current DOE system targets and registers SRC-EN0064 (sources 518 -> 519, claim-source links 1303 -> 1304); QST-EN-39 updated accordingly. CORR-0037 corrects PUB-0015's DOI to 10.1016/j.ces.2026.125226 (wrong DOI 10.1016/j.ces.2026.124916 retained only in CORR-0037 history); CORR-0039 strips PUB-0097's unresolvable DOI from active fields, populates 4 empty titles and 9 empty author lists from verified records, and decodes 146 garbled authorship notes. CORR-0040 demotes SUT-016 -> FLD-EM-01 PRIMARY -> SECONDARY (tier counts PRIMARY 149 / SECONDARY 215). No entity ID was removed; historical releases are unchanged. A successor educational layer (EDUCATIONAL-LAYER-1.2, Iteration 33 report directory) carries the TEC-007/TEC-008/MTH-041 text corrections; EDUCATIONAL-LAYER-1.1 is unchanged.

- **1.11 note (Iteration 35 sync/adjudication):** CORR-0046 syncs vocabularies.json TEC-007/TEC-008 educational blocks to the Layer-1.2 corrected texts (no remaining conflicting active definitions). CORR-0047 syncs taxonomy/topics_EN.json QST-EN-39 to canonical questions.json. CORR-0048 completes MTH-052/054/056 definitions. CORR-0049 rewrites four meta-language remnants. CORR-0050 adjudicates PUB-0132/PUB-0133 attribution to UNVERIFIED_ATTRIBUTION (legacy SUT-030; SUT-030 publication_count 2 -> 0; no faculty tier link cited either publication, so tier counts unchanged). CORR-0051 registers FLD-PS-04 -> FLD-EN-02/FLD-EN-03 as related_to; CORR-0052 removes FLD-EN-06 -> APP-005 serves_application (relations 874 -> 875). No entity ID removed; EDUCATIONAL-LAYER-1.2 unchanged (no successor layer required); historical releases unchanged.

- **1.12 note (Scientific Content Quality remediation):** successor to immutable 1.11 (internal, manifest `7c19042e31e353d1e7edfbb29850c1ed4259ec0977de6727aaf400a65703af9a`, 133 files). Adopts adjudicated public amendments I73-I97 as correction entries (MTH-057..060, SEC/GPC sources/claims, scope_design rewrites, PRC/APP definitions, TRD-0017 clarification, PS-01/PS-02 reciprocal related_to, count-definition corrections) and applies Stage-4 packages R-01..R-44 as specified in `Reports/CONTENT_RELEASE_1_12_PREPARATION/`. PUB-0106/PUB-0107/PUB-0097 attribution detached/excluded per PUB-0113 precedent; SUT-016/SUT-010 links demoted. No entity ID removed; topic descriptions retained from 1.11 (public rewrite deferred). Relations 893, claims 1005, sources 521.
