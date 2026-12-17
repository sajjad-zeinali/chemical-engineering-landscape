# UX and Accessibility Audit — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Website:** `Site/` (Astro static site)
**Audit scope:** Navigation, homepage, page hierarchy, readability, search/filtering, guided discovery, cross-page navigation, empty states, accessibility, visual consistency
**Coverage:** Complete inspection of all page templates, components, layouts, styles, and BaseLayout; review of prior QA reports (browser testing on 16 pages, 16 interactions, 12 viewport combinations)

---

## 1. First-time visitor experience

### Can a visitor understand the website's purpose?

**Yes.** The homepage states:
- "Chemical Engineering Research Landscape — A carefully documented map of chemical engineering research."
- "Learn what each field covers, find researchers working in it, and follow claims back to their supporting sources."
- "This is a curated collection, not a complete survey of the discipline. Every count describes this collection only."

### Four clear entry points

The homepage presents four differentiated destinations:

| Destination | Label | Purpose |
|-------------|-------|---------|
| Browse fields | `taxonomy/` | See how the discipline is organized, domain by domain |
| Search | `search/` | Find matching records by name, topic, or term |
| Explore connections | `explore/` | Follow validated links from a starting interest |
| Evidence | `evidence/` | Inspect claims, sources, uncertainty, and documented gaps |

**Assessment:** These destinations are clearly differentiated. Each has a distinct purpose, URL, and navigation label.

### Navigation clarity

**Primary navigation (header):** Overview, Explore, Fields, People, Evidence, Search, About

**Active state logic:** Field/subfield routes activate "Fields"; publication/faculty routes activate "People"; claim/source/topic/question/method/technology routes activate "Evidence". This was implemented in Iteration 4 and verified.

**Footer navigation:** Adds Institutions and Trends (removed from primary nav to reduce choice overload; remain discoverable).

**Breadcrumbs:** Present on every entity page (Domain → Field → Subfield → Topic, or Evidence → Claims → Claim ID).

---

## 2. Page-by-page assessment

| Page type | Usability | Notes |
|-----------|-----------|-------|
| Homepage | Strong | Hero, four entry points, stats, domain cards, scope disclaimer |
| Taxonomy/field browser | Strong | 67 field cards, domain/status/text filters, subfield counts |
| Field pages | Strong | Quick orientation, evidence status, full document, researchers, related |
| Subfield pages | Moderate | Parent-field context only; explicitly labelled |
| Topic pages | Moderate | Description, questions, claims, sources |
| Claim pages | Strong | Statement, evidence badge, source table, limitations |
| Evidence Explorer | Strong | Filterable tables, sentinels, contradictions, show-all controls |
| Guided Discovery | Good | Interactive path-following with status badges |
| Search | Good | Unified search with type/domain/advanced filters |
| Faculty pages | Strong | Tiered mapping, confidence, attribution, publications |
| Publication pages | Basic | No abstract/summary; source metadata only |
| About page | Strong | Release metadata, evidence policy, status vocabulary, limitations |
| 404 page | Basic | Not-found message with navigation |

---

## 3. Accessibility assessment

### Automated checks

Prior QA reported axe rules passed on 15 representative routes. **Note:** Automated zero-violation reports do not equal full WCAG conformance.

### Manual accessibility features (verified in code)

| Feature | Status | Evidence |
|---------|--------|----------|
| Skip link | Present | `.skip-link` positioned off-screen, visible on focus |
| Semantic HTML | Present | `<header>`, `<nav>`, `<main>`, `<footer>`, `<section>`, `<table>` with `scope` |
| Heading hierarchy | Present | h1 → h2 → h3 logical order on entity pages |
| Focus indicators | Present | `:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }` |
| Link clarity | Present | Links underlined, `text-underline-offset`, descriptive text |
| Contrast | Present | Dark theme `#0b0f14` bg, `#e6edf3` text (WCAG AA likely) |
| Tables | Present | `<th scope="col">` on data tables |
| ARIA labels | Present | `aria-label` on filters, `aria-live="polite"` on status, `aria-current` on active nav |
| Skip link | Present | Jump to `#main` |
| Reduced motion | Present | `prefers-reduced-motion` respected in Guided Discovery scrolling |
| Touch targets | Present | Nav links min-height 30px, padding 7px 11px |

### Accessibility limitations (documented)

1. **No dedicated screen-reader testing:** No NVDA/JAWS/VoiceOver available. Testing covered axe rules, keyboard traversal, ARIA names, landmarks, heading order, table scopes, target sizes, and reduced motion — but this is **not** a WCAG conformance claim.
2. **Inline links in dense evidence tables:** Small but exempt from WCAG 2.5.8 as inline text links.
3. **Zoom/text-spacing:** Full 200%/400% zoom and text-spacing overrides not systematically tested.
4. **Automated scanning covered 15 representative routes:** Other 2,960 pages inherit templates but were not individually scanned.

---

## 4. Search and filtering

- **Global search:** Build-time index, client-side filtering, results grouped by entity type
- **Facets:** Domain, field, university, evidence status, confidence, DOI status, authorship
- **URL state:** Filter state reflected in query string (shareable, bookmarkable)
- **JavaScript required:** Search runs in the browser; no server-side fallback
- **No-result states:** Present ("No further validated connection", "No record selected")

---

## 5. Guided Research Discovery

- Interactive path-following from any starting record (domain, field, topic, researcher, trend, question)
- Each step shows why it is linked (relation type label)
- Status badges on every node (evidence status, DOI, tier, confidence)
- "Open canonical page" button on each node
- URL persistence via `?path=` parameter
- Empty state when no further connections exist
- List-based fallback (no knowledge graph required)

---

## 6. Mobile usability

Prior QA tested desktop (1440×900), tablet (820×1180), mobile (390×844) on Home, field page, faculty explorer, and institutional coverage:
- No horizontal overflow in any combination
- H1 scales 40 → 32.8 → 28.8 px
- Navigation wraps cleanly on mobile
- Cards stack without clipping

---

## 7. Visual consistency

- Dark theme by default (`#0b0f14` background, `#e6edf3` text)
- Domain accent colors (9 distinct hues)
- Consistent badge system (StatusBadge for evidence/attribution/DOI/confidence, Badge for tier/kind)
- Consistent panel/card/strip components
- KaTeX equations render correctly (except the two broken LaTeX instances noted in CQ-1/CQ-2)

---

## 8. Empty states

All list-based sections have empty states:
- "No subfields are listed in the release."
- "No topics are registered for this field."
- "No method relation is registered for this field."
- "No researcher is linked to this field in the available evidence."
- "No claim is registered directly against this subfield."
- "No record selected" (Guided Discovery)
- "No further validated connection" (Guided Discovery)

---

## 9. UX issues identified

### Issue UX-1: Search requires JavaScript

**Impact:** Visitors with JavaScript disabled cannot use search. All substantive content remains reachable through static navigation, but search is a key discovery tool.

**Severity:** Low — static navigation is a complete fallback.

**Can fix:** Add a noscript fallback or server-side search index. Considered optional.

### Issue UX-2: Institutions and Trends only in footer

**Impact:** Reduced discoverability for visitors who don't scroll to the footer. This was a deliberate trade-off to reduce choice overload in primary navigation.

**Severity:** Low — intentional design decision, documented.

**Can fix:** Could add a "More" disclosure in primary nav, but not required.

### Issue UX-3: No screen-reader testing

**Impact:** Cannot claim WCAG conformance without screen-reader validation.

**Severity:** Low — documented limitation requiring external tooling.

**Can fix:** Requires NVDA/JAWS/VoiceOver testing environment.

---

## 10. Conclusion

The website is usable and accessible for a first-time visitor. Four entry points are clearly differentiated. Navigation is keyboard-accessible with visible focus indicators. The main limitations are the lack of screen-reader testing and JavaScript-dependent search, both documented and not blocking.
