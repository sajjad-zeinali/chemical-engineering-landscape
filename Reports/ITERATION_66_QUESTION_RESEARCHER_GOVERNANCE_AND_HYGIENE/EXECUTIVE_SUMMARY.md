# Iteration 66 — Executive Summary

Question-to-Researcher Relevance Governance & Targeted Code Hygiene.

## Preflight discrepancy (load-bearing)

The brief named `Reports/ITERATION_64_INDEPENDENT_PUBLICATION_REVIEW/`,
`Reports/ITERATION_65_PUBLICATION/`, `Reports/ITERATION_63_STUDENT_VALUE_COMPLETION/`
and `Reports/PRODUCT_DECISION_AUDIT_60/` as mandatory reading. **None of
these exist in this working tree** (verified by directory listing and
`git ls-files`). HEAD is `a2949f6` ("Iterations 61-63"). Iteration 66 was
therefore executed against the actual tree, and every claim below is
recomputed from current data, not inherited from absent reports. The
named "six-question regression battery" and "Q5 journey" artifacts are
likewise absent; an equivalent six-question battery was constructed from
the data and is documented in `STUDENT_JOURNEY_RESULTS.md`.

Repository state at start: branch `main`, HEAD `a2949f6e6a7336bd06373469508e331259beaa4c`,
clean tracked tree; pre-existing untracked items (Iteration 24 report,
PRODUCT_IMPROVEMENT_ITERATION_25–32 dirs, one transfer script) left
untouched. Canonical release `CONTENT-RELEASE-1.11`, freeze
`PHASE3-FREEZE-2026-12-12`, generator date 2026-12-19. No commit, push,
deployment, or canonical-data change was made.

## Primary result: relevance governance

Trace of Question → Topic → Field → Faculty mappings → Publications →
Sources (406 questions, 248 topics, 67 fields, 488 faculty–field links,
219 publications) shows the canonical model contains **no question-level
and no topic/subfield-level researcher evidence at all**:

- 0 of 1,001 claims target a question (840 target fields, 143 subfields,
  18 topics);
- 0 of 875 relations involve a question;
- question source IDs (423, `SRC-*`) are disjoint from publication
  parent sources (63, `PSRC-*`/`U-*`) and faculty-link sources (276);
- faculty mappings are field-level only, with tier/confidence/
  evidence-strength; publications link to faculty but carry only
  ungoverned free-text topic labels, not topic IDs.

A defensible four-level classification was still possible in the
**presentation layer only** (canonical data unchanged): level 1 (direct
question evidence) and level 2 (related topic/subfield evidence) are
displayed as *honestly absent*; level 3 (parent-field context) is what
the researcher list is, now explicitly labelled with a governance panel
and a per-person linked-publication count that matches the profile-page
rule; level 4 (no supported researcher) applies to 21 questions whose
field has no mapped researcher and now renders an explicit
coverage-gap panel listing nobody. Language such as "works on this
question" appears only inside the negation that rules it out.

## Hygiene results

- **StatusBadge determinism — fixed and proven.** Cause was
  `Math.random()` in the hint-id derivation. IDs are now derived from
  page path + code + hint + per-page occurrence counter. Two clean
  builds produced byte-identical output across all 3,118 dist files
  (0 differing). No duplicate hint IDs on any page.
- **HTML comments — removed.** Public output contained exactly one
  internal marker kind (3,006 occurrences on 3,006 pages, from one
  `BaseLayout` line). It was removed from rendering and retained as a
  source-code comment. Post-change scan: 0 HTML comments site-wide.
- **Astro diagnostics — tool unavailable, classified.** `astro check`
  cannot run: `@astrojs/check` is not a project dependency and
  installation was not authorized in this iteration. Pre-existing
  configuration gap, not an I66 finding. Mitigations run: full Astro
  builds succeed (compiler validates all templates), `tsc --noEmit`
  exits 0 for the TypeScript library files.

## Regression / integrity

- `regression_current.py`: **22/22 pass** (pre- and post-change).
- New `Scripts/validate_question_researcher_relevance.py`: **11/11 pass**
  on all 406 question pages.
- Navigation integrity: 160,153 links, 0 broken. Website validator:
  0 errors, 0 warnings (3007 pages). Freeze checksums: PASS.
- Builder regeneration (`build_website_data.py`) produced **zero diff**
  in derived site data — canonical release untouched.
- Search goldens at shard level intact (CFD 64 records, PSE 13,
  emissions 28 across the 14 lazy shards); search/compare/shortlist
  sources unchanged by this iteration.
- Performance: dist total 66,464,863 → 66,494,552 bytes (+0.045%);
  question pages +6.1% mean (18,204 → 19,313 bytes) from the governance
  panel and per-person counts — the intended student-facing content,
  no new assets, charts, or scores.

## Q5 student usefulness

Improved in the dimension the evidence allows: a student can now see
*why* each researcher appears (parent-field mapping, tier, recorded
publication-link count), inspect the publications on the profile, and
recognise the 21 fields/questions where the collection has no
researcher evidence instead of a silently short list or an implied
recommendation. No direct-question relevance is implied anywhere.

## Remaining limitations

Real direct/topic-level relevance requires a governed canonical data
addition (faculty↔topic or question↔publication links with provenance);
specified in `NEXT_ITERATION_ROADMAP.md`. `@astrojs/check` remains
uninstalled. Mobile navigation was verified by code inspection (markup
unchanged apart from the removed comment), not by a browser session in
this iteration. No human testing or expert certification is claimed.
