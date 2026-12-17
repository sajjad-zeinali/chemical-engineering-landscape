# Status-Badge Accessibility Solution — Iteration 10

## Problem (Iteration 9 qualification)

`StatusBadge.astro` rendered explanations solely via `title={hint}`. `title` is
unreachable by keyboard and touch, announced inconsistently (if at all) by screen
readers, and duplicated nowhere in the reading order. Dynamically rendered badges in
Search/Explore had no explanation mechanism whatsoever.

## Chosen pattern (simplest reliable one)

The server-rendered badge with a known hint is now a **native `<button>` disclosure**
in a relative wrapper, with the hint as an associated note element:

```html
<span class="status-wrap">
  <button type="button" class="badge partial status-toggle"
          aria-expanded="false"
          aria-controls="status-hint-PARTIALLY_SUPPORTED-xxxxxx"
          aria-describedby="status-hint-PARTIALLY_SUPPORTED-xxxxxx">
    Partially supported <span class="mono status-code">PARTIALLY_SUPPORTED</span>
  </button>
  <span id="status-hint-…" class="status-hint" role="note">
    Evidence is partial or weak; the claim is not fully verified.
  </span>
</span>
```

### Behaviour (all verified in Chromium, see `KEYBOARD_RESULTS.md`)
- **Keyboard focus** on the badge reveals the hint (`:focus-within`); moving focus
  away hides it again.
- **Enter / Space / click / tap** pins it open (`aria-expanded=true`, `.is-open`);
  only one pinned at a time; clicking elsewhere closes it.
- **Escape** closes a pinned hint and returns focus to its badge button.
- **Screen readers:** the button's accessible **description** is the hint text
  (confirmed in the AX tree: name = label+code, description = hint), available on
  focus even while visually collapsed; `aria-expanded`/`aria-controls` convey state.
- **Touch:** tap toggles (activation on release, native button semantics).
- Badges whose code has **no known hint** still render as plain non-interactive text
  pills — no dead buttons.

### Dynamically rendered badges (Search results, Explore trail)
These are JS-generated `<span>` badges inside cards/buttons. Turning each into a
disclosure button would add hundreds of tab stops to result lists. Instead they carry
the **same hint texts as screen-reader-only spans** inside the badge
(`<span class="sr-only"> — {hint}</span>`), so browse-mode and focus reading include
the explanation inline; sighted users get the full disclosure pattern one click away
on the claim/source/publication detail pages. Trade-off recorded honestly in
`REMAINING_LIMITATIONS.md`.

### Why not the alternatives
- **Always-visible inline hints:** explodes dense tables/lists; the detail pages
  already carry prose explanations adjacent to the primary badges.
- **CSS-only hover tooltip:** fails keyboard/touch — the original defect.
- **Third-party tooltip/popover:** new dependency for ~40 lines of native behaviour;
  positioning/clipping problems in scrollable tables (the inline-flow hint avoids
  clipping entirely by expanding in place).

## Visual preservation
The pill keeps its colours/label/code; only affordances changed (button hover border,
focus outline from the global rule, hint card styling matching `.panel`). Screenshots:
`screenshots/badge-hint-focused-after.png` (focus reveals hint), claim-page evidence
panel in the same capture.
