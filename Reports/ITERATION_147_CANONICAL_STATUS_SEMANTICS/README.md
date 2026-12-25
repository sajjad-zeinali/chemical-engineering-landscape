# Iteration 147 — Canonical Status Semantics Codification

**Status:** **COMPLETE (documentation only).** The I146 evidence-relative definitions are now codified in the canonical release documentation. No application/builder code, question/topic data, or status assignment was changed. F-08 not started.
**Baseline:** `HEAD = b5ae9a1`; 21 pre-existing tracked modifications (I137–I146) preserved.

## Approved decisions applied

- **D1:** Adopt evidence-relative field-synthesis definitions of `OPEN` / `PARTLY_ADDRESSED`.
- **D2:** Codify in canonical documentation (`STATUS_SEMANTICS.md` + `DATA_DICTIONARY.md` §3).
- **D3:** Temporal reference is the **Phase-1 synthesis point** (statuses frozen at Phase-1 synthesis; they describe resolution only as documented in this collection at that historical point).
- **D4:** Optional follow-ups deferred (enum validation, "now PARTLY" prose cleanup, working-copy reconciliation, `QST-BI-53` provenance note) — none performed.

## Exact canonical definitions added

In `Data/Releases/CONTENT-RELEASE-1.12/STATUS_SEMANTICS.md`, new appended section **"Stage 18 semantics (CONTENT-RELEASE-1.12 amendment, Iteration 147)"**:

> - Research-question `status: OPEN` (questions.json): the Phase-1 field synthesis recorded this question as unresolved on the evidence available and documented in this collection at that time: no answer to the specific question is documented in its linked sources / field synthesis (linked sources may frame the topic without answering it). Documented limitations and established findings are claims, not questions, and are kept distinct.
> - Research-question `status: PARTLY_ADDRESSED` (questions.json): the Phase-1 field synthesis recorded part of an answer documented in this collection (linked sources / claims cited in the field synthesis), with no complete resolution recorded in this collection; the remainder, as documented at synthesis time, remained open.
> - Both statuses are evidence-relative field-synthesis judgements frozen at the Phase-1 synthesis point. They describe resolution only as documented in this collection at that historical point. Neither status measures source count or documentation volume (the two statuses' source-count distributions overlap), validates an active scientific research gap, or necessarily describes the current state of scientific knowledge. `PARTLY_ADDRESSED` is a research-question status and is distinct from field-document `PARTIAL` (documentation completeness), defined above.
> - Scope limit: documentation only. No question record, status assignment, topic link or source link was changed; the 244 `OPEN` / 162 `PARTLY_ADDRESSED` assignments of CONTENT-RELEASE-1.12 stand as recorded.

In `Data/DATA_DICTIONARY.md` §3 (Status labels), two rows inserted immediately after the `COMPLETE`/`PARTIAL` field-document row:

> | `OPEN` | Research question | Phase-1 synthesis recorded the question as unresolved on the evidence available and documented in this collection at that time; no answer to the specific question is documented in its linked sources/field synthesis. Not a statement of current scientific unresolvedness, a validated research gap, or absence of sources |
> | `PARTLY_ADDRESSED` | Research question | Phase-1 synthesis recorded part of an answer documented in this collection, with no complete resolution recorded there; the remainder remained open as documented at synthesis time. Not a quantified proportion, not more sources than `OPEN`, and not a validated gap. Distinct from `PARTIAL` (field-document completeness, above) |

## Files and sections changed

| File | Change |
| --- | --- |
| `Data/Releases/CONTENT-RELEASE-1.12/STATUS_SEMANTICS.md` | Appended Stage 18 (+7 lines; sha256 `223d3ab8…` → `7036b8e6…`, 17,217 → 18,824 bytes). Prior Stages 1–17 byte-unchanged (append-only). |
| `Data/DATA_DICTIONARY.md` | §3: two rows added (+2 lines). No other section touched. |
| `Data/Releases/CONTENT-RELEASE-1.12/RELEASE_MANIFEST.json` | Integrity pair only: `files[]` entry for `STATUS_SEMANTICS.md` (bytes/sha256) updated — the sole diff hunk (2 lines). LF/indent-2 round-trip verified before rewriting. |
| `Data/Releases/CONTENT-RELEASE-1.12/MANIFEST_SELF_SHA256.txt` | Self-hash updated to the new manifest hash (`770d5468…`). |
| `Site/src/data/meta.json` | Derived-integrity sync only: `release_manifest_sha256` updated to the new manifest hash (1 field). This is the exact value the builder computes (`Scripts/build_website_data.py:383`); no other field (including `generated`) touched, builder not run. |

The manifest-pair + meta sync follows the governed-amendment precedent (I88/I92/I97, e.g. `Reports/ITERATION_97…/evidence/apply_amendment.py`) and is demonstrably necessary: `verify_release_manifest` (`Scripts/release_counts.py:128-173`) fails if the `files[]` hash, the self-sha file, or the website-meta recorded hash diverge. Historical records of the old hash (`Data/Transfer/CONTENT-RELEASE-1.12_MANIFEST.json`, prior reports, `public_copy.internal_manifest_sha256`) are transfer provenance snapshots and were deliberately left unchanged.

## AUDIT_OVERLAY decision

**Unchanged (sha256 `adcda443…`, git-clean).** No existing structure requires a corresponding update: `AUDIT_OVERLAY.status_semantics` is the audit-overlay vocabulary (field completeness, trend, claim audit outcomes) copied verbatim into the derived `audit_semantics.json`; research-question `status` is a register field, not an overlay judgement, and no builder/validator reads question semantics from the overlay. Adding `OPEN`/`PARTLY_ADDRESSED` keys would be a gratuitous data change (with its own manifest cascade and derived-data churn) contrary to the brief. If a future machine consumer needs the vocabulary, it can be added by a further governed amendment.

## Consistency and validation results

- **Text consistency (scripted checks, 12/12 PASS):** Stage-18 heading, both Phase-1 definitions, frozen-at-Phase-1 qualifier, "neither measures source count", "validates an active scientific research gap" denial, "current state of scientific knowledge" denial, `PARTIAL` disambiguation and 244/162 counts present in `STATUS_SEMANTICS.md`; both §3 rows and the `PARTIAL` disambiguation present in `DATA_DICTIONARY.md`. Wording in the two documents is mutually consistent and matches I146 §5 / the brief's semantic requirements verbatim in substance.
- **Schema/data unchanged:** `git diff` empty for `questions.json`/`topics.json` (working, release and site copies), `AUDIT_OVERLAY.json`, and all application/builder files as touched by I147; question counts recomputed from the release register: `OPEN` 244, `PARTLY_ADDRESSED` 162 (unchanged).
- **Release integrity:** `python Scripts/regression_current.py` → **27 checks, 27 passed, 0 failed**, including R00b "release files verify against RELEASE_MANIFEST" under the new hashes and R08c (meta release identity). This is the lightweight documentation validation appropriate to a docs-only change; no production build was run (no application, builder or rendered-data inputs changed — `meta.json`'s changed field is not rendered by any page).
- **Diff minimality:** semantics append is purely additive; manifest diff is the single `STATUS_SEMANTICS.md` entry; dictionary diff is the two inserted rows.

## Preservation confirmation

All 21 pre-existing tracked modifications (I137–I145) remain modified and untouched by I147 (I147 did not edit `questions/index.astro`, `fields/[id].astro` or any other previously modified file); I146 report untouched. No canonical data, schema or assignment file changed; no validator, builder, UI or prose was modified; no reconciliation of working copies performed.

## Final Git state

- `HEAD` unchanged (`b5ae9a1`); no commit, push, staging, deployment, or history operation. Temporary manifest-helper script (in `%TEMP%`) was deleted after use.
- Tracked modifications: **26** = 21 pre-existing + 5 I147 files listed above.
- Total `git status --porcelain -uall` lines: 363 = 26 modified + 337 untracked (336 pre-existing + this report). All unrelated untracked files preserved.

**Stop condition:** implementation and validation complete. Await explicit approval before commit, push, deployment, or the next iteration.
