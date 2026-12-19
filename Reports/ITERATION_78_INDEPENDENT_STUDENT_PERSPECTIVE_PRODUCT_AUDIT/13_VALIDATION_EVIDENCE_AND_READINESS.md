# 13 — Validation evidence and final readiness assessment

## Validators executed (read-only, against the audited dist)

| Check | Command | Result (this audit) |
|---|---|---|
| Website structural validator | `python Scripts/validate_website.py` | **0 errors, 0 warnings** — 3,006 pages, 160,863 links, exit 0 |
| Regression suite (full output read) | `python Scripts/regression_current.py` | **22/22 PASS**, exit 0 (R00–R10 incl. R06b confidence labels, R08 claim-source recomputation, R09 derived-docs equality) |

The I77 baseline (R06b repaired, 22/22) therefore still holds on the exact
build audited here; no regression from I73–I77 was introduced by the passage
of time or the I77 fixes, and none was hidden in a tail-only read.

## Independent recomputations (this audit; CSVs in `evidence/`)

- **Faculty confidence:** 488 links; exactly 15 capped High→Medium across 12
  faculty (AUT-001, AUT-011, AUT-013, AUT-014, AUT-018, AUT-019, AUT-025,
  SUT-017, SUT-018, SUT-023, UT-031, W-AUT-016); person-level facet errors:
  2 false-High, 4 false-negative-Medium (`search_facet_impact.csv`).
  Discovery edges touching capped links: 30/30 carry canonical-High notes
  (flattened from `discovery-index.json`, 14,790 edges).
- **PRC/APP rendering:** PRC definitions rendered 0/10; APP definitions
  rendered 9/9 on /applications/; PRC IDs occur on 29 built pages (24 field
  pages + /applications/); relations counterparties sparse (PRC-006: none)
  (`prc_coverage.csv`).
- **DIF-C2 census:** 33 × "candidate MTH addition" + 3 × PS-07 "(candidate
  MTH…)" = 36 rendered passages on 9 field pages (HTML counts, `dist/`).
- **Fragment methods:** 16 pages with "Fragment draft" badge; sampled pages
  each contain 2× Limitations headings + 1× "In plain terms" restatement.
- **Topics identity:** release ≡ Site copy (SHA-256 `39783760…`, 248/248
  records equal); root copy differs in 247/248 records.
- **Manifest chain:** `meta.json` release_manifest_sha256 equals the actual
  `RELEASE_MANIFEST.json` SHA-256 (`8e05a27d…`) — the I73-noted stale
  `public_copy` field does not affect the builder gate values audited here.
- **Page weight:** /questions/ 695 KB HTML, 406 cards, 8,271 DOM nodes
  (Playwright performance/DOM counts, localhost).
- **Route inventory:** 3,004 section index pages (`route_inventory.csv`) +
  404 + `/fields/` redirect ≈ the 3,005-page Astro build; validator's 3,006
  includes its own counting basis. Differences are counting-basis only.

## Browser evidence

Desktop 1280×900 and mobile 390×844 walkthroughs (§12 route list);
screenshots preserved: home desktop ×2, home mobile, EN-05 desktop/mobile,
MTH-053 (mobile funnel), compare mobile (overflow), MA-07 mobile, field-doc
table mobile. Live reproductions logged in §04/§08: search HIGH-retains-
AUT-014, MEDIUM-excludes-SUT-018, faculty-index A/B, `PRC-003` single-guide
result, compare overflow metrics (671 vs 375).

## Final readiness assessment

| Question (Iteration 78 §9) | Answer |
|---|---|
| Genuinely useful for the intended student audience? | **Yes** — Tasks 1, 2, 7, 9 pass cleanly; 3–6, 8 pass with bounded friction (F01/F02/F04/F06/F07). |
| Core workflows reliable? | **Yes** — exploration chains, neighbour differentiation, faculty/publication evidence handling, desktop compare/shortlist, honest empty states. |
| Confirmed issues to fix before further development? | **F01 + F02** (E1/E2, §11); DIF-C2 needs an owner decision, not engineering. F04/F05–F09 are quick/optional. |
| PRC + search-facet decisions require next-iteration implementation? | **Search facet: yes** (trivial, §08). **PRC: yes, in lightweight index form** (§07 Option C); detail pages deferred. |
| Stable enough to begin code optimization/cleanup? | **Yes, conditionally** (§11): E1 first or in-scope; freeze canonical semantics/checksums/DIF-C2; full-suite gating read completely; commit the uncommitted baseline first (owner act). |

## Verified observations vs recommendations vs owner decisions

- **Verified observations:** everything reported as reproduced/counted above
  (rendered behaviour, DOM metrics, CSV censuses, validator/regression
  outputs, live-site spot checks, git identities).
- **Recommendations (this audit):** F01 fix shape (§08), PRC Option C (§07),
  roadmap sequencing (§11), no-action positions on PI-08/BI meta-topics/
  canonical recalibration (§09).
- **Unresolved owner decisions:** (1) DIF-C2 A/B/C; (2) PRC surface scope
  approval (index vs defer); (3) whether/when to publish the I66–I77
  internal candidate to the public repository; (4) timing of the code
  cleanup phase relative to E1/E2. This audit decided none of these and
  implemented nothing.

**Bottom line:** Iterations 73–77 did what their reports claim — verified
here in the rendered product, not taken on trust. The remaining work is
small, well-scoped, and mostly builder/presentation-layer. The product is
ready for its fixes and for cleanup; it is not yet *published* in its
current form, and that publication decision belongs to the owner.
