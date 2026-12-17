# Remaining Barriers & Recommended Next Actions — Iteration 10

## Remaining barriers / qualifications (honest register)

### R1. No real screen-reader session has ever been run on this site
NVDA/JAWS/Firefox are absent from this environment; Narrator cannot be scripted for
auditable evidence. Everything AT-facing is therefore verified at the
accessibility-tree/DOM level only. Announcement *quality* (verbosity of badge
names+descriptions, live-region behaviour, MathML reading, browse-mode tables)
remains unverified with actual speech output. **This is the single largest residual
risk** and the reason the verdict is not an unqualified PASS.

### R2. Dynamic (Search/Explore) badge hints are screen-reader-text only
Sighted keyboard users browsing Search results get no visible hint from those badges
(they must open the record — where the full disclosure pattern lives). This was a
deliberate trade against hundreds of extra tab stops in 200-card result lists.
Screen-reader users *do* receive the hints inline (sr-only spans, verified present).

### R3. Evidence Explorer tab order is very long
~2,300 focusable links exist in the page DOM (capped rows are `display:none` until
"Show all"). Keyboard order is logical and trap-free, but traversing it raw is a long
journey; the intended path is filter/search first (which Iteration 9/10 kept intact).

### R4. WCAG PARTIAL rows
- **1.4.11 Non-text Contrast (PARTIAL):** input edges rely on fill+label rather than a
  3:1 boundary. Fix would be a visual change to control borders (possible small CSS
  bump: darken/lighten input border toward 3:1 against panel) — deferred as a visual-
  identity decision, not silently made here.
- **3.1.2 Language of Parts (PARTIAL):** no systematic audit; content is English.
- **4.1.3 Status Messages (PARTIAL):** live regions correctly marked up; real-world
  announcement behaviour untested (depends on R1).

### R5. NOT TESTED rows
1.4.12 Text Spacing; 3.3.1/3.3.3/3.3.4 (no applicable inputs exist). These are recorded
as NOT TESTED in `WCAG_MATRIX.md`, not assumed passing.

### R6. Inherited boundaries unchanged by design
Subfield pages without prose and inline ID codes in field documents (Iterations 8/9
L3/L4) are data-level matters requiring reviewed releases; this iteration changed no data.

## Recommended next actions (in order)

1. **Run the manual NVDA protocol** in `SCREEN_READER_RESULTS.md` (NVDA + Chrome or
   Firefox, ~30 minutes) on a machine with NVDA; record versions and any verbosity
   deltas against matrix rows 1.3.1 / 2.4.6 / 4.1.2 / 4.1.3. This closes R1/R4(4.1.3).
2. **Decide R4/1.4.11 visually:** if desired, raise input/select border contrast to
   ≥3:1 (one CSS variable) and re-verify with the computed-ratio method used here.
3. **Optional 1.4.12 test:** apply standard text-spacing overrides via bookmarklet/
   DevTools on two pages and confirm no clipping — 10-minute check formalising the
   NOT TESTED row.
4. **GitHub preparation readiness:** with (1) done, the site is ready to prepare for
   GitHub publication from a code-quality standpoint (static build, no secrets, no
   environment dependencies, validator-clean). Until (1) is done, any external
   accessibility statement should say "accessibility-tree and keyboard verified;
   screen-reader session pending" — never "WCAG conformant".

No further iteration is begun by this report; nothing has been deployed, published,
or pushed. Release 1.5 remains the authoritative data baseline, unchanged.
