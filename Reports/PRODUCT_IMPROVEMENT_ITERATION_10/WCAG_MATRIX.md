# WCAG 2.2 AA Assessment Matrix — Iteration 10

**Target:** WCAG 2.2 AA (practical assessment, not a conformance claim).
**Verdicts:** `PASS` = adequately evaluated and met · `PARTIAL` = evaluated,met in
part / evidence incomplete · `FAIL` = evaluated, not met · `NOT TESTED` = not evaluated.
An automated scan alone never earns a PASS below; each row cites its actual evidence kind:
**[KB]** keyboard walk · **[AX]** accessibility-tree/DOM inspection · **[AXE]** axe-core ·
**[CALC]** computed contrast · **[VW]** visual/screenshot · **[SR]** real screen reader
(none available — see `SCREEN_READER_RESULTS.md`).

| Criterion | Verdict | Evidence |
|---|---|---|
| 1.1.1 Non-text Content | **PASS** | No content `<img>` on 13 sampled pages [AX]; KaTeX ships MathML text alternatives (30/30 sampled) [AX]; favicon is decorative |
| 1.2.x Time-based Media | **PASS** | No audio/video/animation content on site [AX] |
| 1.3.1 Info & Relationships | **PASS** | Landmarks labelled, 1×H1/page, no heading skips, `<th scope>` tables, programmatic labels [AX][AXE]; badge hint now programmatically associated [AX] |
| 1.3.2 Meaningful Sequence | **PASS** | DOM order = reading order on walks; linearised samples coherent [KB][AX] |
| 1.3.3 Sensory Characteristics | **PASS** | Instructions use text (e.g. "Type to search…"), never shape/position alone [AX] |
| 1.3.4 Orientation | **PASS** | Responsive layout both orientations; no lock [VW] |
| 1.3.5 Identify Input Purpose | **PASS** | All inputs are search/filter with explicit labels/purposes [AX]; no personal-data fields exist |
| 1.4.1 Use of Color | **PASS** | In-prose links underlined; badges carry text label+code; status never colour-only [VW][AX] |
| 1.4.2 Audio Control | **PASS** | No audio [AX] |
| 1.4.3 Contrast (Minimum) | **PASS** | 18 computed pairs all ≥ AA: body 16.27:1, muted 6.69–7.92:1, links 10.50:1, weakest badge 6.02:1 (need 4.5); large text ≥9.6:1 (need 3.0) [CALC][AXE] |
| 1.4.4 Resize Text | **PASS** | Fluid rem layout; 640 px zoom-equivalent width: no overflow on home/search/field [KB-emulation] |
| 1.4.5 Images of Text | **PASS** | No text images; all text is real text [AX] |
| 1.4.10 Reflow | **PASS** (after fix) | 320 CSS px: home/search/field/claim `scrollWidth == clientWidth`; tables scroll internally (permitted) [KB-emulation][VW] |
| 1.4.11 Non-text Contrast | **PARTIAL** | Focus outline 9.67:1 ✓ [CALC]; but text-input edges rely on fill difference (~1.3:1 vs adjacent panel), below 3:1 — controls remain identifiable via fill+label, edge alone is not 3:1 |
| 1.4.12 Text Spacing | **NOT TESTED** | No 1.4.12 spacing-override test was run this iteration |
| 1.4.13 Content on Hover/Focus | **PASS** | Badge hints: focus-revealed, click-pinned, Escape-dismissible, hover-independent (not hover-triggered), persistent until dismissed [KB] |
| 2.1.1 Keyboard | **PASS** | Full walks: home 38/38, explore 32/32, claim 28/28 reachable; closed-`<details>` items reachable on open; search/filter/explore/badge operations keyboard-verified [KB] |
| 2.1.2 No Keyboard Trap | **PASS** | All walks traverse and terminate/wrap naturally; no trap states [KB] |
| 2.1.3 Keyboard (No Exception) | **PASS** | No path-dependent key sequences; no drawing/egg-timer inputs [AX][KB] |
| 2.1.4 Character Key Shortcuts | **PASS** | No single-character shortcuts defined [AX] |
| 2.2.1 Timing Adjustable | **PASS** | No time limits anywhere [AX] |
| 2.2.2 Pause, Stop, Hide | **PASS** | No auto-updating/moving content [AX] |
| 2.3.1 Three Flashes | **PASS** | No flashing content [AX] |
| 2.4.1 Bypass Blocks | **PASS** (after fix) | Skip link focuses `<main tabindex="-1">` on activation — verified end-to-end (was FAIL at baseline) [KB] |
| 2.4.2 Page Titled | **PASS** | Every sampled page has a descriptive unique `<title>` [AX] |
| 2.4.3 Focus Order | **PASS** | Walks follow DOM/reading order on all sampled pages [KB] |
| 2.4.4 Link Purpose | **PASS** | 0 unnamed focusables on 13 page types; ID-only links sit adjacent to their titles/statements [AX][AXE]; whole-card links contain heading text [AX] |
| 2.4.5 Multiple Ways | **PASS** | Header/footer nav, Search, section indexes, breadcrumbs, Explore trails [AX] |
| 2.4.6 Headings & Labels | **PASS** | AX heading trees coherent; all controls labelled descriptively [AX] |
| 2.4.7 Focus Visible | **PASS** | Solid 2 px outline computed on **every** walked stop (0 exceptions); 9.67:1 vs bg [KB][CALC] |
| 2.5.1 Pointer Gestures | **PASS** | Single-tap/click only; no multipoint/path gestures [AX] |
| 2.5.2 Pointer Cancellation | **PASS** | Native buttons/links activate on release; badge tap verified [KB] |
| 2.5.3 Label in Name | **PASS** | Accessible names begin with visible text (nav, cards, badge buttons: name = visible label+code) [AX] |
| 2.5.4 Motion Actuation | **PASS** | No motion-actuated input [AX] |
| 2.5.7 Dragging Movements | **PASS** | No drag-based operation required anywhere [AX] |
| 2.5.8 Target Size (Minimum) | **PASS** | All measured targets ≥24 px: nav 30 px (44 mobile), footer/breadcrumb 24 px, chips 36 px, buttons 40 px [VW][AX] |
| 3.1.1 Language of Page | **PASS** | `<html lang="en">` site-wide [AX] |
| 3.1.2 Language of Parts | **PARTIAL** | Content is English throughout sampled pages; no foreign-language passages identified — but no systematic language audit was run |
| 3.2.1 On Focus | **PASS** | Focus reveals badge hints only; no context/navigation changes on focus [KB] |
| 3.2.2 On Input | **PASS** | Filters/search update in place; focus retained; no unexpected reloads [KB] |
| 3.2.3 Consistent Navigation | **PASS** | Identical header/footer on all sampled pages (Iteration 9 label unification) [AX] |
| 3.2.4 Consistent Identification | **PASS** | Same components keep same labels site-wide (Search/Type/Domain…; badge semantics) [AX] |
| 3.3.1 Error Identification | **NOT TESTED** | No error-producing inputs exist (search/filter only); empty states are guidance, verified present |
| 3.3.2 Labels or Instructions | **PASS** | Every control labelled; instructions present for search/explore/evidence [AX] |
| 3.3.3 Error Suggestion | **NOT TESTED** | No input where correction suggestions apply (see 3.3.1) |
| 3.3.4 Error Prevention (Legal/Data) | **NOT TESTED** | No legal/financial/data submissions exist on the site |
| 4.1.1 Parsing | **PASS** | Valid nested HTML semantics; axe `duplicate-id`/structure rules clean; unique hint IDs [AXE] |
| 4.1.2 Name, Role, Value | **PASS** | AX tree: buttons expose name+description+expanded state; landmarks named; 0 unnamed [AX][AXE] — wording/verbosity with a real SR still unverified (see 4.1.3) |
| 4.1.3 Status Messages | **PARTIAL** | `aria-live` counts (Search `#count`, filter chips) and `role="status"` (Explore notice) present and correct in markup [AX]; announcement behaviour with a real screen reader **not tested** (no SR in environment) |

## Summary counts

- **PASS:** 42 criteria (incl. former FAIL 2.4.1 now passing after fix)
- **PARTIAL:** 3 (1.4.11, 3.1.2, 4.1.3)
- **FAIL:** 0
- **NOT TESTED:** 4 (1.4.12, 3.3.1, 3.3.3, 3.3.4 — the last three have no applicable inputs on this site)

**No WCAG 2.2 AA conformance claim is made**: PARTIAL/NOT TESTED rows and the absent
screen-reader session preclude it. AAA-only criteria (e.g. 2.5.5) are out of scope.
