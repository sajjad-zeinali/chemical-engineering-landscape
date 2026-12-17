# User-Journey Evaluation — Iteration 9 (Journeys A–G, before → after)

Each journey was walked in headless Chromium against the production build
(before: Iteration 8.2 build; after: Iteration 9 build). Verdicts below are
post-change outcomes with the baseline obstacle noted.

## A — First-time visitor

- **Before:** Purpose was inferable from the hero, but the audience was never stated,
  "UT · SUT · AUT" was unexplained, and three different names (Overview/Explore home
  sections, "field browser") competed. Landing on Search gave 200 cards with no cue
  what to type.
- **After:** Hero states who the site is for and that no prior knowledge is assumed;
  stat sub now reads "at three Iranian universities"; one consistent name per section
  in header/footer/titles; Search landing is guidance + three worked examples
  (`screenshots/search-landing-after.png`).
- **Result:** a newcomer can say what it is, who it is for, and pick one of four
  clearly-labelled ways in within the first screen.

## B — Exploring a research domain

- **Before:** Homepage domain cards were name+count only (indistinguishable domains);
  the 67-card Fields page had no domain index — reaching a lower domain meant long
  scrolling or knowing the filter syntax.
- **After:** Domain cards name three example fields each ("Including Fluid Mechanics
  and Multiphase Flow · Heat and Mass Transfer …"). The Fields page opens with a
  "Jump to a domain" index (9 anchor links, verified) above the filters. Domain
  coverage lines still warn that counts describe this collection only.
- **Result:** choose a domain by contents, jump directly, then filter/search within.

## C — Understanding a specific field

- **Before:** Order was stats → very long orientation panel → limitations → evidence →
  contents → document. Measured positions (FLD-TF-01): orientation started immediately;
  the document followed four panels.
- **After:** Order is contents → **document** → stats → orientation → evidence →
  limitations → references → questions → researchers. Measured: contents 320 px,
  document 811 px, orientation 12,124 px (i.e. after the full document).
  Orientation topic text is truncated to 160 chars; its questions are now links.
- **Result:** what the field studies and why it matters is the first substantive
  thing read; methods/technologies/questions/applications follow the document's own
  A–I structure; provenance remains one panel below, not a gate in front.

## D — Discovering a research topic without knowing terminology

- **Before:** Search landing flooded 200 cards; Explore required scrolling 853 options.
- **After:** Search landing is empty-but-guided; example buttons run real queries
  ("polymer" → 209 grouped results, verified). Explore's starting-point list filters
  live ("polymer" → 29 of 853, verified) and then shows typed next-step groups
  (Subfields, Topics, Researchers, Publications, Claims…).
- **Result:** vague interest → filtered choices → typed connections, without exact terms.

## E — Exploring research evidence for a claim

- **Before:** Evidence Explorer opened on raw-code tables with its explanation collapsed;
  status dropdowns showed codes only (`PARTIALLY_SUPPORTED`).
- **After:** It opens with a "New to the evidence… start from a field page" pointer and
  the how-to-read legend expanded; dropdowns read "Partially supported
  (PARTIALLY_SUPPORTED)". Claim pages keep statement → assessment (plain label + code +
  depth gloss) → sources, unchanged in substance.
- **Result:** provenance is reachable in two clicks from any field page and explicable
  without prior vocabulary; nothing technical was hidden, only sequenced.

## F — Iranian academic research in an area

- **Before:** From a field, "Researchers connected" existed, but the Researchers index
  showed field IDs (`FLD-EN-02`) instead of names, and name/field text search did not
  include field names.
- **After:** Cards show field names (+N more); searching "Fluid Mechanics" on the
  Researchers page returns its 10 mapped professors (browser-verified). The page now
  states coverage is three universities, so absence is not misread as inactivity.
  No ranking/contact features were added — tiers remain evidence-strength labels.
- **Result:** field → researchers → publications is walkable in plain language.

## G — Returning visitor

- **Before:** Tab/history titles were ID-led (`FLD-TF-01 — …`, `TOP-BI-06 — Research
  Topic`); topic/question pages gave no breadcrumb back to their field; Search deep
  links were the only way back.
- **After:** Titles lead with names/statements (e.g. "Enzyme stability and
  immobilisation — Research topic"); breadcrumbs run Fields → Domain → Field → Topic
  (verified text); URL-synced filters/search paths unchanged, and type-only browsing
  (`?type=field` → 67 results) still works from the calm landing state.
- **Result:** a returning visitor recognises pages, backtracks precisely, and resumes
  via search/browser history without re-entering through the homepage.

## Journey verdict summary

| Journey | Before | After |
|---|---|---|
| A First-time visitor | Partial — purpose ok, audience/names/search landing obstructive | Pass |
| B Domain exploration | Partial — long page, indistinguishable domains | Pass |
| C Specific field | Weak — document buried under metadata | Pass |
| D Topic discovery | Weak — 200-card flood, 853-option select | Pass |
| E Evidence exploration | Partial — powerful but raw | Pass with the legend/guidance now leading |
| F Iranian researchers | Partial — ID-only field labels | Pass |
| G Returning visitor | Partial — ID-led titles, orphan breadcrumbs | Pass |
