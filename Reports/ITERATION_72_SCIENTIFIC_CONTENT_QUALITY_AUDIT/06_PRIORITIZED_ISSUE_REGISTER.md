# 06 — Prioritized issue register

Severity: **P0** false/misleading · **P1** major impairment · **P2** meaningful weakness · **P3** minor. "Existing evidence?" = correctable without new sources/mappings.

| ID | Sev | Finding | Affected content | Correction | New evidence? | Confidence |
|---|---|---|---|---|---|---|
| EDU-C1 | P1 | 16 methods hollow: 3–7-word scope phrases, no vocab explanation, fragment/absent panels; MTH-053 definition is a limitation phrase | MTH-035,036,037,038,039,040,041,043,044,045,046,047,048,049,050,053 | Complete entries from field-doc passages (tier-3 provenance model) | No (passage mining) | High |
| FAC-C1 | P1 | Title-match faculty links labelled DIRECT_PRIMARY/High (168/168; High 139); 20 faculty with empty primary_fields unexplained | All primary_fields; UT-001,003,009,010,011,026,033,035, SUT-001,005,006,007,012,025,027,029,030, AUT-021,024,027 | Relabel strength/confidence to rationale; render empty-primary note | No (relabel only) | High |
| SRC-C1 | P1 | PS fields show 0 inline sources despite COMPLETE + 7–13 backed sources | FLD-PS-01,02,03,05,06 (0 SRC); FLD-PS-04 (1) | Surface claim-linked sources on field pages; align count note | No (surfacing) | High |
| TOP-C1 | P1 | Topic descriptions median 151 chars, noun-list stubs; no why/how/trade-off | 248 topics (all TOP-*) | Domain-batched enrichment from field §§B/C/G, no-new-claims rule | No (passage mining) | High |
| STD-C1 | P2 | Binary COMPLETE (63/67) opaque vs 0–2 inline sources, grab-bag scopes | FLD-PI-08, FLD-BI-06, FLD-PS-01…06, FLD-MA-07 et al. | Subfield evidence chips from existing per-subfield gap claims | No | High |
| EDU-C2 | P2 | Dual explanation systems render inconsistently; fragments lack core_definition/operating_principle by construction | 28 promoted vs 34 vocab payloads; 16 fragments | Converge panel type + explicit depth label per method | No (with EDU-C1) | High |
| DIF-C1 | P2 | Subfield slugs ("single-phase") + one-line scopes fail to differentiate confusable neighbours | fields.json indicative_subfields (67 fields); pairs RE-04/BI-02, TF-04/RE-02/07, PS-01/06/02, EM-01/05+PS-04/07, SE-04/EN-05 | Display names + boundary one-liners from §A prose | No | High |
| DIF-C2 | P2 | "candidate MTH addition" workflow jargon on student pages, unnamed methods | FLD-MA-01…08 §D, FLD-PS-07 §D | Register minimal entries from existing passages OR demote to prose (owner pick) | No | High |
| CLAR-C1 | P2 | Same term at multiple levels unlinked (distillation FLD-SE-01/PRC-003…); triple-explained methods drift | PRC-001…010, TEC vs FLD pairs | Cross-link sentences from field docs; single-source definition sentence | No | Medium-high |
| EVD-C2 | P2 | HIGH confidence conflates extraction fidelity with evidence strength on snippet/vendor-sourced claims (~23 sampled) | e.g. CLM-RE00002/03/09–11, CLM-PS00014/16/66, CLM-PI00088/89/98 | Legend/semantics fix: fidelity vs strength distinguished | No | Medium-high |
| DEN-C1 | P2 | Cement CO₂ denominators juxtaposed unreconciled (~4% fossil vs ~8% global) | FLD-PI-08 §B.4 (CLM-PI00136/37) | Denominator gloss per figure | No | High |
| TREND-C1 | P2 | Assessments thin (no watch-points); TRD-0017 lumps two signals, vacuous maturity label | TRD-0001…0022; esp. TRD-0017 | Watch-points from cited sources; split/relabel TRD-0017 | No | Medium-high |
| CON-C1 | P2 | Stale superseded-gap text: PI-08 §A pulp "not populated" vs §C closed | FLD-PI-08 §A vs §C/H | Update §A sentence to closed-gap status | No | High |
| CON-C2 | P2 | Three incompatible claim_count definitions described; notes contradict counts (counts verified correct 66/67) | FLD-PI-08 notes, FLD-MA-07 footer vs TF/BI definition | Standardise note text to distinct-in-doc; fix MA-07 footer (11→19 basis) | No | High |
| ED-01 | P3 | 12 orphan claims unreachable from field docs | CLM-BI00018/19, CLM-BI00193–200, CLM-EN00103, CLM-PS00053 | Cite in docs or move to visible register | No | High |
| ED-02 | P3 | 7 sources year-less; ~60 verification_status variants | SRC-RE0001/02/03/32/35/44/54 + registry-wide | Prospective normalisation; fill years from records on hand | Partly (metadata lookup) | High |
| ED-03 | P3 | FLD-EN-04 claim_count 7 vs 6 distinct cited | FLD-EN-04 frontmatter | Correct count (covered by CON-C2 batch) | No | High |
| ED-04 | P3 | topics.json duplicates 9 domain files identically (248 dups, 0 diffs) | Data/taxonomy/topics*.json | Generate union at build; keep single source | No | High |
| ED-05 | P3 | Unglossed acronyms beyond 51-term gloss set (SX, DAO, BAT, GANEX, HLB…) | FLD-PI-08, FLD-MA-07 §B etc. | Opportunistic tier-3-style gloss extension during other batches | No | Medium |
| ED-06 | P3 | PRC/APP records bare id+name (0 definitions/sources) | PRC-001…010, APP-001…009 | Minimal harvested definitions or explicit "tag only" label (with CLAR-C1) | No | High |

**Explicit non-findings (closed, no action):** 15 source-less claims = legitimate gap records (ISS-0011) · topics↔questions integrity clean · faculty publication counts exact · field_status md↔json consistent · Site topics 248 distinct (no student duplication) · trends quantitative restraint correct.
