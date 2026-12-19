# 11 — Prioritised remediation roadmap

"Essential" = should be fixed before further content development builds on
these surfaces. "Quick wins" = cheap, bundle into the same iteration.
"Optional" = genuine improvements with no urgency. Owner decisions are
separated from engineering work throughout.

## Essential — next iteration (Iteration 79 recommended scope)

| # | Item | Finding | Scope of change | Acceptance evidence |
|---|---|---|---|---|
| E1 | Align search + discovery confidence to display layer | F01 (P2) | `build_website_data.py` only: faculty search confidences (`:590`) + discovery notes (`:876`, `:917`) from `display_confidence`; rebuild data+site | §08 acceptance tests (AUT-014 High-excluded in Search; SUT-018 Medium-included; 0 High notes on capped edges; downloads unchanged) + full regression 22/22 + validator 0 errors |
| E2 | Lightweight process surface | F02 (P2) | New `/processes/` anchored index (APP-pattern cards from existing vocab definitions/sources/relations+mentions) + `linkify-ids` PRC family + search `process` records → anchors + methodology process definition sentence | `PRC-003` search lands on distillation card; field §E PRC IDs link; 10/10 definitions rendered; PRC-006 honestly shows no recorded sources |
| E3 | Owner DIF-C2 decision (A/B/C) | F03 (P2) | Decision only in I79 scoping; execution (per-method sources for A/C, or prose demotion for B) as its own governed step | Recorded owner choice; passages untouched until then |

E1 and E2 are independent of each other and of E3. Neither requires new
sources, new mappings, taxonomy changes, or canonical-confidence changes.

## Quick wins (bundle with E1/E2 if the implementing iteration allows)

- **F09 microcopy:** delete/replace the taxonomy "(Maintainer note…)"
  parenthesis; define or drop "Tier-3" on question pages; correct the
  methodology applications sentence to acknowledge /applications/.
- **F06 search-card label:** "Publications by mapped researchers" on field
  cards (or drop the pubs line from field cards).
- **F05 presentation dedupe:** suppress the repeated "In plain terms"
  restatement and second Limitations block when a vocabulary panel exists
  on fragment-method pages (presentation rule only; edu-layer re-audit
  remains the governance-complete fix).
- **F07 cross-reference:** SUB-PS-01-04 note pointing to FLD-PS-02
  (generic collision rule preferred over hard-coding, implementer's choice).

## Optional improvements (sequence by owner preference, none blocking)

- **F04 compare mobile:** stack record cards on small screens (or at
  minimum contain overflow in a wrapper). Do before promoting compare to
  mobile-first audiences; desktop already works.
- **F08 questions pagination:** show-more pattern (Evidence explorer already
  implements it); consider same for topics/subfields indexes if metrics
  justify.
- **F11 mobile header:** collapse control — weigh against losing
  always-visible destinations; footer nav is complete regardless.
- **F10 EN-05 parenthetical:** governed field-doc wording amendment at the
  next convenient release amendment (E2's surface mitigates meanwhile).
- **F12 root topics provenance:** mark `Data/taxonomy/topics.json` frozen at
  the next release-governance act.
- **F14 README refresh:** page counts + deployment note at publication act.
- **F13 PI-08:** no action (taxonomy governance only).

## Explicitly not recommended

- Ten PRC detail pages now (Option D, §07) — revisit only with governed
  per-process relations.
- PI-08 split, BI meta-topic merges/deletions, PS-01 subfield rename —
  no student-experience justification demonstrated.
- Canonical confidence/evidence-strength recalibration — the derived
  display layer is sound once F01 aligns the last two index surfaces;
  changing recorded codes would churn downloads and the tier↔strength
  invariant for no student benefit.
- Any admissions/employment/supervision/funding content — out of product
  scope by design; existing disclaimers verified present.

## Code optimization / cleanup phase — readiness

**The content and product are stable enough to begin the separately scoped
code optimization and cleanup phase, subject to four sequencing conditions:**

1. **E1 lands first or is explicitly inside the cleanup scope.** E1 edits
   the same builder file cleanup will touch; doing cleanup first and E1
   after (or vice versa without coordination) risks silent reversion of the
   facet fix. One owner, one sequence.
2. **Freeze semantics during cleanup:** canonical confidence/evidence codes,
   DIF-C2's 36 passages, amended-release checksums, search-index schemas
   (except E1/E2's additive `process` type), and all record contents.
   Cleanup must be behaviour-preserving by construction.
3. **Gate on the full evidence suite, read completely:** builder
   determinism (rerun → identical hashes), `validate_website.py` 0/0,
   `regression_current.py` 22/22 **in full output** (I77 found R06b by
   reading past the tail), plus the §08 acceptance probes as regression
   additions if the cleanup owns the builder.
4. **Baseline first (owner act):** the audited candidate is uncommitted
   (78 modified files + untracked I66–I77 reports on top of `a2949f6`).
   Committing that baseline — and, separately, deciding whether/when to
   publish I73–I77 to the public repo — should precede cleanup so the
   cleanup diff is reviewable. This audit takes no position on publishing
   content; it records only that the public site does not yet show it.

With those conditions, cleanup and the E1/E2 fixes can proceed in either
order (E1+E2 are small and additive); without them, cleanup risks exactly
the class of quiet regression (R06b-style) this product's history warns
about.
