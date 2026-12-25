# Iteration 146 — Canonical Research Question Status Semantics Review

**Status:** **READ-ONLY REVIEW COMPLETE.** Recommendation: adopt the evidence-relative synthesis definitions in §5, codified in a canonical release document (docs-only governed append). No file was modified except this report; no status assignment was changed; F-08 not started.
**Baseline:** `HEAD = b5ae9a1`, `CONTENT-RELEASE-1.12`; I137–I145 working-tree state preserved (verified before and after: 21 tracked modifications, HEAD unchanged).

## Scope and method

Read-only review of: release `STATUS_SEMANTICS.md` and `AUDIT_OVERLAY.json` (CONTENT-RELEASE-1.12), `Data/DATA_DICTIONARY.md`, canonical question/topic data and schemas (`Data/taxonomy/`, release copies, `Site/src/data/`), field-document usage (`Global_Research_Taxonomy/fields/`), validators/builders (`Scripts/validate_phase3.py`, `build_website_data.py`, `builder_text.py`), architecture/design documents, and the I145 report/presentation changes. Assignment-level checks were recomputed by script over all 406 questions, 248 topics, 67 field documents and release snapshots 1.1–1.12.

## Answers in brief

1. **What they represent:** `OPEN` / `PARTLY_ADDRESSED` are **evidence-relative field-synthesis judgements**, recorded in the register at Phase-1 synthesis time and frozen unchanged through releases 1.1–1.12. They judge scientific resolution *only as documented in this collection's sources and field synthesis at that time*.
2. **Concept type:** neither a pure documentation-coverage measure nor a timeless scientific-resolution verdict, and not a research-gap/opportunity assessment (none exists in the data model). The judgement and the documented evidence it was made from are inseparable in provenance — hence the required qualifier "as documented in this collection / at synthesis time".
3. **Formal definitions without contradiction:** **Yes** — §5 definitions are consistent with every structured check in §4. They must not be phrased as source-count rules, current-truth claims, or gap claims.
4. **Canonical documentation:** **Yes, necessary** — currently the only student-visible definitions live in the presentation layer (I50 hints, I145 Methodology), inverting the stated authority hierarchy (`DATA_DICTIONARY.md` §7: registries authoritative, website a read-only view). Minimum: `STATUS_SEMANTICS.md` stage append + `DATA_DICTIONARY.md` §3 rows (§6).
5. **Inconsistent assignments:** **None demonstrably inconsistent** with §5. 31 assignments cannot be positively re-derived from field-document text alone (§4), and one zero-source `Open` question is the weakest-provenance edge case; neither falsifies the definitions.

## Existing definitions and contradictions

| Source | Definition of question status |
| --- | --- |
| Release `STATUS_SEMANTICS.md` (1.12, Stages 1–17) | **None.** Zero occurrences of `question`/`OPEN`/`PARTLY`/`QST-`, despite its stated purpose (line 3): "prevent a status label from being mistaken for an audit outcome". |
| `AUDIT_OVERLAY.json` `status_semantics` | **None.** Four keys only: `COMPLETE`, `DOCUMENTED`, `VERIFIED_FACT`, `VERIFIED_WITH_QUALIFICATIONS`. |
| `Data/DATA_DICTIONARY.md` | §1 lists the codes with no meaning; §3 status-label table omits them entirely. |
| `DATA_AND_WEBSITE_ARCHITECTURE.md:25`; `GLOBAL_CHE_TAXONOMY_DESIGN.md:25` | Origin framing: "Unresolved-problem register"; "Precise unanswered question?" — scientific-resolution language, unqualified. |
| `RESEARCH_METHODOLOGY.md` | No definition (only generic deliverable/search-step mentions). |
| Field documents (interpretation layer, `DATA_DICTIONARY.md` §7) | De-facto usage: `OPEN` = unresolved in synthesis, kept distinct from known limitations/established findings (e.g. `FLD-TF-01`, `FLD-EN-01`); `PARTLY_ADDRESSED` = part documented via cited claims, remainder open (e.g. `FLD-MA-01` on `QST-MA-10`, `FLD-SE-07` on `QST-SE-32`). Census: 49 docs use open-vs-limitation framing; 2 docs say "now PARTLY_ADDRESSED" (`FLD-MA-01`, `FLD-MA-05`). |
| Website (`publicLabels.ts` since I50; I145 Methodology/legend/lede) | Presentation-layer gloss: status = what this collection documents; not proof of unsolved/gap. Consistent in intent with field usage, but it is *presentation*, not canonical definition. |
| Validators/builders | No enum validation of `status` anywhere in `Scripts/` (only text substitution `PARTLY_ADDRESSED`→"partly addressed", `builder_text.py:35,141-145`). `validate_phase3.py:74-75` checks only dangling `topic_id` (warning). |

**Contradictions/risks found:** (a) unqualified scientific language (architecture/design/field prose) vs collection-qualified public language — each literal reading contradicts the other layer; only the evidence-relative reading reconciles both. (b) Temporal prose ("now PARTLY_ADDRESSED", 2 docs) vs zero status flips across release snapshots 1.1–1.12: the register is frozen, so "now/currently" wording is unreliable and must not enter canonical definitions. (c) Presentation layer currently defines canonical semantics (authority inversion). (d) Near-name collision: field-document completeness `PARTIAL` (`STATUS_SEMANTICS.md:8`) vs question `PARTLY_ADDRESSED` — definitions must explicitly disambiguate. (e) Non-semantic hygiene (does not affect definitions): record keys are heterogeneous (60 records with `entity`, 74 with `kind`, 272 bare); `Data/taxonomy/questions.json` diverges from the 1.12 release copy in 13 records (0 status differences; the 12 resulting dangling source refs exist only in the working copy — the release/site copy resolves all refs).

## Evidence: what the assignments actually show

Executed over the 1.12 release register (= site copy, byte-equal records; `OPEN` 244, `PARTLY_ADDRESSED` 162, total 406):

- **Not a documentation-count rule:** sources per question — `OPEN`: 0×1, 1×115, 2×103, 3×23, 4×2 (mean 1.63); `PARTLY_ADDRESSED`: 1×63, 2×80, 3×18, 5×1 (mean 1.74). Distributions overlap almost completely; topic-claim means are identical (0.07). A pure "documentation degree = count" definition is falsified.
- **Per-question judgement, not topic coverage:** 92 of 248 topics contain both statuses; topic ↔ question linkage is otherwise perfectly consistent (406/406 listed, 0 mismatches, 0 dangling topics, 0 duplicate IDs, 0 empty statements).
- **Field-document provenance:** 227/244 `Open` and 148/162 `Partly addressed` are mentioned by ID in the parent field document, but only 56 `Open` / 51 `Partly` have the code adjacent to the ID (the rest are listed with claim citations, status carried by the register entry). 17 `Open` + 14 `Partly` are not mentioned by ID at all.
- **Frozen assignments:** 0 status flips for any question across release snapshots 1.1, 1.2, …, 1.12 on disk; `Data/taxonomy/`, 1.12 release and site copies agree on all 406 statuses.
- **Edge case:** `QST-BI-53` (`OPEN`, TOP-BI-33) is the sole zero-source question in every copy.

## Recommended precise definitions

Canonical-ready text (fits the existing `STATUS_SEMANTICS.md` Label/Meaning/Does-NOT-mean table; "synthesis" = the field synthesis recorded in the release):

| Label | Meaning | Does NOT mean |
| --- | --- | --- |
| Question `status: OPEN` | The field synthesis recorded this question as unresolved **on the evidence documented in this collection at synthesis time**: no answer to the specific question is documented in its linked sources / field synthesis (linked sources may frame the topic without answering it). Documented limitations and established findings are claims, not questions, and are kept distinct. | Unsolved in the wider literature today; a validated research gap; novel or thesis-suitable; "no sources exist" (243/244 `Open` questions have sources). |
| Question `status: PARTLY_ADDRESSED` | The field synthesis recorded **part of an answer documented in this collection** (linked sources / claims cited in the field synthesis), with **no complete resolution recorded in this collection**; the remainder, as documented at synthesis time, remained open. | A quantified proportion answered; more sources than `OPEN` (distributions overlap — never re-derive from counts); the remainder is a validated gap; complete resolution does or does not exist outside this collection. |
| (axis note) | All 406 questions are equally *represented*; status classifies only the synthesis judgement above. It teaches nothing about representation, importance, novelty or opportunity. Distinct from field-document `PARTIAL` (documentation completeness of a field document). | — |

## Consistency test against existing assignments (Q5)

- **Consistent:** all `PARTLY_ADDRESSED` have ≥1 source (a documented part requires documented evidence); all statuses agree across working/release/site copies and across releases 1.1–1.12; topic linkage is intact; field-document usage (distinct-from-limitations framing in 49 docs; explicit partly-reasoning in `FLD-MA-01`, `FLD-SE-07`) matches §5.
- **Edge case, not a contradiction:** `QST-BI-53` (`OPEN`, zero sources) satisfies "no answer documented" vacuously; its registration rests on topic/source context only — weakest provenance in the register. Recommend a future provenance note, not a status change.
- **Unverifiable from text alone (epistemic boundary):** the 31 ID-unmentioned and 268 ID-only-mentioned assignments cannot be positively re-derived without repeating an expert synthesis. That would be a new scientific assessment, expressly out of scope here; §5 defines the *recorded* judgement, whose provenance for these records is the register entry itself (authored in the Phase-1 domain registries, cf. `Scripts/archive/merge_phase1_registries.py`). No assignment was found that contradicts §5 on structured evidence.

## Recommended canonical documentation update

**Necessary, minimal and docs-only as step 1:** (1) append a Stage-18 section to release `STATUS_SEMANTICS.md` containing the §5 table (append-only precedent: Stages 5.3, 13–17; governed manifest re-hash per I88/I92/I97 workflow — do not edit frozen 1.12 in place outside that workflow); (2) add the two rows, plus the `PARTIAL` disambiguation, to `Data/DATA_DICTIONARY.md` §3 and a meaning clause in §1. **Optional step 2 (owner decision D2):** add `OPEN`/`PARTLY_ADDRESSED` keys to `AUDIT_OVERLAY.status_semantics` for machine consumers (the builder already copies this map to `audit_semantics.json`). No schema field, code value or assignment change is required or proposed; adding a definition field to `questions.json` records is explicitly *not* recommended (would churn all 406 records for zero semantic gain).

## Owner decisions required

- **D1 — Adopt the evidence-relative synthesis definition (§5)?** Recommended: yes. Alternatives: a purely scientific-resolution definition would contradict the frozen, collection-bounded provenance and the I50/I61/I145 public gloss; a documentation-count definition is falsified by the distributions above. Rejecting §5 entails a re-synthesis/reassignment project (new scientific work), not a wording tweak.
- **D2 — Codification path:** docs-only (`STATUS_SEMANTICS` stage + `DATA_DICTIONARY`) now, with or without the optional `AUDIT_OVERLAY` keys.
- **D3 — Temporal qualifier:** confirm "at synthesis time / as documented in this release" (recommended) so future field-doc amendments cannot silently re-date frozen statuses.
- **D4 — Optional follow-ups (not prerequisites):** status-enum validation in `validate_phase3.py`; replacing "now PARTLY_ADDRESSED" prose (`FLD-MA-01`, `FLD-MA-05`) at their next governed amendment; reconciling the `Data/taxonomy` 13-record divergence and record-key heterogeneity; a provenance note for `QST-BI-53`.

## Exact implications for future releases

1. Next release appends the Stage-18 `STATUS_SEMANTICS` section (with manifest re-hash) and updates `DATA_DICTIONARY.md` §1/§3; release copies of field documents are unchanged by this step.
2. Any future status *change* requires documented re-synthesis evidence (new claims/sources in the field synthesis) recorded in that release's semantics stage — statuses must never change by presentation-layer inference (e.g. source-count thresholds).
3. Website wording (I145 Methodology/hints/legend) should then be aligned verbatim to the canonical text at the next presentation touch; no student-facing change is expected, only provenance of the definition moves from presentation to canonical.
4. Downloads inherit the definition via `DATA_DICTIONARY` (codes unchanged; no download format change).
5. If D4 is approved, enum validation and the working-copy reconciliation are separate governed amendments with their own evidence assessments.
6. F-08 may proceed on presentation grounds without waiting for D1–D3, provided it does not restate question-status semantics beyond the I145 gloss; any F-08 wording touching status should quote I145 until D1 is decided.

## Limitations

This review defines the *recorded* semantics from documents, register structure and release history; it does not re-perform the underlying expert synthesis and therefore cannot certify any individual assignment as scientifically correct today — only that none contradicts the proposed definitions on available structured evidence. Release snapshots before 1.1 (Phase-1 working files) were not available on disk, so pre-freeze status evolution (reflected in "now PARTLY" prose) could not be reconstructed.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); 21 tracked modifications (all pre-existing I137–I145); no canonical data, schema or assignment file touched.
- Untracked: this report only (350-line baseline at review start → 357 `git status --porcelain -uall` lines after adding this file).
- No commit, push, deployment, or F-08 work. Await owner decisions D1–D4.
