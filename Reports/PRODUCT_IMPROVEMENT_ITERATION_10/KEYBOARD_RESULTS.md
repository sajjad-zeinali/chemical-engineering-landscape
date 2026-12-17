# Keyboard Accessibility Results — Iteration 10

**Method:** headless Chromium (CDP `Input.dispatchKeyEvent`) real Tab walks with
per-element identity tracking (WeakMap-assigned IDs), plus targeted key activations.
This is genuine keyboard-event testing in the browser engine — not source inference.
All walks: desktop viewport 1280 px unless noted.

## Walk results (after fixes)

| Page | Visible focusables (DOM census) | Uniquely visited | Trap | Returned to start | Stops without visible outline |
|---|---|---|---|---|---|
| Homepage | 38 | **38/38** | No | Natural end (BODY) | **0** |
| Search | 31 | 27 reachable now + 4 in closed Advanced-filters `<details>` | No | Yes (footer-end → first) | **0** |
| Explore | 32 | **32/32** | No | Natural end | **0** |
| Field (FLD-TF-01) | 137 | 84 reachable now + 53 in closed evidence `<details>` | No | Natural end | **0** |
| Claim (CLM-BI00001) | 28 | **28/28** | No | Natural end | **0** |
| Evidence Explorer | ~2,300 in DOM | First 140 stops walked, logical order, no trap (cap reached; page is a reference index — filters exist to shrink the order) | No | n/a (capped) | **0** |

"Unvisited" items were individually identified: every one sits inside a closed native
`<details>` (Search advanced-filter selects; field-page evidence list). They become
reachable the moment the summary is activated — correct native behaviour, not a defect.

## Skip link (F1) — before → after

- **Before:** first Tab focused the skip link (outline visible ✓), but Enter left
  `activeElement === BODY`, `mainFocused=false` — focus was lost to the top of the
  tab order.
- **After:** Enter → `activeElement` is `<main id="main">` (`mainFocused=true`);
  the next Tab proceeds into page content. `<main tabindex="-1">` added;
  `main:focus` outline suppressed so the whole viewport isn't boxed (the element is a
  programmatic target, not an interactive control).

## Status-badge interactions (badges with known hints)

Tested on a claim page (3 badge buttons) with real CDP key/touch events:

| Interaction | Result |
|---|---|
| Tab to badge | Hint becomes visible (`:focus-within`, computed `display:block`); screenshot `screenshots/badge-hint-focused-after.png` |
| Enter | Pins hint open (`aria-expanded=true`, `.is-open`) — **verified with puppeteer-style key text** (see harness note) |
| Space | Pins open on key-up (native button) ✓ |
| Escape (from pinned-open) | Closes hint, `aria-expanded=false`, focus **remains on the badge button** ✓ (tested twice) |
| Touch tap | Pins open (`aria-expanded=true`) ✓ (CDP touch events at button centre) |
| Click elsewhere | Closes any pinned hint ✓ (same handler; JS-click verified) |
| Initial state | `aria-expanded="false"`, hint `display:none`, **no `title` attribute** ✓ |

**Harness honesty note:** the first Enter test (CDP `keyDown` without `text:'\r'`)
did not activate the button and initially looked like a site defect. Re-dispatched
puppeteer-style (with key text), Enter opens reliably; Space worked in both forms.
Native `<button>` activation semantics were never modified — the component adds only a
click listener — so real keyboards (which send proper key text) get standard behaviour.

## Other keyboard checks

- **Native `<details>`/`<summary>`:** Space toggled a closed panel open→closed on the
  Evidence page (summary focus verified; `open` attribute flipped) ✓.
- **Search flow:** typing, filters, example buttons, and result links are all native
  controls in DOM order; Iteration 9 removed `autofocus`, so order starts at the skip
  link (first Tab verified on Search walk) ✓.
- **Explore:** filter input, entry select (native, arrow-key operable), Start/Restart
  buttons, trail-step buttons — all walked; no custom handlers added or needed ✓.
- **Interactive cards:** whole-card `<a>` elements are single tab stops (homepage
  domain cards, taxonomy field cards, researcher cards, trend cards) — no nested
  interactives, no duplicated stops ✓.
- **Focus predictability after interactions:** closing a badge hint via Escape returns
  focus to its button; filter-chip removal (Iteration 9 `filter-ui.ts`) re-renders
  chips without stealing focus (idempotent-render guard, reviewed in source; walks
  showed no focus loss).

## Not keyboard-tested (honest scope)

Arrow-key operation *inside* native `<select>` dropdowns and screen-reader browse-mode
keys require an OS-level AT session; native controls inherit platform behaviour.
Physical-device touch (real finger, real device) was simulated via CDP touch events only.
