# 01 — Executive summary and overall verdict

## Verdict

**Genuinely useful for a chemical engineering student exploring research
directions — with four P2 limitations, none of which undermines the core
workflows.** A new student can, from the homepage alone, understand what the
collection is and is not, browse 9 domains → 67 fields → subfields/topics,
read what researchers in a field actually study (problems, methods,
limitations, open questions), distinguish commonly confused neighbours,
follow connections to methods/questions/researchers/publications/sources,
see exactly how strong the evidence behind faculty mappings is, and build a
side-by-side shortlist — with honest empty states wherever the collection
holds no evidence. The Iterations 73–77 remediations (evidence labels, thin
methods, topic descriptions, field differentiation, application/process
definitions in payloads) are all verified live in the rendered candidate.

## Severity counts (confirmed in this audit)

| Severity | Count | Findings |
|---|---|---|
| P0 fundamental / materially misleading at core-workflow level | 0 | — |
| P1 major obstacle to understanding or defensible discovery | 0 | — |
| P2 meaningful friction / limitation | 4 | F01 search-facet confidence; F02 PRC surface absence; F03 DIF-C2 jargon (owner-blocked); F04 compare table mobile overflow |
| P3 minor polish / hygiene | 10 | F05–F14 (see register) |

No severity was inflated to justify development: F01 is P2 (not P1) because
it affects 12 of 101 researcher records in one filter, while every underlying
page remains honest; F02 is P2 because field documents still explain the
processes in prose, so students lose the *record*, not the science.

## The two deferred product decisions

**A. PRC detail surface — implement a lightweight dedicated surface.**
Process definitions exist (40–54 words each, with sources) but render
nowhere: 0/10 definitions appear in the built HTML, `PRC-###` IDs in field
documents are unlinked dead text, and searching `PRC-003` returns one
unrelated guide. The minimum useful surface mirrors the proven
`/applications/` pattern: one processes index page with anchored definition
cards (home fields, sources, related-content search), `PRC-` linkification
in field documents, and process records in the search index pointing at
anchors. Ten standalone detail pages are **not** justified yet — no additional
relations exist to fill them. Detail in §07.

**B. Search-facet alignment — real defect, smallest fix is ~3 builder lines.**
The global Search confidence facet and badge use *canonical* confidence;
both the faculty index and faculty pages use the I73 *display* confidence.
Reproduced live in both directions: AUT-014 (no display-High link) matches a
HIGH search and shows `Confidence: HIGH, MEDIUM`, while SUT-018 (display-
Medium primaries) is excluded by a MEDIUM search ("No matches"). The guided-
discovery index repeats the error in all 30 edges touching capped links.
Fix: derive faculty search-index confidences and discovery notes from
`display_confidence` in `Scripts/build_website_data.py`. Canonical release
records, downloads, and claim-confidence semantics stay untouched. Detail in §08.

## What works reliably (core workflows verified end-to-end)

- Orientation: homepage task cards + honest scope ("curated collection…
  counts describe this collection only") + domain cards with field counts.
- Taxonomy comprehension: `/taxonomy/` explains that domains mix kinds of
  thing and that only 67 fields have full documents; field ledes state
  neighbour boundaries (e.g. SE-04 vs EN-05 Rule 3, PS-01/02/04 division of
  labour) and field-doc §A cross-links resolve them.
- Depth on demand: field records rail (subfields/topics/methods/technologies/
  questions/researchers/claims), then full §A–§I document with linked
  FLD/TOP/QST/SRC/CLM IDs, KaTeX, and per-claim evidence status.
- Topics now teach problems (TOP-BI-01) and state gaps honestly where
  evidence is absent (TOP-BI-33: "No source is registered…").
- Faculty evidence: tier + display confidence + signal counts + attribution
  on every researcher page; faculty-index filter agrees with the badges.
- Shortlist & compare (desktop): added FLD-EN-05 beside the persisted
  FLD-SE-01; side-by-side scope/status/methods render with explicit
  empty-cell semantics and an Iteration-61 scope disclaimer (no admissions,
  funding, supervision, or career inferences).
- Empty states are consistently honest: no-source topics, no-direct-claim
  subfields ("related, not direct evidence"), unmapped fields on
  /institutions/, search no-match guidance.

## Readiness statement

- **Before further development:** implement F01 (search facet) and the
  lightweight F02 process surface (next iteration); obtain the owner's DIF-C2
  decision (F03) whenever ready — it blocks only MA/PS-07 §D wording.
- **Code optimization/cleanup phase:** the content and product are stable
  enough to begin it, provided (1) F01 lands first or is explicitly inside
  the cleanup scope (same builder file), (2) canonical confidence semantics,
  DIF-C2 passages, and amended-release checksums are frozen during cleanup,
  and (3) the full regression suite + website validator + a determinism
  check gate the cleanup (the I77 R06b lesson). The internal candidate is
  currently uncommitted (78 modified files plus untracked I66–I77 report
  folders); committing/publishing that baseline first is an owner act
  outside this audit, but cleanup diffs will be far easier to review against
  a committed baseline.
- **Publication note:** the live public site still serves the `a2949f6`
  (I61–63) build — pre-I75 topic stubs, pre-I76 application definitions and
  field scopes (verified live, §12). Everything praised above is in the
  internal candidate; students visiting the public URL today do not yet see
  I73–I77. Publishing is a separate owner decision, not an audit finding.

No comprehensive usability certification is claimed: this was an AI-led
inspection with task walkthroughs, not a study with real students.
