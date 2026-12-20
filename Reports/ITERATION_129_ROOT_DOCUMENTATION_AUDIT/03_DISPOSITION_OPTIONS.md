# 03 — Disposition Options

## Per-document option comparison

| Doc | REMOVE | ARCHIVE | CONSOLIDATE | RETAIN at root |
|---|---|---|---|---|
| DECISIONS | Loses Q1/Q2 escalation record + D-13 rationale (9 KB saved) | **Preserves provenance; root stops implying it's the live register** | Operative principles already restated live — nothing to move | Misleading: reads as current open-question tracker; §5 log convention never operated |
| FACULTY PLAN | Loses unique count-reconciliation + source inventory | **Preserves handoff verification record** | Mapping rules already superseded by I66–71 governance docs | "Planning stage" banner at root invites misreading as pending work |
| MASTER PLAN | Loses founding plan (phase gates, boundaries) | **Preserves constitution; 1-line ref update needed** | §4 D1 standard already carried by Architecture doc | Dated 2026-12-12 starting state presented as current root guidance |
| RISKS & QC | Loses risk-register rationale | **Preserves rationale; successors already carry operative rules** | §§5–6 already binding in EVIDENCE_AUTHORITY_POLICY — consolidation = duplication | Duplicates live policy docs while describing superseded procedures |

No document meets REMOVE (each has unique, un-duplicated provenance residue — §02).
No document merits CONSOLIDATE (every still-operative fragment already lives in a maintained
successor: methodology/architecture for principles, EVIDENCE_AUTHORITY_POLICY + vocabularies
for standards, CI/CONTRIBUTING for procedures). RETAIN fails the same test for all four:
current location asserts operative status none of them holds.

## Root hierarchy assessment (bounded, per brief Step 4)

Root today: README + 4 live docs (CHANGELOG, CONTRIBUTING, DATA_AND_WEBSITE_ARCHITECTURE,
GLOBAL_CHE_TAXONOMY_DESIGN, RESEARCH_METHODOLOGY — README-linked) + 4 planning docs +
3 LICENSE/NOTICE files. The navigation problem is real but narrow: live vs planning-era
guidance is indistinguishable by location or naming, and the four planning docs even
cross-reference each other as if current (Master Plan's "Supporting design documents" list).
Archiving the four as one cluster fixes exactly this without any broader redesign:
root then contains only operative guidance + licenses, and the planning cluster remains
one `git log`/folder hop away. No other root-document changes are warranted by evidence.
