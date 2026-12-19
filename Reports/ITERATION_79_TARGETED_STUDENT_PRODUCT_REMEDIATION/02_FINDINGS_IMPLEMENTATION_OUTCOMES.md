# 02 — Findings: implementation outcomes

Preflight re-verification (before any edit): all three defects reproduced
in the current build — faculty search confidences canonical
(AUT-014 `[HIGH, MEDIUM]`, SUT-018 `[HIGH, LOW]`), no `process` search type
and no `/processes/` route, SUB-PS-01-04 with zero FLD-PS-02 mentions.
Implementation followed I78 §07/§08 prescriptions exactly; no scope was
expanded into general cleanup.

| Finding | Outcome | Where |
|---|---|---|
| **I78-F01** (P2) Search facet + discovery notes use canonical confidence | **Fixed.** Faculty search-row confidences derive from `display_confidence`; both discovery-note sites likewise. Canonical fields, downloads, claim facet untouched. | §03 |
| **I78-F02** (P2) PRC definitions render nowhere; IDs unlinked/unsearchable | **Fixed (Option C).** New `/processes/` anchored index (10 cards, verbatim definitions, recorded fields by basis, recorded sources); PRC linkification in field documents; `process` search shard + discovery nodes/edges; Explore gains a Process starting-point type; footer/nav-active-state include Processes. No detail pages, no invented relations/definitions. | §04 |
| **I78-F04** (P2) Compare overflows on mobile | **Fixed.** ≤640px: stacked per-record cards grouped by dimension (CSS + per-cell headings). 641px+: unchanged table with contained wrapper scroll. | §05 |
| **I78-F06** (P3, authorised) Derived publications unlabelled in Search cards | **Fixed.** Field cards now read "Publications by mapped researchers: …". Other record types unchanged (their publication links are direct). | §06 |
| **I78-F07** (P3, authorised) SUB-PS-01-04 misdirection | **Fixed.** Targeted panel on that subfield page links FLD-PS-02 as the field-level home of simulation, stating the subfield remains registered under PS-01. Registered subfield retained. | §06 |
| I78-F03 (P2) DIF-C2 jargon | **Preserved by design.** 36 passages unchanged; owner decision A/B/C still pending. | §07 |
| I78-F05, F08–F14 (P3) | **Deferred**, per brief §3 (no general P3 cleanup this iteration). Listed in §06/§10. | §06 |

## Behaviour deltas a reviewer should expect in diffs

- Search index total 2,993 → **3,003** records (+10 processes); discovery
  nodes 2,971 → **2,981**, edges +28 (14 field↔process pairs, both
  directions, from recorded relations only); skipped edges remain **0**.
- Faculty search confidences changed for exactly the 12 capped faculty
  (person-level): AUT-014 `[HIGH,MEDIUM]→[MEDIUM]`, AUT-013 loses HIGH,
  AUT-001/AUT-011/AUT-018/SUT-018 gain MEDIUM; the other six keep identical
  sets (their caps were masked by other links). `evidence/search_confidence_before_after.csv`
  lists all 12.
- Field search records gain a `processes` rel (relation-table edges only);
  pathway rendering places Processes last in rel order, so existing card
  layouts are undisturbed unless fewer than three earlier groups exist.
- Site page count 3,005 → **3,006** (the single `/processes/` route; no
  per-process pages).
- Guided discovery: capped-link notes `confidence High` → `confidence
  Medium` on all 30 affected edges; legitimate High edges (uncapped links)
  unchanged.
