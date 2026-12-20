# 04 — Recommendations

Exactly one classification per validator. No validator is recommended for removal: each catches
at least one failure mode that no CI check catches today (matrix in `02_…md`).

## `validate_question_researcher_relevance.py` → ADD_TO_CI

Passes today (11/11), 0.6 s, read-only, deterministic, unique LEVEL 1–4 governance invariants.
Material improvement: question pages are a high-traffic student surface, and the invariant
"no researcher is presented as working on a question without direct evidence" is a
scientific-integrity contract currently enforced by nothing in CI. Add as a step after
`validate_website.py` in `pages.yml` (dist required). No prerequisites.

## `validate_educational_layer.py` → ADD_TO_CI

Passes today (errors 0), 0.5 s, read-only, deterministic; its hard-coded independent contract
sets are precisely what builder-derived checks cannot provide. Guards the frozen Layer-1.2
package, guide bodies, and search-shard educational text against silent drift on every push.
Add beside the question-relevance step. No prerequisites. (I111 reached the same judgement:
"a reasonable optional add" — measured cost now confirms it.)

Combined CI cost of both additions: **≈ +1.1 s** — negligible against the existing battery.

## `validate_navigation_integrity.py` → KEEP_MANUAL (repair prerequisite documented)

Do not wire today: it fails deterministically on a stale assumption (template scan at
`Site/src/pages/search/index.astro:87` vs the I109-extracted `Site/src/scripts/search.ts`).
Its check 2 (all 3,019 search records resolve through the route map to real pages) is unique
coverage worth preserving; checks 1/3 duplicate `validate_website` §4. Recommended sequence
for a separate authorized change: (1) retarget the scan to `RECORD_ROUTES` in
`src/scripts/search.ts` (one line), (2) optionally drop the duplicated href §1, (3) then
re-evaluate as ADD_TO_CI at 3.8 s. Until repaired, keep manual — and note it must not be cited
as a green gate in release reports (it currently false-fails).

## `validate_faculty_topic_register.py` → KEEP_MANUAL (refresh prerequisite documented)

Unique guards (F03/F04/F10: no accidental activation, no leakage) justify keeping it, but it
fails today on F05 genuine drift (FTM-0012 → PUB-0107, demoted in 1.12). Its input is an
internal governance register regenerated only under the I67/I68 process
(`build_faculty_topic_register.py`), not per push. Recommended sequence: (1) at the next
governed register touch, regenerate the register from current data (or explicitly scope F05
to the pinned era with a recorded decision), (2) keep manual invocation documented in the
register's home (`Reports/ITERATION_67_…`) and add the exact command to `CONTRIBUTING.md`
alongside the two ADD_TO_CI validators' notes. Not CI material while F05 can drift independently
of push content.

## Documentation debt (all four)

None of the four is mentioned in `CONTRIBUTING.md` (the manual-procedure home). Whichever
options the owner approves, documenting the invocation + classification of all four in
CONTRIBUTING is a one-paragraph follow-up — recommended bundled with the executing iteration.

**Stop here for owner approval. No validator was edited, wired, or removed in I126.**
