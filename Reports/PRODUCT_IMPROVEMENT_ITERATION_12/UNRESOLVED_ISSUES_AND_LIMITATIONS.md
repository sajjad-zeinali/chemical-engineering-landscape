# Unresolved Issues and Limitations — Iteration 12

## Limitations (what this audit did NOT establish)

1. **Semantic claim support at scale.** 1,000 claims were structurally
   verified (wording present, sources resolve, types/confidence sane) but
   **not** full-text verified against their sources. Support rests on the
   dataset's per-source verification statuses (Iterations 2/8 lineage) +
   3 external Crossref metadata matches. Public wording must not claim
   "all claims independently verified."
2. **Equations:** ~1,198 inventoried; Iteration-8 corrections re-verified;
   the remainder not re-derived symbol-by-symbol.
3. **Faculty currency:** affiliations/research areas not re-checked against
   live university/ORCID records (0/101 this iteration). Historical-vs-
   current affiliation distinctions rest on in-dataset provenance fields.
4. **Publication attribution:** structurally resolved; publisher-record
   re-verification of the 219 faculty publications not performed (3 source
   DOIs spot-checked instead).
5. **Taxonomy semantics:** structural checks 100%; placement/readability
   semantics rely on Iteration 8 + targeted spot checks.
6. **Relations graph:** 585 relations structurally present; relation-by-
   relation semantic audit out of scope.
7. **External access:** Crossref API used; publisher full texts,
   institutional profile pages, and ORCID records were not fetched
   (time/scope). DOI *format* ≠ DOI *support* — kept distinct throughout.

## Unresolved issues (documented; none blocking, none silently fixed)

- **U1** 71 distinct verification-status strings — normalize to a controlled
  vocabulary in a future release (cosmetic; class C).
- **U2** 15 sourceless gap-marker claims carry `HIGH` confidence in 7 cases
  (search-completeness semantics, notes explain) — consider `N_A` in a
  future release for perfect clarity (class C).
- **U3** `StatusBadge.astro` historical comment still says 1.2 (non-presented) — tidy opportunistically.
- **U4** `institution.json` derived hash changed on regeneration without a
  canonical input change beyond the claims edge (likely embedded generation
  metadata); counts/validator unaffected. Noted for the next maintainer.
- **U5** FLD-RE-* fields contain no equations — accepted as qualitative
  scope; revisit only if a future content release adds quantitative material.

## What would close these

A future full-text semantic audit (sampled by claim type/confidence),
a live faculty re-verification pass (PRIMARY-heavy profiles first), and a
status-vocabulary normalization release — each a standalone iteration,
none required for a defensible first public release with the limitations
stated as above.
