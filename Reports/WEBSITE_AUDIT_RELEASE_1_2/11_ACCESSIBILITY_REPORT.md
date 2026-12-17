# 11 — Accessibility and Usability (Stage H)

**Date:** 2026-12-12 · **Method:** practical browser-based checks in headless Chrome (DOM inspection, computed styles, keyboard focus), plus static inspection of templates. This is **not** a WCAG certification.

## 1. Verified positive findings

| Check | Result |
|---|---|
| Document language | `lang="en"` on every page |
| Skip link | Present and focusable (`Skip to content` → `#main`) |
| Heading hierarchy (field page) | 23 headings, **0** jumps greater than one level |
| Meaningful page titles | Every route has a non-empty `<title>` including entity ID for detail pages |
| Focus indicator | `:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px }`; focusing the search input produced a visible outline |
| Link labels | 0 links without text or `aria-label` on checked pages |
| Button labels | 0 buttons without text or `aria-label`; all filter and show-all buttons are named |
| Form controls | 0 unlabeled `input`/`select` on checked pages; all use `aria-label` |
| Status indicators | Every badge carries a text label and raw canonical code; colour is never the only signal |
| Table readability | Tables use `<th>` headers (16 on the field page) and a horizontal-scroll fallback |
| Contrast (measurable) | Body text `rgb(230,237,243)` on background `rgb(11,15,20)` ≈ 15:1; muted text ≈ 7:1; accent/badge colours use the dark palette |
| Reduced motion | `@media (prefers-reduced-motion: reduce)` disables smooth scrolling and transitions |
| Empty/error states | Search and filters produce explicit counts and explanatory empty states; 404 has navigation |
| Mobile zoom/responsive | `width=device-width, initial-scale=1`, no `maximum-scale` lock; 0 horizontal overflow in 18 viewport checks |

## 2. Known limitations and residual issues

1. **No automated WCAG audit or screen-reader session was performed.** Contrast figures are computed from CSS colours, not measured against every rendered composite (e.g. badges over tinted backgrounds); full AA certification is not claimed.
2. **Badge accessibility name concatenates label and code** without a separating space in the accessible name (e.g. "Partially supported PARTIALLY_SUPPORTED"). It is understandable but verbose for screen-reader users; a future refinement could use `aria-label` with only the plain-language label while keeping the code visually.
3. **Filter changes use `history.replaceState`**, so individual filter adjustments are not separate history entries. Back/forward across page navigations works (verified), but undo of a filter sequence via the Back button is not provided. This was a deliberate trade-off to avoid one history entry per keystroke; it is documented rather than hidden.
4. **Long evidence tables rely on JavaScript** for the "Show all" expansion. Without JavaScript, the initial rows and explicit counts remain readable, but the hidden remainder is not reachable on that page; full records are reachable via static detail pages and search. This is a progressive-enhancement limitation, not a silent hiding of records when JavaScript is enabled.
5. **Search requires JavaScript**, as documented in the site README and About page; all substantive content is reachable through static navigation.
6. **KaTeX output** is visually scrollable in display mode; alternative text for equations is not provided (the surrounding prose and field Markdown remain readable).

## 3. Verdict

Practical accessibility checks **PASS with documented limitations**: semantic structure, labels, focus, contrast, status text and empty states were verified in a real browser; no blocking keyboard or labelling defect was found. The limitations above are recorded honestly and no WCAG certification is claimed.
