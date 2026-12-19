# 05 — Navigation, search, and discovery assessment

## Information architecture

The IA is task-led and consistent: primary nav (Overview, Explore, Fields,
Researchers, Research questions, Trends, Institutions, Evidence, Search,
About) + persistent Shortlist pill; footer repeats a complete section list.
Breadcrumbs on every record page show the taxonomy path
(Home / Fields / Domain / Field). Three entry styles coexist coherently:
task cards (homepage), hierarchy browsing (/taxonomy/, /domains/), and
record-type explorers (/questions/, /faculty/, /evidence/). No orphan
record types were found — except processes, which have no surface at all
(F02), and the header-height cost of keeping all destinations visible on
mobile (F11).

Strengths worth preserving: `/taxonomy/`'s honest hierarchy explainer
(including "Only the 67 fields have full documents"); domain pages that
carry counts + field scopes + domain methods/technologies/trends in one
view; field "Explore this field's records" rails that turn a 3,000-word
document into linked entry points; subfield pages that firewall contextual
(parent-field) material from direct evidence.

## Search (global, /search/)

**Relevance is good where it matters.** Lay terms work: `clean water` →
FLD-EN-07 first (then subfields/topics/questions), `distillation` →
FLD-SE-01 first with match-type annotations ("Matches: title · exact
phrase"), `steam reforming` → claims/publications/topics across EN-02/PI-05.
Result cards carry type chips, domain context, status glosses ("Documentation
complete — …"), confidence badges, fields, researchers, publications, and
shortlist toggles. Empty state is genuinely helpful ("No matches… Try a
shorter term… Clear all filters") — verified live after the SUT-018 MEDIUM
test produced a (facet-caused) empty result.

**Defects, in impact order:**

1. **F01 — faculty confidence facet/badge use canonical confidence.**
   Reproduced both directions (AUT-014 false-High retained with
   `Confidence: HIGH, MEDIUM` badge; SUT-018 excluded by MEDIUM despite
   display-Medium primaries). The faculty index filter gets the same
   questions right, so the site contradicts itself. Claim confidence in the
   same facet is a separate, correctly-labelled axis — the fix is
   faculty-specific (§08).
2. **F02 — process records are unsearchable**: no `process` type in the
   search manifest (14 types, applications included, processes absent);
   `PRC-003` returns one guide (C-7) whose text mentions the ID. Students
   copy IDs from field documents and hit a wall.
3. **F06 — derived publications unlabelled on field cards** (SE-01 card
   lists particle-separation and insulin-signalling papers under
   "Publications:" with no derivation note).
4. Discoverability nit (not a finding): confidence/evidence/authorship/DOI
   filters sit inside a collapsed "Advanced filters" disclosure. The facet
   is findable, but a student hunting "high confidence researchers" may
   never open it. If F01 is fixed, consider surfacing the confidence select
   outside the disclosure — optional, with the caveat that claims also use
   this facet and the label must stay type-aware.

Shard loading is lazy per-type (search page HTML 8 KB) — performance design
is sound; F08 concerns the *questions index*, not search.

## Discovery (Explore, guides, related rails)

- `/explore/` offers problem chips (each linking to the anchored application
  card, whose serving-fields list continues the path) plus a structured
  record-type explorer ("This is a possible path, not a required hierarchy").
  The guided-discovery edges are honest about derivation *except* faculty
  confidence notes (F01: 30/30 capped edges say High).
- Question pages include Tier-3 glossed-term explanations and correctly
  scoped "researchers mapped to the parent field" (never question-specific
  claims) — the model other surfaces should copy for F06.
- Guides index cleanly separates promoted (28) vs fragment (16) explanations
  and worked examples/comparisons/pathways, with prerequisite semantics
  defined once and linked. The 16-fragment listing inherits F05's tension
  (labelled drafts whose substance I74 completed) but harms nothing —
  students are warned, not misled.
- Cross-reference linkification (FLD/TOP/QST/SUB/MTH/TEC/SRC/CLM) is
  pervasive in field documents and works under the base path; PRC is the
  sole ID family left as dead text (F02 fix extends the same plugin).

## Filtering consistency across explorers

| Surface | Faculty confidence basis | Verdict |
|---|---|---|
| Researcher pages | display | Correct (I73) |
| Field researcher tables | display | Correct |
| /faculty/ index filter | display (`faculty/index.astro:18`) | Correct — verified live |
| Downloads (CSV/JSON) | both `confidence` + `display_confidence` | Correct — verified header |
| Global /search/ facet + badge | **canonical** | **F01** |
| /explore/ discovery notes | **canonical** | **F01** |

Consistency elsewhere is high: questions filters document that methods/
technologies belong to the parent field and that one field's
document-named methods are deliberately excluded from registered-relation
filters; evidence filters separate evidence status, DOI status, and claim
confidence exactly as /methodology/ defines them.
