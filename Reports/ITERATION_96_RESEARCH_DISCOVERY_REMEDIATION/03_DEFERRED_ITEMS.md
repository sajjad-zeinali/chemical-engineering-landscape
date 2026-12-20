# 03 — Deferred items and remaining limitations

## Explicitly deferred per brief

### I95-F03 — Missing FLD-PS-01 related_to edges (incl. PS-01↔PS-02)
**Not implemented.** Adding canonical `related_to` edges is a governed
content amendment (release data), outside a presentation pass; inserting
them as a template/builder shortcut would fabricate register semantics.
Recommended vehicle: next content-release amendment — add PS-01↔PS-02
(and audit PS-01's §Cross-references for other neighbours) with recorded
evidence, then regenerate. Until then the distinction remains carried by
scope prose (verified correct) without a graph hop. PS-01's trail still
has no "Related fields" group; this is now the single known structural
gap in neighbour discovery.

### Standing deferrals (unchanged from I89/I95)
- **I95-F10 fragment-method repetition** — needs a 16-page diff-audit
  dedupe rule first (I89 rule); not a blocker for any I96 fix.
- **I95-F11 mobile header (237 px)** — needs prototype + mobile task
  check; design decision, wide blast radius.
- **I95-F08 vocabulary coverage** (EM-02/PS-02 method records; MA
  technology records) — requires new sourced vocabulary records in a
  governed amendment. I96 surfaces the existing doc-named mentions
  honestly in the trail, but cannot manufacture records.
- **I95-F09 homepage accent colour, F12 guide typography, F13 trail
  conceptual hops** — P3 enhancements; no action this iteration.
- **I95-F14 `related_to` asymmetry** — traversal symmetrization was
  scoped out of the F06 typed fix (register untouched); candidate for
  the same future builder/content pass as F03.

## Partially addressed / limitations of the implemented fixes

- **F02 parser scope:** the static renderer handles the simple
  `flowchart LR` subset present in the collection (inline node labels,
  `{decision}` nodes, `-->`/`-- label -->`/`-->|label|` edges, loops,
  multiple components). Richer mermaid syntax (subgraphs, classes,
  edge chains with comments) is **not** supported — such blocks fall
  back safely to the original code rendering rather than misrendering.
  Layout is reading-order boxes, not a geometric flowchart; branch
  structure is conveyed by annotations. This was judged preferable to a
  client-side mermaid dependency (forbidden without authorization) and
  to per-diagram hand-built HTML (content is builder-generated).
- **F01 cap=10** is a presentation default, not a data limit: every
  group remains fully reachable via its expand control and canonical
  pages; heading counts are exact.
- **F05 grouping** is presentation-only by design: record pages still
  show the recorded vocabulary kind (`other` → "Not classified"). A
  future governed vocabulary correction could retire the presentation
  mapping.
- **F07 notes** are deliberately generic where the register records only
  relation type (no per-edge scientific rationale exists to surface);
  richer context remains on canonical pages. No text was invented.
- **F06 scope:** counts now agree across builder, compare, search
  context and templates. The 12 underlying `related_to`→MTH/TEC edges
  remain in the register with their original notes (including the
  proposed future `validates` retype) for a governed amendment to
  adjudicate; they no longer count as usage anywhere student-facing.

## Blockers encountered

None blocking. No new dependency was required for any fix. The one
in-iteration defect (mermaid plain-edge parsing) was caught by the new
regression suite, fixed, and re-validated (§02 of validation report).
