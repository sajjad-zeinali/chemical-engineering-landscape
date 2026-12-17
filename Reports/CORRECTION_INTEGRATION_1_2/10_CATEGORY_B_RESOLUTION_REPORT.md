# 10 — CATEGORY_B Resolution Report (Stage G)

**Corrections adjudicated:** all 12 `CATEGORY_B_IMPORTANT` proposals from Stage 5.2 (`PC-0001`, `0002`, `0003`, `0004`, `0005`, `0007`, `0008`, `0010`, `0011`, `0013`, `0014`, `0015`). `PC-0015` is implemented in Stage H.

---

## 1. Integrated corrections

| Proposal | Finding | Action in 1.2 | Evidence / safeguard |
|---|---|---|---|
| `PC-0001` | 36 precise numeric claims on metadata-only sources | `AUDIT_OVERLAY.claim_audit_status` downgraded `VERIFIED_WITH_QUALIFICATIONS → PARTIALLY_SUPPORTED`; original status preserved in `original_audit_status`; `citation_anchor_needed: true` | Stage B rule 4. **Downgrade only** — no status upgraded |
| `PC-0002` | 16 source-less evidence-gap records | `schema_classification: NOT_APPLICABLE` + `schema_exemption: ISS-0011`; **original `audit_status` preserved** | Explicit gap records, not falsifiable claims; no record deleted or relabelled silently |
| `PC-0003` | mAb cluster `CLM-BI00164–172` | 9 claims flagged `citation_anchor_needed` with note that bibliographic identity is Crossref-confirmed but exact numbers are unanchored | No locator fabricated; no status upgrade |
| `PC-0004` | RO energy cross-field spread | 3 claims flagged `system_boundary_qualification` with explicit membrane-step / review-range / whole-plant scopes | `CORR-0007` already added field notes; numbers kept separate |
| `PC-0007` | DOI placeholders | 136 source + 5 CrossRef-404 statuses structured; 123 publication placeholders normalized; legacy values preserved | Stage F, 141 changes, no DOI invented |
| `PC-0008` | 75 faculty-array/link mismatches | all 75 adjudicated; arrays synchronised from canonical links | Stage C; 81 array changes |
| `PC-0010` | Authorship status missing from derived layer | 219 derived publications now carry canonical authorship status/provenance | Stage D; exact counts preserved |
| `PC-0011` | 79 weak PRIMARY mappings | 68 retained (51 verified + 17 qualified attribution), 11 downgraded (10 unverified + 1 insufficient) | Stage E; row-level CSV and change log |
| `PC-0013` | `TRD-0016` partial correction | **completed**: unsourced "waste-to-energy percentages disagree…" clause removed from `assessment`; `evidence_note` corrected to say the sub-claim was removed and that the disagreement remains registered separately in `ISS-0001` | Stage 5.1 had stated the removal but history showed byte-identical assessment; no new source invented |
| `PC-0015` | Manifest self-checksum | deterministic manifest policy implemented | Stage H |

## 2. Verified but intentionally unchanged

- **`PC-0005` (53 bibliographic discrepancies):** Stage 5.1 `BIBLIO-ADJUDICATED` annotations remain in the source records; no record auto-replaced. Publisher confirmation is still needed for 35 year/author mismatches and 18 low title-similarity cases.
- **`PC-0012`:** four faculty without publication records keep `NO_PUBLICATION_RECORD`; absence of records remains distinct from absence of research activity.
- **`PC-0014` / `FLD-RE-05`, `FLD-SE-07`:** both remain `PARTIAL`. No evidence was manufactured to make them `COMPLETE`. Five process-safety fields with `source_count: 0` retain their explicit gap markers.
- **`PC-0018`, `PC-0019`, `PC-0020`:** Klinkenberg equation left uncorrected (correct rejection), genuine contradictions preserved side by side, frozen manifest 1,093 intentionally unchanged.

## 3. Still open (carried forward, not resolved by fabrication)

1. 36 numeric claims and 9 mAb claims still lack page/table/section anchors — flagged, not upgraded.
2. 53 bibliographic discrepancies still require publisher/institutional confirmation.
3. 17 mappings rely on title-search author lists whose candidate DOI was never assigned — `ATTRIBUTION_SUPPORTED_WITH_QUALIFICATIONS`.
4. 10 mappings with no author-token match are now SECONDARY/UNVERIFIED; correct attribution unknown.
5. `FLD-RE-05` and `FLD-SE-07` content gaps remain.
6. `ISS-0001/0002/0005/0006/0008/0009` genuine contradictions remain; both sides retained.
7. 5 CrossRef-404 sources remain `DOI_NOT_VERIFIED` (doi.org resolves) — access/indexing limitation, not disproof.

## 4. Evidence discipline

No author, DOI, number, evidence anchor or faculty attribution was invented. No uncertain record was deleted. No status was upgraded without direct supporting evidence. Scientific contradictions were preserved on both sides. Editorial corrections (manifest policy, README, status annotations) are kept separate from scientific changes in the change log.

**Evidence:** `09_CATEGORY_B_ADJUDICATION.csv` (71 rows), `_g_changes.jsonl` (65 annotation changes), `_g1_apply.py`.
