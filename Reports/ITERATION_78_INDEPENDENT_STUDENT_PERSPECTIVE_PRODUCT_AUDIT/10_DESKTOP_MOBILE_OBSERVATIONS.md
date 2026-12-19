# 10 — Desktop / mobile observations

Viewports: desktop 1280×900, mobile 390×844 (CSS px, Chromium). Screenshots
in `evidence/screenshots/` (numbered as cited below).

## Desktop (1280px)

- **Homepage** (01, 02): clean hierarchy, task cards, domain cards; dark
  theme contrast is legible in screenshots. Header fits: measured link
  bounding boxes end at x=1110 (About) with the Shortlist pill at x=1112 —
  tight (2 px gap; an apparent "Abou…" crop in downscaled screenshots did
  **not** reproduce in DOM metrics: `scrollWidth` fits, overflow visible).
  Recorded as tight spacing only, no defect.
- **Field pages** (04 = EN-05): breadcrumb, domain link, status badge with
  gloss, lede scope, shortlist button, Start-here panel, records rail in
  four columns, then the §A–§I document with linked IDs and KaTeX. At
  ~2,200–3,600 words these are the densest pages, but layering (above the
  document) gives a novice a complete stopping point. No horizontal
  overflow (`scrollWidth` 1265 ≤ viewport).
- **Compare (desktop):** side-by-side table renders correctly with both
  records' scope excerpts, status glosses, and methods (text-verified).

## Mobile (390px)

- **No page-level horizontal overflow** on homepage, field pages, search,
  questions, faculty, topics, methods — except /compare/ (F04).
- **Header (03, 05, 06):** nav wraps to four rows; header block ≈237 px
  (≈28% of an 844px viewport) before content. All 11 destinations +
  Shortlist remain visible and tappable without a menu — usable, but the
  hero/task content starts low on every page (F11, P3). Footer nav is a
  complete alternative.
- **Homepage hero (03):** stacks correctly, CTAs full-width, type scales
  well; the only cost is header height above it.
- **Field page (05):** breadcrumb wraps, lede and Start-here panel are
  readable; records rail columns stack (verified via DOM/no-overflow;
  table regions below are the friction point).
- **Field-document tables (08, 09):** tables render as `display:block;
  overflow-x:auto` boxes (e.g. MA-07 first table 435px content in 313px
  box) — contained sideways scrolling, third column initially clipped,
  subfield IDs wrapping mid-token ("SUB-MA-07-03" breaks across lines).
  Reference-appendix tables are readable with effort; not a defect beyond
  P3 polish (sticky first column or card-stacking would help, optional).
- **Compare (07):** page-level overflow 671px — the second record column is
  half-clipped at the viewport edge and further columns require whole-page
  horizontal panning. This is the one mobile interaction that measurably
  impedes a core workflow (F04, P2). Shortlist pill correctly shows "2"
  after the audit's test addition (browser-local state only).
- **Search/questions/faculty indexes (mobile):** filters stack and operate
  (facet tests were run at desktop; structure/no-overflow verified at
  mobile). /questions/ retains its 406-card eager DOM (F08) — scrolling
  burden, not breakage.

## Cross-viewport verdict

Desktop: no issues affecting tasks. Mobile: fully usable for reading and
searching; compare needs the F04 fix; header height (F11) and table
scrolling are acceptable costs of a no-hamburger, all-destinations-visible
design. Nothing observed suggests a separate mobile site or responsive
redesign is warranted.
