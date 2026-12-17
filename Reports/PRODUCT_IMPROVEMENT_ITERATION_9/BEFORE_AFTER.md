# Important Before/After Explanations — Iteration 9

Screenshots referenced are in `screenshots/` (headless Chromium, production builds).

## 1. Field page — the lesson used to be last

- **Before** (`screenshots/field-before.png`): title → 4 stat cards → "Quick orientation"
  (topic descriptions at full length in narrow columns) → limitations → evidence panel →
  contents → *then* the document. Reading FLD-TF-01 meant passing several thousand pixels
  of metadata first.
- **After** (`screenshots/field-after.png`): title → contents → document section A begins
  immediately. Measured offsets: contents 320 px, document 811 px, orientation panel
  starts at 12,124 px (after the document). Stats/evidence/limitations are all still
  present, in that order, below the content they describe.
- **Why it matters:** Journey C. Provenance was never hidden — it was *sequenced* after
  the material it pertains to, which is how the Iteration 8 narrative (A–I) was written
  to be read.

## 2. Search landing — 200 cards → a calm starting point

- **Before:** `/search/` opened on "200 shown of 2959" grouped cards (domains first),
  with the search box already focused. The designed "Ready to explore" empty state
  existed in code but could never render.
- **After** (`screenshots/search-landing-after.png`): "Ready to explore" guidance with
  examples (polymer / heat transfer / enzyme) — each button runs a real search
  (polymer → 209 results). Typing, type/domain browsing (`?type=field` → 67), and all
  deep links behave as before.
- **Why it matters:** Journeys A/D/G. First impressions now teach the interaction
  model instead of overwhelming it; returning users lose nothing.

## 3. Names — one word per place

- **Before:** the same three destinations answered to People/Faculty Explorer,
  Search/Research Explorer, Explore/Guided Discovery.
- **After:** Researchers / Search / Explore everywhere (header, footer, titles,
  breadcrumbs, cross-links). Headings may still describe ("Explore research
  connections") but navigation never synonyms.

## 4. Researchers index — codes → names

- **Before:** card footer `FLD-EM-06 · FLD-EN-02 · …`; searching a field *name* found
  nothing (IDs only in the search text).
- **After:** card footer shows field names ("Autonomous Laboratories and Digital
  Twins · Hydrogen Technologies · …"); searching "Fluid Mechanics" returns the
  10 mapped professors (browser-verified).

## 5. Explore — 853 options → filterable starts

- **Before:** a single `<select>` with 853 entries in 6 groups; finding e.g. a polymer
  topic meant scrolling.
- **After:** filter box narrows to matches with a live count ("29 of 853 shown" for
  "polymer"); starting a trail from the filtered list works exactly as before.
  Native select retained for keyboard/screen-reader correctness.

## 6. Topic/question pages — from orphaned to located

- **Before:** breadcrumbs "Evidence / Topics / TOP-BI-06"; tab title
  "TOP-BI-06 — Research Topic"; question H1 was the literal words "Research question".
- **After:** breadcrumbs "Fields / Biotechnology… / Fermentation and Enzyme
  Technology / Enzyme stability and immobilisation"; titles lead with the name/
  statement; question H1 *is* the question.

## 7. About — stale authority corrected

- **Before:** "The records inside CONTENT-RELEASE-1.2 are the authority…" (two releases
  behind), plus hard-coded 516/219 counts.
- **After:** release and counts read from `meta.json` (Release 1.5), so the page cannot
  silently drift at the next release.
