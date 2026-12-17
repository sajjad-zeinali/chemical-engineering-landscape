# Prioritized Usability Findings — Iteration 9

Priority = impact on a real student/researcher multiplied by how many journeys it
blocks. `B#` references `USABILITY_BASELINE.md`.

| Pri | Finding | Journeys | Disposition |
|---|---|---|---|
| P1 | Search landing floods 200 cards; intended guidance unreachable (B1, B2) | A, D, G | **Fixed** — landing state, examples, keep-typing branch |
| P1 | Same destination, multiple names (B3) | A, B, G | **Fixed** — single label set in header/footer/titles/links |
| P1 | Field document buried under metadata panels (B4) | C | **Fixed** — contents+document first, panels after |
| P2 | Faculty cards show field IDs, not names; names unsearchable (B6) | F | **Fixed** — names on cards, names added to search text |
| P2 | Explore starting list unfilterable (853 options) (B5) | D | **Fixed** — live filter + visible-count |
| P2 | Topic/question pages orphaned from parent field (B7) | B, D, G | **Fixed** — full breadcrumbs; question heading = statement |
| P2 | No domain index on Fields page; homepage domains indistinguishable (B10) | A, B | **Fixed** — jump index; example fields on cards; audience sentence |
| P3 | ID-led page titles undermine tabs/history (B8) | G | **Fixed** — name/statement-led titles on all record templates |
| P3 | Stale hardcoded Release 1.2 on About (B9) | E (trust) | **Fixed** — dynamic `meta.release_id`; counts bound to meta |
| P3 | Evidence Explorer raw codes + collapsed guidance (B11) | E | **Fixed** — human labels, legend open, start-here pointer |
| P3 | Search `autofocus` breaks keyboard order (B12) | A, G (a11y) | **Fixed** — attribute removed; first Tab = skip link (verified) |
| P4 | 24 px filter-chip dismiss targets (B13) | Mobile | **Fixed** — 36 px |
| P4 | Status badge explanations available only via `title=` (touch/keyboard-inaccessible) | E (a11y) | **Deferred** — see `REMAINING_LIMITATIONS.md`; pages already carry plain-language explanations adjacent to badges |
| P4 | Subfield pages have no prose (name + parent context only) | C | **Out of scope** — data limitation (IS-004); page already explains this honestly |
| P4 | Inline ID codes inside field-document prose | C | **Out of scope** — release-data content; needs a data release, not a template change |

## Findings considered and rejected (no change, by design)

- **Removing IDs from record pages entirely** — rejected: IDs are the working handle for
  evidence linking/search; the fix was to demote them in titles/headings, not hide them.
- **Replacing the Explore `<select>` with a custom combobox** — rejected: the native
  control is keyboard/screen-reader correct; a filter box solves the actual problem
  (finding one of 853 items) with far less risk.
- **Collapsing the 67-field page into accordions** — rejected: filters + domain index +
  search already provide progressive disclosure without hiding content behind clicks;
  accordions would fight browser-find and deep-linking.
- **Visual redesign / new card/dashboard patterns** — rejected per brief: the existing
  calm, content-first presentation was not the problem.
