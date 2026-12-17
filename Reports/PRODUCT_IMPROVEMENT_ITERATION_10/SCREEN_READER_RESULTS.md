# Screen-Reader Results & Limitations — Iteration 10

## What was actually done (and not done)

**No genuine screen-reader session was performed.** NVDA, JAWS, and Firefox are not
installed in this environment (verified: program directories and PATH — see
`ACCESSIBILITY_BASELINE.md`), and Windows Narrator, while present, offers no
programmatic speech capture, so scripting it would produce no auditable evidence.
Any claim of "screen-reader tested" would be false, and none is made.

What *was* inspected is **Chrome's accessibility tree** via CDP
(`Accessibility.getFullAXTree`) — the identical tree structure Chrome exposes to
NVDA/JAWS/Narrator — plus DOM-semantics probes. AX-tree evidence answers "what will a
screen reader be offered?" for names, roles, descriptions, landmarks, and headings;
it cannot answer "how does it sound, in what order, with what verbosity?" — that needs
a human with an AT installed.

## Accessibility-tree findings (evidence)

### Landmarks & headings (field page, full AX tree sample)
`banner` → `navigation` ("Primary navigation") → `navigation` ("Breadcrumb") →
`main` → `navigation` ("On this page") … `contentinfo` → `navigation` ("All sections").
Headings: single H1 (field name), then H2 contents/document sections in order.
Consistent with DOM probes on 13 page types: **one H1 each, no level skips, all
landmarks labelled** (no unnamed `nav`/`main` ambiguities).

### Status badges — the core fix, seen from the AT side
On a claim page the AX tree exposes each explanation as a **button** with:
- **Name:** `Partially supportedPARTIALLY_SUPPORTED` (visible label + code text)
- **Description:** `Evidence is partial or weak; the claim is not fully verified.`
  (from `aria-describedby` → the hint element — present even while the hint is
  visually collapsed, per accessible-description computation)
- **State:** expandable (`aria-expanded`/`aria-controls` verified in DOM: `false` →
  `true` on activation)

A screen-reader user tabbing to the badge therefore hears the status **and** its
explanation, and can expand it — without ever needing the old hover `title`.
Dynamically rendered Search/Explore badges carry the same hint texts as
screen-reader-only spans inside the badge text (69 instances found in one test query),
so browse-mode reading includes the explanation inline.

### Forms (AX + DOM)
Every sampled input/select has an accessible name (`aria-label` or `<label for>`):
Search query + 7 selects, Explore filter + entry select, Evidence 4 controls,
Researchers 4 controls, Fields 3 controls. **0 unnamed focusable elements** on all
13 sampled page types. Search instructions exist as visible text (lede, count line,
empty states with `aria-live` count announcements — see matrix 4.1.3 PARTIAL).

### Tables & math
Sampled tables expose header cells (`<th scope>`) in DOM; the AX tree carries table
structure. Field-page mathematics ships **MathML** alongside visual KaTeX
(30/30 sampled) — screen readers that handle MathML will read meaning, not pixels;
visual-only glyphs remain sighted-only by nature. No content `<img>` elements exist
on sampled pages, so image alternatives are vacuous here.

### Dynamic content
- Search: `#count` is `aria-live="polite"` (announces "N results"); results region is
  deliberately **not** a live region (avoids verbosity on every keystroke).
- Explore: `#explore-notice` is `role="status"`; trail/step content swaps in place.
- Filter chips (`filter-ui.ts`): `aria-live="polite"` status strip.
Announcement *wording/timing* with a real SR remains unverified (below).

## Manual screen-reader verification protocol (for a human with NVDA)

Install NVDA, open the deployed/preview site in Chrome or Firefox, and check:

1. **Homepage:** landmarks rotor lists banner/nav/main/contentinfo; headings rotor
   shows H1 → H2s in order; Tab 1 = "Skip to content", Enter lands in main content.
2. **A field page:** read through (browse mode) — contents nav, document sections
   A–I, tables read row-wise; Tab to a status badge in the evidence panel: expect
   button name + hint description; Space expands it; Escape closes it.
3. **Search:** type `polymer` — expect polite count announcement only (not 200 cards
   read aloud); Tab into a result; open a claim; confirm badge description speaks.
4. **Explore:** type in "Filter starting points" (`polymer`), confirm count text;
   arrow through the entry select; Start; step buttons announce type + title.
5. **Evidence Explorer:** legend summary expands/collapses (announced state);
   selects announce label + selected human-readable option.
6. **A topic/question page:** breadcrumbs readable in order; question H1 reads first.

Record NVDA version, browser/version, and any verbosity surprises; file deltas as
issues against `WCAG_MATRIX.md` criteria 1.3.1 / 2.4.6 / 4.1.2 / 4.1.3.

## Limitations carried forward

- AT-specific announcement order/verbosity, MathML reading quality, and browse-mode
  table navigation are **unverified** — the matrix marks dependent criteria PARTIAL
  where AX-tree evidence cannot settle them (notably 4.1.3 Status Messages).
- This is a tooling gap in the environment, not a site defect; the site-side
  semantics (names/roles/descriptions/states) are what a later session will consume.
