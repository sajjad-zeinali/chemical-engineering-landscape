# 08 — Search-facet alignment assessment and recommendation (Decision B)

## Recommendation

**Fix it in the next iteration: derive the faculty search-index confidence
values and the guided-discovery confidence notes from `display_confidence`
instead of canonical `confidence`.** This is a real, reproduced student-
facing defect (not a harmless internal inconsistency), the fix is a few
lines in the builder's derived-index layer, and it requires **no** change
to canonical release records, downloads, or claim-confidence semantics.

## What is happening (evidence)

I73 introduced a derived display layer: PRIMARY title-match links with thin
signals display at most Medium (`_display_confidence`,
`Scripts/build_website_data.py:126-137`; 15 of 488 links capped High→Medium,
12 faculty affected). I73 aligned researcher pages, field tables, the
faculty-index filter, publication context, methodology/about text, badge
hints, and downloads (both values exported). Two surfaces were left
indexing canonical confidence, documented at the time as a deferred schema
decision. This audit reproduced both leftovers live:

| Surface | Code | Behaviour |
|---|---|---|
| Researcher pages / field tables / downloads | `display_confidence` | Correct |
| /faculty/ index "mapping confidence" filter | `display_confidence` (`faculty/index.astro:18`) | Correct — verified live |
| **Global /search/ faculty facet + result badge** | canonical (`build_website_data.py:590-592`, badge at `search/index.astro:397`) | **Wrong** |
| **Guided-discovery edge notes (/explore/ data)** | canonical (`build_website_data.py:876, 917`) | **Wrong** |

### Reproductions (internal candidate, this audit)

1. **False High inclusion:** Search `Habib Ale-Ebrahim` + Confidence=HIGH →
   1 result, badge `Confidence: HIGH, MEDIUM`. His researcher page shows
   Medium on his only primary (FLD-EN-02) and Medium on all secondaries —
   no High anywhere. Same query scenario on /faculty/: High excludes him,
   Medium includes him. **The two filters on the same site disagree.**
2. **False Medium exclusion:** Search `Farhad Khorasheh` + Confidence=MEDIUM
   → "No matches in this collection". His two capped primaries (MA-04,
   RE-02) display Medium on his page.
3. **Discovery notes:** all **30/30** edges touching the 15 capped links
   (15 links × field→faculty + faculty→field) carry the note
   `Tier PRIMARY; confidence High` in `discovery-index.json` — including
   UT-031↔FLD-PS-04, whose edge sits beside a correctly-Medium UT-031↔EM-01
   edge in the same index, so Explore contradicts itself as well as the
   researcher pages.

### Census of impact (`evidence/search_facet_impact.csv`)

- False-High at person level (canonical set contains HIGH, display set does
  not): **AUT-013, AUT-014** (2).
- False-negative Medium (display contains MEDIUM, canonical set does not):
  **AUT-001, AUT-011, AUT-018, SUT-018** (4).
- No person-level facet error (other links mask the cap in aggregation):
  AUT-019, AUT-025, SUT-017, SUT-023, UT-031, W-AUT-016 (6) — though their
  discovery edges still misstate the capped link specifically.
- Claim records in the same facet are unaffected: claims carry their own
  `confidence` axis (incl. N_A), correctly labelled on claim pages. The
  defect is faculty-specific.

## Can a student reasonably interpret the displayed evidence level? No — in Search.

A student doing the site's recommended due diligence (filter researchers by
confidence, open the page, check signals) finds Search saying HIGH where
the researcher page — with its explicit cap-rule paragraph — says Medium.
Nothing on the search card explains that its badge aggregates *recorded*
rather than *displayed* confidence, and the aggregated multi-value badge
(`HIGH, MEDIUM, LOW`) doesn't even say which link each value belongs to.
The reasonable interpretations are all wrong: "this researcher has a
High-confidence primary" (false for AUT-014) or "the researcher page
downgraded it arbitrarily" (false — the cap is rule-based and documented
there). Trust impact is disproportionate to the 12-person census because
confidence filtering is the exact workflow sceptical students use to decide
whom to take seriously (Tasks 6/7).

## Smallest scientifically and technically sound correction

In `Scripts/build_website_data.py` only (derived layer; release untouched):

1. Faculty search row (`:590-592`): build `confidences` from
   `a.get("display_confidence") or a.get("confidence")` — the embedded
   faculty arrays already carry `display_confidence` (set at `:156`,
   before indexing). Upper-case and dedupe as today.
2. Discovery notes (`:876` links_by_field, `:917` links_by_faculty): use
   `l.get("display_confidence") or l.get("confidence")` from the link
   records (builder already attaches `display_confidence` to
   `files["links"]` at `:152`; implementer must confirm the
   `links_by_field/links_by_faculty` collections are built from those same
   mutated records — if built earlier, join via the existing
   `_signals_by_link`-style map instead).
3. Rebuild site data + site; retest acceptance cases below; run full
   regression (22/22) + `validate_website.py` (remember I77/R06b: read the
   whole regression output, not the tail).

**Explicitly unchanged:** release `confidence`/`evidence_strength` codes;
`links.json`/`faculty.json` payloads (already carry both values);
downloads (already export both columns); claim search rows; badge labels
on researcher pages. No manifest amendment, no STATUS_SEMANTICS change —
the semantics docs already describe the display layer; the index simply
joins it.

### Acceptance tests (all must pass post-fix)

- Search `Habib Ale-Ebrahim` + HIGH → no match; + MEDIUM → match; badge no
  longer contains HIGH.
- Search `Farhad Khorasheh` + MEDIUM → match.
- Faculty-index behaviour unchanged (AUT-014: High excluded, Medium included).
- `discovery-index.json`: 0 edges with "confidence High" on capped links;
  UT-031 edges read Medium for EM-01 and PS-04 alike.
- Facet value lists still offer HIGH/MEDIUM/LOW/N_A (claims and other
  faculty keep them populated); downloads still show both columns with 15
  capped rows differing.

## Severity rationale

**P2, confirmed.** Not P1: every destination page, the dedicated faculty
filter, and the downloads state the correct display confidence; a student
who clicks through is never misinformed — only the shortcut (facet+badge)
lies, for 12 of 101 researchers, in the direction of *overstating* evidence
for 2 and *understating discoverability* for 4. Not P3: it contradicts the
site's own pages on the exact attribute (confidence) the site teaches
students to check, and the fix is trivial. It should land before or inside
the code-cleanup phase (§11), since both touch the builder.
