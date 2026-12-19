# 04 — Prioritised findings register

Severity per Iteration 78 §6. "Confirmed" = reproduced in the rendered
candidate and/or recomputed from data in this audit. Machine-readable mirror:
`findings_register.csv`. Evidence files: `evidence/search_facet_impact.csv`,
`evidence/prc_coverage.csv`, `evidence/route_inventory.csv`, screenshots in
`evidence/screenshots/`.

| ID | Sev | Type | Status | Affected route(s) | Finding (short) |
|---|---|---|---|---|---|
| I78-F01 | P2 | Search / interaction | Confirmed | /search/, /explore/ (discovery notes) | Confidence facet/badge use canonical confidence; pages+faculty index use display confidence. Contradictions reproduced both directions. |
| I78-F02 | P2 | IA / content | Confirmed | (missing) /processes/; field §E tables; /search/ | PRC-001–010 definitions render nowhere; IDs unlinked and unsearchable to their definition. |
| I78-F03 | P2 | Content | Confirmed, owner-blocked | /fields/FLD-MA-01…08/, /fields/FLD-PS-07/ §D | 36 rendered "candidate MTH addition(s)" workflow-jargon passages (DIF-C2). A/B/C decision pending. |
| I78-F04 | P2 | Interaction / visual | Confirmed | /compare/ (mobile) | Comparison table overflows page on mobile (671px vs 375px); columns clipped/off-screen. |
| I78-F05 | P3 | Content / visual | Confirmed | /methods/MTH-035…055 (16 fragment pages) | Same explanation repeated across lede + fragment panel ("In plain terms") + vocabulary panel; two Limitations sections; "Fragment draft" badge over now-complete text. |
| I78-F06 | P3 | Search / content | Partially confirmed | /search/ result cards | Field cards list mapped researchers' publications without "derived through researchers" label; may be misread as field publications. |
| I78-F07 | P3 | IA | Confirmed | /subfields/SUB-PS-01-04/ | "process simulation" subfield page never mentions FLD-PS-02 (Process Modelling and Simulation); shows PS-01 synthesis context instead. |
| I78-F08 | P3 | Performance / density | Confirmed | /questions/ (also /topics/, /subfields/ indexes lesser) | All 406 question cards rendered eagerly: 695 KB HTML, 8,271 DOM nodes; no pagination/show-more (filters hide via JS). |
| I78-F09 | P3 | Content (microcopy) | Confirmed | /taxonomy/, /questions/, /methodology/ | Internal wording leaks: "(Maintainer note…)" on taxonomy page; "Tier-3" unexplained label on question pages; Methodology says applications are "rather than standalone records" while /applications/ exists. |
| I78-F10 | P3 | Content | Confirmed (known I76) | /fields/FLD-EN-05/ §E | Loose parenthetical "`PRC-004` is PSA but the absorber is a packed column" confuses process vs technology on the CCS page. |
| I78-F11 | P3 | Visual | Confirmed | all pages (mobile header) | Mobile header nav wraps to a 237 px four-row block with no collapse; content starts below ~28% of viewport height. No overflow; all links reachable. |
| I78-F12 | P3 | Structural | Confirmed | Data/taxonomy/topics.json (non-student) | Root topics copy is stale (247/248 records differ from release, pre-I75); Site copy is builder-generated & byte-identical to release. Zero student impact; maintainer drift risk. |
| I78-F13 | P3 | Structural / content | Confirmed, low impact | /fields/FLD-PI-08/ | Six-industry grab-bag field (3,609-word page) is navigable via scope line + 6 subfields + 7 industry topics; no split recommended. |
| I78-F14 | P3 | Documentation | Confirmed | README.md; live site | README deployment note ("may still serve 1.7", "2,989 pages") is stale vs live 1.11-era `a2949f6` build and internal 3,005-page build. Refresh at publication act. |

## Finding details

### I78-F01 — Search confidence facet contradicts researcher pages (P2, confirmed)
- **Task:** 6/7 (explore universities; find professors by evidence strength).
- **Evidence:** Builder derives `display_confidence` (I73 cap) for faculty
  pages/downloads/faculty-index, but the global search faculty row is built
  from canonical `confidence`
  (`Scripts/build_website_data.py:590-592`), and discovery notes use
  canonical too (`:876`, `:917`). Live reproduction: Search `"Habib
  Ale-Ebrahim"` shows `Confidence: HIGH, MEDIUM` and survives a HIGH facet,
  while /faculty/AUT-014/ displays Medium on every link and the faculty
  index excludes him under High / includes him under Medium. Reverse:
  `"Farhad Khorasheh"` + MEDIUM facet → "No matches", although his capped
  primaries display Medium. Census: 15 capped links, 12 faculty; 2 false-High
  persons (AUT-013, AUT-014), 4 false-negative-Medium persons (AUT-001,
  AUT-011, AUT-018, SUT-018); all 30 discovery edges touching capped links
  carry canonical "confidence High" (`evidence/search_facet_impact.csv`).
- **Why it matters:** a student filtering by confidence — the site's own
  recommended scepticism habit — gets silently different answers in Search
  vs Researchers, and a badge (`HIGH`) that no linked page corroborates.
- **Resolution:** §08 (display-confidence in search shard + discovery
  notes; canonical/downloads/claims untouched). **Not** P1: pages, faculty
  index, and downloads are correct; impact is bounded to one facet/badge.

### I78-F02 — Process records have definitions that render nowhere (P2, confirmed)
- **Task:** 3/5 (what is this industrial process; follow connections).
- **Evidence:** `vocab.json` processes PRC-001–010 carry 40–54-word
  definitions + source_ids (PRC-006: definition present, `source_ids`
  absent — see §07). Across all built HTML: definition text found on
  **0 pages for 10/10** processes; IDs appear only as plain text/code on
  29 built pages (24 field pages + /applications/ for PRC-006; e.g. SE-01
  §E `PRC-003` table). The linkifier
  (`linkify-ids.mjs`) has no PRC family, so IDs are dead text. Search:
  `PRC-003` → exactly 1 result (guide C-7); `steam reforming` → 14 results,
  none a process record. Contrast APP: 9/9 definitions render on
  /applications/ with serving fields. (`evidence/prc_coverage.csv`.)
- **Why it matters:** processes (distillation, swing adsorption, steam
  reforming, gasification…) are the cross-field objects a student most needs
  defined once, canonically; today each appearance must be re-inferred from
  surrounding prose, and the SE-01-vs-PI-05 "science vs application of
  distillation" distinction I76 wrote into PRC-003's definition is invisible.
- **Resolution:** §07 — lightweight processes index + anchors + linkify +
  search records. Not P1: field §E prose still describes each process in
  context; no false information is presented.

### I78-F03 — DIF-C2 workflow jargon on nine field pages (P2, confirmed, blocked)
- **Evidence:** rendered census — "candidate MTH addition" ×33 (MA-01×5,
  MA-02×1, MA-03×5, MA-04×1, MA-05×7, MA-06×4, MA-07×6, MA-08×4) + PS-07
  "(candidate MTH…)" ×3 = 36 passages (I76 source census: 37 incl. one
  truncated MA-08 entry). Technical content is sound; the defect is
  taxonomy-workflow language where a student expects method names.
- **Resolution:** owner decision A/B/C (§09); audit recommendation unchanged
  (C hybrid, B fallback). Passages preserved verbatim in this audit.

### I78-F04 — Compare table overflows on mobile (P2, confirmed)
- **Evidence:** at 390×844, /compare/ (2 shortlisted fields) reports
  `scrollWidth 671 vs clientWidth 375`; screenshot shows the second record's
  "What it covers" cell clipped mid-word at the viewport edge and the third
  column off-screen (`evidence/screenshots/07-compare-mobile-390.png`).
  Desktop (1280) renders correctly. Unlike field-doc tables (contained
  `overflow-x:auto` boxes), the compare overflow is page-level.
- **Why it matters:** Task 8 (compare/shortlist) is a core workflow; on
  phones a student must horizontally pan the whole page to read a column.
- **Resolution:** contain overflow in a table wrapper like field docs as a
  minimum; preferably stack record cards vertically ≤~640px (each record's
  dimensions in sequence) — interaction design choice for the implementing
  iteration, not specified here beyond the acceptance behaviour.

### I78-F05 — Fragment method pages repeat themselves (P3, confirmed)
- **Evidence:** all 16 fragment-badge method pages (MTH-035–055 set) render:
  definition lede (= first sentence of the fragment explanation), fragment
  panel whose "In plain terms:" repeats its own Explanation verbatim, then a
  Vocabulary explanation panel with a second Limitations section (HTML count:
  2× "Limitations" + 1× "In plain terms" on every sampled fragment page;
  browser text of MTH-053/MTH-041, 926/900 words). The "Fragment draft
  explanation" badge sits above content I74 completed — provenance-honest
  (I77) but a student cannot tell what is still draft.
- **Resolution:** presentation rule — when a vocabulary panel exists, suppress
  the duplicated "In plain terms" restatement and either collapse the
  fragment panel behind its provenance label or merge (governance: edu-layer
  re-audit remains the full fix; the presentation dedupe needs no new
  evidence). Optional-but-cheap; bundle with F01/F02 iteration.

### I78-F06 — Search cards present derived publications unlabelled (P3, partially confirmed)
- **Evidence:** Search `distillation` → FLD-SE-01 card lists "Publications:
  CFD–DEM investigation on particle separation…; Insulin Signaling Pathway
  Model in Adipocyte Cells" — publications of mapped researchers, not
  distillation papers. Field pages/discovery label this derivation
  ("Derived through mapped researchers; not a direct field–publication
  link"); the search card does not. Label absence confirmed; student
  misreading inferred (hypothesis).
- **Resolution:** card microcopy ("Publications by mapped researchers") or
  omit publications from field cards. One-line template/builder text change.

### I78-F07 — SUB-PS-01-04 never points to the simulation field (P3, confirmed)
- **Evidence:** /subfields/SUB-PS-01-04/ ("process simulation", parent
  PS-01) contains **0** mentions of FLD-PS-02 / "Modelling and Simulation";
  its contextual content is PS-01 synthesis topics/methods. Field ledes
  disambiguate ("choosing what to build is FLD-PS-01" on PS-02), but the
  subfield landing page itself misdirects.
- **Resolution:** builder cross-reference when a subfield name collides with
  another field's object (generic rule), or a PS-01-specific note. Bundle
  optionally with F01/F02; do not rename the registered subfield by fiat.

### I78-F08 — Questions Explorer renders 406 cards eagerly (P3, confirmed)
- **Evidence:** /questions/ HTML 695 KB, 8,271 DOM nodes, 406 question links
  present before filtering; filters hide cards via JS (no pagination).
  Localhost loadEvent 328 ms — real networks/devices will pay more, and
  mobile scrolling/finding is burdened until a filter is set. Topics (176 KB)
  and subfields (134 KB) indexes are lesser versions of the same pattern;
  /evidence/ already paginates ("show more") proving the pattern exists.
- **Resolution:** optional show-more pagination (e.g. first 50 + reveal), or
  progressive rendering. Performance polish, not correctness.

### I78-F09 — Internal microcopy leaks (P3, confirmed)
- /taxonomy/: "(Maintainer note: field identifiers are stable at version
  1.0.)" — internal note verbatim on a student page (only occurrence in dist).
- Question pages: "Approved Tier-3 contextual explanations…" — "Tier-3" is
  never defined for students (surrounding sentence does explain scope/
  provenance, hence P3 not P2).
- /methodology/: applications "appear inside field pages (Section F) rather
  than as standalone records" — stale since /applications/ (index cards, no
  detail pages) exists; sentence should say so.
- **Resolution:** three wording edits (presentation layer; taxonomy note is
  Site-source text, not release data).

### I78-F10 — EN-05 PRC-004 parenthetical (P3, confirmed; known since I76)
- Rendered §E: "`PRC-004` is PSA but the absorber is a packed column
  (TEC-004)" — a student meets an unexplained correction of the collection's
  own tag. I76 deliberately did not propagate it into PRC-004's definition
  (SE-04 authoritative). Field-doc wording correction belongs to a governed
  content amendment; F02's surface will also soften it by giving PRC-004 a
  canonical definition to link to.

### I78-F11 — Mobile header height (P3, confirmed)
- At 390px the primary nav wraps to four rows; header block ≈237 px tall
  before content begins (screenshot 03). No horizontal overflow anywhere
  tested; all destinations reachable. A collapse control is optional polish
  (it introduces its own discoverability trade-off; footer nav is complete).

### I78-F12 — Stale root topics.json (P3, confirmed; zero student impact)
- `Site/src/data/topics.json` is **byte-identical** to the release topics
  (builder-generated, `build_website_data.py:1198`) — normal generated-copy
  duplication, not a defect. Real hazard: root `Data/taxonomy/topics.json`
  (frozen lineage, never read by the builder) differs from release in
  247/248 records (pre-I75 stub descriptions, e.g. TOP-BI-01 166 vs 437
  chars). A maintainer editing the root copy would change nothing on the
  site — confusing, but invisible to students.
- **Resolution:** at the next release-governance act, mark/regenerate the
  root copy as frozen provenance (or document builder authority where
  editors will look). Not an urgent fix.

### I78-F13 — PI-08 grab-bag scope (P3, confirmed; student impact now low)
- FLD-PI-08 spans beneficiation→kraft pulping→nuclear fuel cycle under one
  field (scope line now states the shared-unit-operations logic; 6 subfields,
  7 industry-named topics, 9 questions; page 3,609 words). A cement-only
  student must pass pulp/paper content, but topics/subfields are
  industry-separable and §A documents boundaries. Splitting is a taxonomy
  decision with identifier consequences — **not recommended** on student-
  experience grounds alone; revisit only if taxonomy governance reopens it.

### I78-F14 — README/deployment-note staleness (P3, confirmed)
- README (working tree) says the site has "2,989 pages" and warns the live
  deployment "may still serve CONTENT-RELEASE-1.7". Live footer reads
  CONTENT-RELEASE-1.11 (build from `a2949f6`); internal candidate builds
  3,005 pages. Refresh both numbers at the publication act (owner-gated).

## Assessed with no defect (recorded to prevent re-litigation)

- **BI-36/37/40 meta-topics:** descriptions now state their cross-unit /
  curated-evidence roles explicitly (TOP-BI-36 "Distinct from the
  unit-operation topics…"; TOP-BI-37 "a curated-evidence topic"); pages are
  coherent. Taxonomy-intent review remains an owner governance question with
  no demonstrated student harm. No finding.
- **Claim-confidence facet (Search):** claim records' `confidence` (with
  N_A) is a different axis from faculty link confidence and is labelled as
  claim confidence on claim pages; no contradiction found there. F01 is
  faculty-specific.
- **"NO_CITABLE_DATA_FOUND" tokens** on claim/about pages are documented
  status vocabulary ("explicit statuses, never blanks"), explained in
  /methodology/ and /about/ — acceptable transparency, not a leak.
- **Header fit at 1280px:** an apparent "Abou…" crop in scaled screenshots
  was investigated; bounding-box/scroll metrics show the About link fully
  rendered (2 px gap to the Shortlist pill). Recorded as tight spacing,
  not a defect.
