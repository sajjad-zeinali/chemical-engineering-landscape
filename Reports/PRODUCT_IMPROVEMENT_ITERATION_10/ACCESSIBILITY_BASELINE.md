# Accessibility Baseline & Scope — Iteration 10

**Date:** 2026-12-17 · **Site examined:** Iteration 9 production build (Release 1.5 data)
**Method:** template/source review + headless Chromium (CDP) keyboard walks with
element-identity tracking, DOM-semantics probes on 13 page types, axe-core 4.x scans
(injected from a temp folder; not a project dependency), Chrome accessibility-tree
(`Accessibility.getFullAXTree`) inspection, and computed contrast ratios from the CSS
palette. Screenshots: Iteration 9 report + fresh CDP captures.

## Scope boundary

This iteration audited the *website layer* (templates, shared components, CSS, inline
scripts). Scientific content inside field documents (release data) was inspected only
for its presentation semantics (headings, math markup, tables), not re-audited
scientifically — Iterations 7–8.2 own that, and no data changes were permitted here.

## Baseline measurements (before any Iteration 10 change)

| Area | Baseline result |
|---|---|
| Automated scan (axe-core, default rules) | **0 violations** on home, search, fields, explore, evidence, field, topic, question, researchers index, about |
| Landmarks | Header banner, labelled primary nav, single `<main>`, footer contentinfo, labelled breadcrumb/footer navs — consistent on all sampled pages |
| Headings | Exactly one `<h1>` per sampled page; **no level skips** in DOM order on any sampled page |
| Form controls | 0 unnamed focusable elements on all sampled pages; every input/select has `aria-label` or `<label for>` |
| Images | **None** on sampled pages (no `<img>` content) — nothing to alt-text |
| Math | KaTeX renders MathML alternatives (field page: 30 `.katex` / 30 `<math>`) |
| Contrast (computed, sRGB luminance) | Body text 16.27:1; muted text 7.92:1 (on bg) / 6.69:1 (on badge bg); links 10.50:1; weakest badge pair 6.02:1; focus outline 9.67:1 — all ≥ AA thresholds |
| Keyboard (baseline walks) | Tab order logical, solid 2 px focus outline on every sampled stop, no traps — **but see F1** |
| Tables | `<th scope="col/row">` present on sampled data tables; contained horizontal scroll on narrow widths |

## Screen-reader availability audit (this environment)

| Tool | Present? | Evidence |
|---|---|---|
| NVDA | **No** | Not in `Program Files`, `(x86)`, `%LOCALAPPDATA%\Programs`, or PATH |
| JAWS | **No** | No `Freedom Scientific` directories |
| Firefox | **No** | Not installed (program files or PATH) |
| Windows Narrator | Present (`System32\Narrator.exe`) | Not drivable/capturable headlessly — no speech output channel; a scripted "session" would be theatre, so none is claimed |
| Chrome (AT-exposed AX tree) | **Yes** | CDP `Accessibility.getFullAXTree` — the same tree Chrome exposes to screen readers |
| Edge | Yes | Not needed; Chrome AX tree used |

Conclusion recorded up front: **no genuine screen-reader session was possible in this
environment.** Section 4 of the brief's fallback path (AX-tree inspection + precise
manual protocol) is therefore the validation strategy, documented in
`SCREEN_READER_RESULTS.md`.

## Confirmed baseline defects (carried into PRIORITIZED_FINDINGS.md)

- **F1 (critical):** Skip link does not move focus (`<main>` lacks `tabindex`); activation
  leaves `document.activeElement === BODY`.
- **F2 (major):** Status explanations depend solely on `title` (`StatusBadge.astro:46`);
  dynamically rendered badges (Search/Explore JS) have no explanations at all.
- **F3 (major, found by this iteration's 320 px test):** Field/claim pages overflow
  horizontally at 320 CSS px (scrollWidth 364) due to `white-space: nowrap` badge pills
  (widest pill 329 px).
- **F4 (minor):** Page tab order on Evidence Explorer is very large (~2,300 focusable
  links in the DOM census, mostly capped table rows). Filters mitigate; no restructure
  attempted (documented, not "fixed").
- **F5 (minor/cosmetic):** Badge label and code rendered with no visual gap in
  server-rendered badges (Astro trims the inter-element space).
