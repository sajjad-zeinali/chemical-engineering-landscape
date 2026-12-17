# Remaining Limitations & Recommended Next Step — Iteration 8.2

**Project:** Chemical Engineering Research Landscape  
**Iteration:** 8.2  
**Date:** 2026-12-17

---

## 12. Remaining limitations and uncertainties

### L1. Topical relevance established by title matching, not full-text source verification

Each of the 21 restored relationships was judged defensible because the primary source's title directly matches the topic/question subject matter, and the relationship existed originally (project author intent). Full-text re-reading of each source was **not** performed, consistent with the project's metadata-only verification-depth stance (921/1,000 claims at `REGISTRY_METADATA_ONLY` depth). A source's existence/DOI does not by itself prove it supports a specific claim. If stronger provenance assurance is desired, a future full-text verification pass could target these 21 relationships.

### L2. Cross-domain citations retained as-is

Several restored relationships cite a source whose primary `fields` array is in a different domain than the topic (e.g., SRC-RE0019 [FLD-RE-04] cited for TOP-BI-06 [FLD-BI-02]). Cross-domain citation is an accepted pattern in this project's data model (the `CONTRADICTION_AND_EVIDENCE_GAP_REGISTER` documents cross-domain duplicates), but a reader comparing field boundaries might question them. They were preserved because they are topically on-point and existed originally; no cross-domain relationship was altered beyond normalization to the primary ID.

### L3. No alias-resolution layer added to the Builder

The Builder still resolves `source_ids` against primary IDs only. If future data entry introduces an alias ID as a `source_id` (rather than normalizing to the primary ID first), that reference would be unresolvable (silently skipped as a discovery edge). This iteration did not implement alias resolution because:
- Zero active alias references remain in Release 1.5 after normalization (verified).
- No current data need was demonstrated.
- The mandate prefers canonical primary IDs in authoritative relationships.

**Recommended governance:** Future data-entry or import processes should normalize source identifiers to primary IDs before writing `source_ids`; a validation check that flags unresolvable `source_ids` (rather than silently skipping) would close this gap.

### L4. Audit overlay `release` field updated, but audit content unchanged

`AUDIT_OVERLAY.json`'s `release` field was updated 1.4→1.5 for consistency, but the underlying claim audit statuses and verification depths were not re-derived (none changed in 1.5). This is a label consistency fix, not a re-audit.

### L5. Iteration scope limited to source aliases

This iteration did not revisit: the PS-domain citation style (I8-09), PI Mermaid schematics (I8-13), RE-02 plain-text equations (I8-18), RE-06 Smith's equation (I8-19), subfield prose (IS-004), vocabulary definitions (IS-008), search/server-side rendering (IS-005), or screen-reader testing (IS-006). These remain as documented in Iteration 8's `REMAINING_LIMITATIONS.md`.

---

## 13. Recommended next step

**Release 1.5 is safe to accept as the authoritative baseline.** The source-alias provenance issue is resolved with sufficient evidence (verdict: `PASS`).

The one forward-looking governance action is recommended before any subsequent data-entry or import work: **add a validation check that flags (rather than silently skips) `source_ids` that do not resolve to a primary source ID**, and require normalization of alias IDs to primary IDs at data-entry time. This prevents recurrence of the alias-unresolvability class of issue without adding runtime alias-resolution complexity.

No further data changes are required by this iteration. No iteration is begun by this report; nothing is deployed, published, or pushed.
