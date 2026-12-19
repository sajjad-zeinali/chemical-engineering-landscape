# 03 — Faculty evidence recalibration (FAC-C1)

## Governance model as found (before changing anything)

- `DATA_DICTIONARY.md` + `FACULTY_DATA_INTEGRATION_PLAN.md`: `evidence_strength` codes listed; plan glosses `DIRECT_PRIMARY` as "publication with DOI/full text".
- Release `STATUS_SEMANTICS.md` Stage 8 (authoritative): PRIMARY "rests on publication-title match(es)… usually with declared/core-area corroboration… this evidences a matching publication, not by itself a sustained current research programme."
- Site `publicLabels.ts` displayed DIRECT_PRIMARY as "Direct primary link" — the misleading surface. Faculty pages already showed per-link signals (Iteration 61) but badges asserted High per recorded confidence.

Conclusion: the *code* semantics were already documented honestly internally; the *display* overstated them. Schema has no derivation-qualified strength code, and tier↔strength invariant (every PRIMARY = DIRECT_PRIMARY; verified 0 inconsistencies in prior audits) is part of the governance model. Smallest compatible correction: honesty at display layer + derived `display_confidence`, canonical records untouched. A canonical code change would be a governance-semantics decision for the owner (recommendation §09).

## Lineage reconciliation (Iteration 72 counted the frozen root copy)

| Lineage | Primaries | High | Direct-primary |
|---|---|---|---|
| Root `Data/faculty/faculty.json` (Phase-3 frozen; builder does **not** read) | 168 | 139 | 168 |
| **Release 1.11 (website-authoritative)** | **149** | **78** | **149** |

19 root primaries were retiered to SECONDARY in release corrections (secondaries 196→215; links total 488 in both). Empty-primary faculty: 20 (root) / **26 (release)**. All I73 display changes apply to the release lineage students actually see. Full before/after per link: `faculty_recalibration_register.csv` (149 rows).

## The rule (derived website view only)

For PRIMARY links with rationale *publication-title match* (case-insensitive; builder sanitisation capitalises rationale downstream — hardened after review):
- Displayed **High** retained iff signals show (≥2 title hits AND ≥1 of core/declared) OR (exactly 1 hit AND core AND declared).
- Otherwise displayed confidence capped at **Medium** (recorded Medium/Low unchanged).
- SECONDARY/OCCASIONAL unchanged (their strengths already match rationale classes: CORROBORATED/SINGLE_SECONDARY, INFERRED/INSUFFICIENT).

Signal combos in release primaries (hits, core, declared, recorded conf): (1,T,T,M)×41 · (1,F,T,M)×25 · (1,T,T,H)×24 · (2,T,T,H)×21 · (1,T,F,H)×13 · (2,F,T,H)×6 · (3,T,T,H)×5 · (2,T,F,H)×4 · (1,T,F,M)×4 · (3,T,F,H)×3 · (2,F,F,H)×2 · (2,T,T,M)×1.
**Capped: 15** = (1,T,F,H)×13 + (2,F,F,H)×2 → displayed Medium. IDs: AUT-001/EN-03, AUT-011/EM-01+TF-06, AUT-013/SE-05, AUT-014/EN-02, AUT-018/PS-04, AUT-019/MA-06, AUT-025/EN-07, SUT-017/RE-02, SUT-018/MA-04+RE-02, SUT-023/MA-04, UT-031/EM-01+PS-04, W-AUT-016/SE-04.

Implementation: `Scripts/build_website_data.py` `_display_confidence()` (additive `display_confidence` on derived links + embedded arrays; link-table signals joined from embedded arrays since link records carry none). Verified identical results in both views (15 downgrades each; CSV/JSON downloads carry both `confidence` and `display_confidence`). Canonical-field integrity check: release-vs-derived diffs limited to pre-existing sanitisation (rationale capitalisation) + I71 superseded-evidence filtering; confidence/evidence_strength/tier identical on all 488 links.

## Empty primary_fields

26 release faculty (UT-001,003,009,010,011,026,027,033,035; SUT-001,005,006,007,012,013,015,019,022,025,027,029,030,031; AUT-021,024,027) now render a dedicated "No primary field mapping recorded" panel stating no field met the primary derivation, that lower tiers rest on weaker recorded evidence, and that absence is not a judgement and nothing was inferred. Verified rendered (UT-001, desktop a11y tree + mobile viewport). No faculty record, tier, or publication link changed.
