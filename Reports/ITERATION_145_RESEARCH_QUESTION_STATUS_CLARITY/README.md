# Iteration 145 — Research Question Status Clarity (F-07)

**Status:** **F-07 COMPLETE** — a compact shared explanation of `Open` / `Partly addressed` now appears at the first meaningful appearance of question-status badges (Explorer legend, question-page lede, field/topic/evidence sections) and in a new Methodology definition. Status names, codes, assignments, filters and counts are unchanged. Assumption (see Canonical definitions): the wording adopts the already-published public-layer semantics ("recorded in this collection"), qualified so the label alone never proves a problem is unsolved or a validated gap.
**Baseline:** `HEAD = b5ae9a1` (`b5ae9a1f394bb6498fe366f09f510f2825cb2da9`), `CONTENT-RELEASE-1.12`; I137–I144 preserved. No commit, push, publish or deploy.

## Initial Git state

- Branch `main...origin/main`; `HEAD = b5ae9a1` as expected.
- 16 modified tracked files (I137–I144 work: `Scripts/build_website_data.py`, `Site/public/downloads/publications.csv/.json`, `EducationalPanel.astro`, `BaseLayout.astro`, `compare/index.astro`, `faculty/[id].astro`, `faculty/index.astro`, `fields/[id].astro`, `guides/[slug].astro`, `guides/index.astro`, `index.astro`, `publications/[id].astro`, `questions/index.astro`, `taxonomy/index.astro`, `compare.ts`); 350 `git status --porcelain -uall` lines (334 untracked pre-existing/iteration-report paths).

## Canonical status definitions

Only two statuses exist in the 406-question register (`Data/taxonomy/questions.json` = `Site/src/data/questions.json`): `OPEN` (244) and `PARTLY_ADDRESSED` (162). No other status occurs.

| Source | What it says about question status |
| --- | --- |
| `questions.json` (canonical + release 1.12 copy) | Codes only (`status` field); no definition field. |
| `Data/DATA_DICTIONARY.md` §1/§3 | Lists `OPEN`/`PARTLY_ADDRESSED` in the entity table; the §3 status-label table omits them — no meaning given. |
| Release `STATUS_SEMANTICS.md` (1.12) + `AUDIT_OVERLAY.json` `status_semantics` | No question-status definition (overlay defines only `COMPLETE`, `DOCUMENTED`, `VERIFIED_FACT`, `VERIFIED_WITH_QUALIFICATIONS`). |
| `DATA_AND_WEBSITE_ARCHITECTURE.md:25`; `GLOBAL_CHE_TAXONOMY_DESIGN.md:25` | Origin framing: "Unresolved-problem register"; "Precise unanswered question?" — a scientific, not a documentation, framing. |
| Field Markdown (`Global_Research_Taxonomy/fields/`, the interpretation layer per `DATA_DICTIONARY.md` §7) | Usage pattern: `OPEN` = question judged unresolved in the synthesis, kept distinct from known limitations/established findings (e.g. `FLD-TF-01` on `QST-TF-02`; `FLD-EN-01`: "genuine open/unresolved questions, distinct from the known engineering limitation"). `PARTLY_ADDRESSED` = part documented by cited claims in the synthesis, remainder unresolved (e.g. `FLD-MA-01` on `QST-MA-10`: morphology windows documented [CLM-MA00105/106], reliable χ still open [CLM-MA00104]; `FLD-SE-07` on `QST-SE-32`). 227/244 `Open` and 148/162 `Partly addressed` questions are mentioned by ID in their parent field document; 28 field documents explicitly code `PARTLY_ADDRESSED`, 23 code `OPEN`. |
| Public layer (`Site/src/lib/publicLabels.ts` hints since I50; Explorer legend and question-page lede/panel since I61; I136 F-07 audit) | Existing published gloss: status describes "how far this collection documents an answer … in this collection", with "check the linked sources" and "not a validated research gap" qualifications. |

**Distinguishing the four concepts:** (1) *Representation* — all 406 questions are represented regardless of status; status is not a representation flag. (2) *Documentation degree* — status reflects a qualitative synthesis judgement (part / no answer documented in the collection's sources and field synthesis), **not** a countable documentation volume: `source_ids` per question overlap almost completely (`OPEN` mean 1.63, range 0–4; `PARTLY_ADDRESSED` mean 1.74, range 1–5), topic-claim means are identical (0.07 each), and 92 of 248 topics contain both statuses. (3) *Scientific resolution* — the field synthesis judged resolution against its consulted sources at writing time; that judgement is dated and collection-bounded, so the label today is not proof of current scientific unresolvedness. (4) *Established research opportunity* — the data model contains no validated-gap/novelty assessment for any question; neither label establishes one.

**Ambiguity and assumption.** No canonical release document defines these codes, and the origin (scientific-synthesis) and public (collection-documentation) framings coexist. I145 therefore implements only the already-published, conservative public semantics — "status recorded in this collection … check the linked sources … not proof of an unsolved problem or validated gap" — which is supported by the field-document evidence above (partly = a documented part in the synthesis) and by the brief's Part B direction. It invents no classification and changes no assignment. **Residual owner decision (future release, out of scope here — canonical data changes were prohibited):** codify this definition in `DATA_DICTIONARY.md` §3 / release `STATUS_SEMANTICS.md`, or replace it if the owner intends a purely scientific-synthesis semantics. If the latter, the new wording still does not overclaim ("recorded in this collection; check the sources"), but the Methodology definition should be revisited.

## Audit findings

- Explorer (`questions/index.astro`) already had a legend bullet, but it did not state per-status meaning in plain language nor explicitly deny "unsolved / validated gap" for the status itself (the preceding bullet covers registered-question wording).
- Question detail (`questions/[id].astro`) lede said "check the linked sources before treating it as an open problem" — awkward/wrong for `Partly addressed` — while the Research-context panel already (correctly) said the label "describes how far this collection documents an answer" (unchanged).
- Field pages (`fields/[id].astro`), topic pages (`topics/[id].astro`) and the Evidence explorer (`evidence/index.astro`) rendered status badges with **no explanation at all** at first appearance; the field heading reads "Open research questions" over lists that include `Partly addressed` items.
- Question badges everywhere are plain `Badge` components, so the `STATUS_LABELS` hints in `publicLabels.ts` were not surfaced for questions (they do flow to Compare via `statusInfoFor`).
- Methodology defined claim/faculty/DOI statuses but had no research-question status definition.
- Compare already caveats questions (`compare.ts`: "check the linked sources below before treating this as an open problem", I144) — consistent, retained.
- Guides templates/bodies contain no question-status labels (grep: no `Partly addressed` in guides); Search renders no question-status badge (lands on the question page); shortlist shows titles only.

## Exact files changed

1. `Site/src/lib/publicLabels.ts` — `OPEN` / `PARTLY_ADDRESSED` hints only (labels/classes unchanged).
2. `Site/src/pages/questions/index.astro` — Explorer legend status bullet (one hunk; the pre-existing I137 script hunk in the working tree is untouched).
3. `Site/src/pages/questions/[id].astro` — lede closing clause only.
4. `Site/src/pages/fields/[id].astro` — one muted note under the `#open-questions` heading (one hunk; pre-existing I138 hunks untouched; heading/id unchanged).
5. `Site/src/pages/topics/[id].astro` — one muted note under "Research questions".
6. `Site/src/pages/evidence/index.astro` — one muted note in the questions section.
7. `Site/src/pages/methodology/index.astro` — new `#question-status` definition (counts computed from `questions.json`), nav link, footer clause.
8. `Reports/ITERATION_145_RESEARCH_QUESTION_STATUS_CLARITY/README.md` — this report.

No changes to canonical data (`Data/taxonomy/questions.json`, release copy, `Site/src/data/questions.json` all untouched), status assignments, filters, builder scripts, downloads, compare, faculty or taxonomy code.

## Before / after wording

| Context | Before | After |
| --- | --- | --- |
| Explorer legend | "Status describes how far this collection documents an answer: Open (244 questions) or Partly addressed (162). Always check the linked sources before treating a question as an open problem." | "Status is the status recorded in this collection: Open (244 questions) means the collection records no answer yet; Partly addressed (162) means it documents part of an answer. Neither label by itself proves a problem is unsolved in the wider literature or is a validated research gap — check the linked sources. What these labels mean →" (link to `methodology/#question-status`) |
| Question page lede | "…check the linked sources before treating it as an open problem." | "…check the linked sources before treating it as an unsolved problem or a validated research gap." (applies to both statuses; badge + "in this collection" lead unchanged) |
| Field / topic / evidence first appearance | (badges with no explanation) | "Badges show the status recorded in this collection — Open or Partly addressed. Neither label by itself proves a problem is unsolved or a validated research gap. What these labels mean →" |
| Methodology (new) | (no definition) | "Research-question status is the status recorded for that question in this collection, based on the sources and field synthesis documented here. It describes what this collection documents — it is not, by itself, proof that the problem is unsolved in the wider literature, a validated research gap, or a suitable thesis topic. … Open (244) — this collection records no answer … yet. Partly addressed (162) — … document part of an answer; no complete resolution is recorded in this collection. The status names and Explorer filters are unchanged…" |
| `publicLabels` hints | Open: "This collection documents no answer yet. Check the linked sources before treating the question as an open problem." Partly: "The collected sources document part of an answer; the question is not fully resolved in this collection." | Open: "Recorded in this collection with no documented answer yet. By itself this does not prove the problem is unsolved or a validated research gap — check the linked sources." Partly: "This collection documents part of an answer; a complete resolution is not recorded in this collection. By itself this does not prove the remaining problem is unsolved or a validated research gap — check the linked sources." |

## Public contexts reviewed

Explorer (changed), individual question pages (changed lede; panel sentence reviewed/kept), field pages (changed), topic pages (changed), Evidence explorer (changed), Methodology (definition added), Compare (reviewed — existing caveat retained; updated hint flows through `statusInfoFor`; spot-check passed), Search (no status badge rendered), Guides (no question-status labels), Home/Taxonomy/Faculty/Shortlist (no question-status badges — `questionStatusLabel` occurs only in the five pages above plus Compare). All contexts now use the same sentence-level semantics; no evidence/publication status labels were touched.

## Status-filter and count preservation

- Counts recomputed from the untouched `questions.json`: `OPEN` 244, `PARTLY_ADDRESSED` 162, total 406 — identical before/after; Explorer option labels, `data-status` codes and filter JS unchanged.
- Browser (local built site): Any status "406 of 406 questions shown"; `OPEN` → "244 of 406"; `PARTLY_ADDRESSED` → "162 of 406".
- Representative pages verified: `QST-BI-01` (Open), `QST-BI-03` (Partly addressed), `QST-RE-02` (Open, the I136 example) — badge and lede wording correct for each status; question→topic/field navigation intact (navigation validator, below).

## Build and regression results

| Check | Result |
| --- | --- |
| `cmd /c npm.cmd run build` (Site) | **PASS** — 3,022 pages; prebuild guard "57 required files present" |
| `python Scripts/validate_navigation_integrity.py` | **PASS** — 132,120 static internal links, 0 broken; 3,019 search records, 0 broken |
| `python Scripts/regression_current.py` | **PASS** — 27 checks, 27 passed, 0 failed (incl. R09 derived field-document set = release set; R11 label contract) |
| `python Scripts/validate_website.py` | **1 pre-existing error**: `Derived website files changed: Site/src/data/meta.json` (same failure as I137–I144; `meta.json` itself untouched by I145). Validator-rewritten `Reports/WEBSITE_VALIDATION_REPORT.md` restored to committed bytes. |
| Browser — desktop 1280×900 | Explorer legend/filters, question ledes (Open/Partly), field note + `#open-questions`, topic note, evidence note, Methodology `#question-status` (counts 244/162) all present; no horizontal overflow; **0 console errors** (served under the correct `/chemical-engineering-landscape/` base; an initial root-served pass showed base-path asset 404s only and was discarded) |
| Browser — mobile 390×844 | Explorer, `QST-BI-03`, `FLD-TF-01`: `scrollWidth` 375 ≤ 390, no overflow, notes visible; 0 console errors |

F-10 determinism: the builder was not rerun (I145 changed no builder or data inputs and no generated file appears in the I145 diff); determinism is preserved by construction, corroborated by regression R09 and the built field-page ordering check below.

## I137–I144 preservation checks

- **I137 Explorer:** deep link `/questions/?field=FLD-RE-01` → "3 of 406 questions shown"; status filters 244/162; 406 cards.
- **I138 field pages:** `#open-questions` anchor and heading intact ("Open research questions (5)" on FLD-TF-01); `#field-document` precedes the questions section in the built page.
- **I140 F-10:** as above (R09 PASS; no generated files changed).
- **I141 navigation/Taxonomy:** navigation validator PASS (0 broken of 132,120 links / 3,019 search records); taxonomy pages/code untouched.
- **I142 faculty relevance:** faculty pages/code untouched; regression R06/R06b PASS.
- **I143 hygiene:** built Explorer/Methodology/field/question pages scanned — 0 Persian-script characters; new wording adds no internal jargon or record IDs; downloads untouched by I145 (their modified state is the pre-existing I143 work).
- **I144 Compare:** spot-check `?ids=FLD-RE-01,FLD-BI-01` — "In plain terms" lead visible, table present, 0 console errors.

## Remaining limitations

- **Canonical definition gap (owner decision):** no release document defines `OPEN`/`PARTLY_ADDRESSED`; I145 codifies only the existing public semantics on the website. Codifying it in `DATA_DICTIONARY.md` §3 / release `STATUS_SEMANTICS.md` requires a canonical-data change, which this iteration was prohibited from making.
- The field-page heading still reads "Open research questions" (preserved for I138 anchor/heading stability); the note directly beneath it now states that listed badges may read "Partly addressed" and what both labels mean. Renaming the heading is left to the owner.
- Card/list badges remain plain badges by design (no per-card caveat, per brief); the explanation sits once per context plus the Methodology link.
- 31 questions (17 `Open`, 14 `Partly addressed`) are not mentioned by ID in their parent field document, though all are registered against a topic with sources; the Methodology wording ("linked sources and field synthesis") describes the collection-level basis, not a per-question field-doc citation.
- `validate_website.py` retains its single pre-existing `meta.json` checksum error.

## Final Git state

- `HEAD`: `b5ae9a1` (unchanged; no commit, push, staging, publish or deploy; no `git clean`/`git reset`/history rewriting).
- Tracked modifications: **21** = the 16 pre-existing I137–I144 files + 5 newly modified by I145 (`Site/src/lib/publicLabels.ts`, `Site/src/pages/questions/[id].astro`, `Site/src/pages/topics/[id].astro`, `Site/src/pages/evidence/index.astro`, `Site/src/pages/methodology/index.astro`); `questions/index.astro` and `fields/[id].astro` carry their pre-existing hunks plus one I145 hunk each. `Site/src/data/meta.json` and `Reports/WEBSITE_VALIDATION_REPORT.md` clean.
- Untracked: 335 `git status --porcelain -uall` paths = 334 pre-existing + this report; total porcelain-uall lines 356.
- Local validation HTTP server (temp junction root under `%TEMP%\opencode\i145-site`, PID-tracked) stopped and the temp junction removed; no processes left running.

**Stop condition:** F-07 implemented and validated. Await explicit approval before commit, push, deployment or the next iteration (F-08 not started).
