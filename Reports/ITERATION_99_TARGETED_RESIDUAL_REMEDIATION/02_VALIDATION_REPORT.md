# 02 — Validation report

## Commands run (all from repository root unless noted)

| Check | Result |
|---|---|
| `python Scripts/build_website_data.py` | PASS — release 1.12 verified (125 files); discovery nodes 2,997, edges **15,127** (was 14,952), **skipped edges 0** (was 9) |
| `cmd /c npm.cmd run build` (in `Site/`) | PASS — 3,022 pages built |
| `python Scripts/regression_iteration_99.py` | **PASS — 24/24 checks** (see below) |
| `python Scripts/regression_iteration_96.py` | PASS — 13/13 (no Iteration 96 behaviour regressed) |
| `python Scripts/regression_iteration_15.py` | PASS — 25/25 current-release checks |
| `python Scripts/validate_discovery_relationships.py` | PASS — nodes 2,997, edges 15,127, **errors 0, warnings 0** (skipped-edge warning gone) |
| `python Scripts/validate_website.py` | PASS — exit 0; errors 0, warnings 0, pages 3,023, links 164,981; regenerated report byte-identical (no diff) |

### regression_iteration_99.py coverage

- **I95B-01:** for all 67 fields, trail "Related fields" set equals an
  independently recomputed undirected FLD↔FLD `related_to` closure from
  `relations.json`; PS-03/PS-05/PS-06 pinned individually; PS-01↔PS-02 hop
  preserved both ways; EN-01 pinned as representative; zero duplicate
  `(src, id, rel)` edges; zero dangling endpoints; register still 893 records;
  reversed edges carry the other-field note.
- **I95B-02:** `skipped_edges == 0`; PUB-0166 absent from nodes/edges and from
  the search faculty shard; AUT-009 links PUB-0165 only; release 1.12
  `publications.json` unchanged (219 records, PUB-0166 `superseded_by`
  intact).
- **I95B-06:** `short()` unit checks (word boundary; identifier never
  severed); census: no discovery node `sub` ends in a severed identifier;
  EN-01 `sub_full` present and longer than `sub`, containing FLD-EN-02.
- **Dist checks:** institutions cell text; Show-all `preventScroll` +
  focusable headings; deep-link scroll calls; `sub_full` in the built bundle.
  (Initial run falsely failed the last four because Astro extracts the page
  script to a minified chunk — assertions now search page + chunks; the
  underlying behaviour was then verified live in the browser below.)

## Live browser verification (local preview of rebuilt `dist/`, Chromium)

- **I95B-01:** `/explore/?path=FLD-PS-03` — groups now include
  "Related fields 5" (Biochemical Engineering, Autonomous Laboratories,
  Process Monitoring…, Reactor Design, Polymerization Reaction Engineering),
  each noted *"Recorded in the other field's cross-references as a related
  field."* — matching the field page's related rail. PS-05 mobile trail
  likewise shows "Related fields 3". Screenshot `01`, `03`.
- **I95B-03:** `/institutions/` cell renders
  `FLD-EM-05, FLD-PI-06, FLD-RE-07, FLD-SE-07 / 67`. Screenshot `02`.
- **I95B-04:** Focused the SE-05 "Show all" button and pressed **Enter** with
  the keyboard: group expanded (11/11 visible) and `document.activeElement`
  is the group `<h3 tabindex="-1">` ("Related fields 11") — focus preserved,
  not dropped to body.
- **I95B-05:** Fresh loads of `?path=FLD-EN-01` (desktop, scrollY 963, current
  card at viewport top) and `?path=FLD-PS-05` at 390 px (scrollY 1,885, card
  at top) land on the trail. Plain `/explore/` without a path is unchanged
  (scrollY 0, picker first).
- **I95B-06:** EN-01 current card sub now ends "…hydrogen system chain is…"
  (word boundary; no severed `FLD…`), and its `title` attribute carries the
  full text ending "…chain is FLD-EN-02".
- **Responsive:** no horizontal overflow at 390×844 on the mobile trail
  (scrollWidth = clientWidth = 375).

## Scientific-content integrity

- Canonical release 1.12 files untouched (builder reads them read-only and
  verifies all 125 checksums before generating; regression asserts the
  219-record publications file and 893-record relation register are intact).
- Generated `relations.json`, `publinks.json`, `pubs.json`, `faculty.json`
  show **no diff** against baseline. All regenerated diffs are: reversed
  discovery edges (+175), superseded-link exclusion in derived indexes, and
  word-boundary truncation points in display strings.
- No new relationships were asserted in the register; reversed discovery
  edges are presentation traversal of already-recorded relevance, labelled
  with their true (other-field) provenance.

## Unresolved / deferred (explicit)

1. **Canonical PUB-0166 publink cleanup** — the superseded link row in
   release `publication_links.json` (and the `publication_count` basis that
   counts publinks rows) can only change via a new governed content release
   with correction history. Derived website outputs no longer surface the
   duplicate anywhere. *(Next content amendment.)*
2. **PS cross-reference census** — reciprocal register edges beyond those
   already recorded (PS-01↔PS-06, PS-01↔PS-03, PS-02↔PS-03, PS-02→PS-07/EM-01
   reverses, PS-04 `uses_method` type adjudication) need per-row evidence
   assessment; discovery traversability no longer depends on them, but the
   register itself is unchanged by design.
3. I95B-07…13 (thin rails, fragment duplication, mobile header, questions
   density, flow reading order, zero-connection picker nodes, WE typography)
   were out of scope for this iteration and remain as dispositioned in the
   95B audit.

## Limitations

- Browser verification was performed on the locally rebuilt candidate, not
  the lagging live deployment (publishing remains the owner's act).
- Keyboard verification covered the Show-all control's Enter activation and
  focus landing; no full screen-reader session was run.
- `Site/dist/` is git-ignored build output; the committed change set is the
  builder/template sources plus regenerated derived data listed in
  `01_IMPLEMENTATION_REPORT.md`.
