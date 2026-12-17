# Remaining Limitations — Iteration 8

Nothing below is concealed; each item states the blocker and the next required action.

## Carried limitations (unchanged from Iteration 7, re-verified still accurate)

| ID | Limitation | Next required action |
|----|-----------|----------------------|
| IS-004 | 301 subfield pages have no dedicated prose (parent-field context only). Generating prose without evidence would fabricate content. | Future evidence-backed enrichment release; do not fabricate |
| IS-008 | 56 methods / 14 technologies / 10 processes / 9 applications lack formal definitions in the vocabulary; several EM-domain methods (MD, MC/GCMC, DFT, COSMO-RS/SAFT, Bayesian optimisation, microscopy, FEA…) lack vocabulary entries entirely (I8-14) | Future vocabulary enrichment with retrieved sources, canonical names/aliases per the vocab note |
| IS-005 | Search requires JavaScript | Optional `<noscript>`/server-side search only if user demand is demonstrated |
| IS-006 | No dedicated screen-reader testing (NVDA/JAWS/VoiceOver); no WCAG conformance claim made | Obtain a screen-reader testing environment |

## Limitations found or confirmed in Iteration 8

| ID | Limitation | Next required action |
|----|-----------|----------------------|
| I8-09 | PS-domain field documents cite claims only (no inline SRC markers); frontmatter `source_count: 0` on PS-01/02/05/06. Traceability works via the claim registry, but in-document transparency is weaker than other domains | Future editorial normalisation pass (add SRC anchors from the claims' own `source_ids`) in a successor release |
| I8-13 | PI-domain Mermaid schematics render as code text, not diagrams | Convert to the site's text-schematic convention or add a renderer in a future presentation release |
| I8-18 | FLD-RE-02 equations in plain text rather than KaTeX | Convert block to KaTeX with visual check in a future presentation pass |
| I8-19 | FLD-RE-06 describes emulsion kinetics in prose without displaying Smith's equation | Add the standard equation from Odian (already a registered source) in a future educational pass |
| — | **Verification depth:** 921/1,000 claims rest on registry-metadata checks, not full-text re-reads (37 full-text-status). The site now discloses depth per claim, but the underlying depth distribution is unchanged | Progressive full-text verification programme, prioritised by claim risk (quantitative and load-bearing first); upgrade depths only with documented re-reads |
| — | **Marker-level audit incompleteness:** the EN-04 wrong-claim defect (I8-05) was found by reading, not by an exhaustive claim↔statement semantic audit of all 1,000 claims against their targets. Similar low-frequency miscitations may exist | A systematic target-consistency pass (claim target domain vs citing document) is feasible by script and recommended before any stronger verification claim |
| — | **Six non-existent source records** (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020): the topics/questions that referenced them now correctly cite their remaining sources, but the originally intended evidence was never retrieved | Future retrieval task per topic cluster (BI-02 immobilisation/BI-06 biosensors, MA-01 polymerisation, PI-08 solvometallurgy, RE catalysis); do not fabricate |

## Scope limitations of this iteration

- The 13 Iteration-7 pages were not re-read in full (shared-issue rechecks + structural scans
  only). Their PASS verdicts stand on Iteration 7's reading plus 7.1/7.2 verifications.
- External verification was targeted (2 equation corrections + internal/dimensional analysis);
  the 516 sources' full texts were not re-read. DOI status stands at 375 real / 136 unavailable
  / 5 unverified, honestly badged.
- No browser visual inspection, no screen-reader testing, no user testing with students.
  Educational-usefulness judgments rest on the six user journeys in the brief, walked through
  the content structure (see FINAL_VERDICT.md), not on observed users.
- Faculty mapping remains link-level (488 researcher–field links; publications derived through
  researchers). Authorship overlay retains 40 partially verified, 20 placeholder-DOI,
  7 ambiguous, 5 unverifiable, 3 identity-unverified publications — displayed, not hidden.

## Bottom line

All remaining limitations are documented, bounded, and mostly evidence-availability limits
rather than correctness defects. The one class that could still hide incorrect content —
metadata-only claim verification — is now disclosed on every claim page, and the path to
closing it (progressive full-text verification) is specified above without overstating
current coverage.
