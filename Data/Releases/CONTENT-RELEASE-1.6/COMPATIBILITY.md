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
