# Iteration 15 Report — Scientific Content Integrity, Structural Consistency, and Reader Experience

**Date:** 2026-12-17 · **Data release (unchanged):** `CONTENT-RELEASE-1.7`
**Live site:** https://sajjad-zeinali.github.io/chemical-engineering-landscape/
**Deployment run (code commit):** https://github.com/sajjad-zeinali/chemical-engineering-landscape/actions/runs/50113748781 (success; build + deploy)

This is an implementation iteration on the public snapshot only. Every issue
below was verified against Release 1.7 source records and the live site
before editing. No scientific record, claim status, evidence tier,
researcher attribution, publication metadata or registered relationship was
changed: `git diff` from the pre-iteration HEAD (`591a8ef`) touches no file
under `Data/` (verified: 0 diffs), `Site/package.json` or
`Site/package-lock.json`. The release checksum gate passes 133/133 files in
the builder and in CI.

## Overall assessment

**Before.** The site's science was strong and its evidence architecture
honest, but presentation repeatedly contradicted the records it summarised:
field pages said "No method relation is registered" while Section D named
methods by ID; headline counts used one definition (direct + subfield
claims) while the orientation footer used another (direct only); symmetric
cross-references were listed twice; learning-pathway sentences broke where
citation markers were stripped; the single UNSUPPORTED trend sat in the
main grid indistinguishable from supported signals; future-dated 2027
publications showed a bare year with no recorded-status explanation;
"Verified" conflated registry-metadata checks (921 of 1,000 claims) with
full-text verification (17 of 516 sources); and every field page opened
with counts and codes rather than an explanation a beginner could read.

**After.** Registered relations and document-derived mentions are visibly
separated everywhere they appear; every displayed count carries its
definition and truncated lists say "Showing X of Y"; unsupported trends are
separated and hidden by default; verification depth is quantified on the
pages that use the word "verified"; the 2027 records display their recorded
online-first status; every field opens with a beginner summary built from
its own Section A; pathway cross-references are working links; and 123,322
internal links validate with zero broken. The underlying gaps that remain
(missing vocabulary definitions, unregistered relations, metadata-only
verification) are now labelled at the point of use instead of being papered
over — they require authoritative data through the internal release
process (see "Corrections needed in a future internal release").

## Issue-by-issue verification and outcome

Status key: **FIXED** · **PARTIALLY FIXED** · **VERIFIED — NOT AN ISSUE** ·
**BLOCKED — REQUIRES AUTHORITATIVE DATA** · **DEFERRED**

### Priority 0A — Methods and technologies

Root cause found by tracing release records → builder → pages: the
registered relation register (`uses_method`, 122 edges to 27 distinct
methods; `employs_technology`, 63 edges) was extracted from field documents'
*Cross-references* tables. **27 of 67 fields have zero registered method
relations** (all of DOM-TF, DOM-BI, DOM-EM; FLD-PI-05/06; FLD-PS-01/02/03/04/06;
FLD-SE-01), yet every field's Section D explicitly names methods by `MTH-`
ID and Section E names technologies (incl. the `MTH-006/007` shorthand).
The relationships are genuinely absent from the register and genuinely
present in the documents. Inventing register entries in the public snapshot
would fabricate relationships, so the builder now derives **document-named**
methods/technologies mechanically (explicit IDs in Section D/E, expanded
shorthand, vocabulary-validated) and every page labels the two kinds
separately. Filters (Research Question Explorer) still use registered
relations only.

| Issue | Status | Evidence / fix |
|---|---|---|
| Field prose discusses methods but page says "No method relation is registered" (28 fields incl. FLD-EM-01, FLD-TF-01) | **FIXED** (presentation) | `Scripts/build_website_data.py` derives `doc_methods`/`doc_technologies` from Sections D/E; `fields/[id].astro` shows registered relations and document-named mentions as separate, labelled lists. EM-01: 0 registered, 11 named (MTH-006…030). |
| Domains report zero methods despite relevant methods in descriptions (DOM-TF/BI/EM/PS summaries) | **FIXED** (labelling) | Taxonomy domain summaries now say "registered methods" and the taxonomy panel explains the register's field coverage; field pages carry the document-named lists. |
| Method pages: "No formal definition recorded" for 34 of 56 methods | **PARTIALLY FIXED** | Pages now state completeness explicitly (22 of 56 carry definitions — MTH-035…056, which also carry `source_ids`; MTH-001…034 are name+kind only). The definitions themselves are **BLOCKED — REQUIRES AUTHORITATIVE DATA** (next release). |
| Technology pages: empty descriptions for all 14 | **PARTIALLY FIXED** | Pages state that no Release 1.7 technology entry carries a description (name+ID only; 0/14 verified) and show registered + document-named fields. Descriptions are **BLOCKED — REQUIRES AUTHORITATIVE DATA**. |
| 29 methods never registered in any field relation | **PARTIALLY FIXED** | Now visible via "Also named in field documents (not registered)" on method pages (e.g. MTH-010 → EM-01). Registering them is an authoritative-data decision (see below). |
| Filters/cross-navigation must reflect registered relationships | **FIXED** | Question Explorer method/technology filters unchanged (registered only) and now labelled as such; question pages distinguish registered from document-derived. |

### Priority 0B — Count reconciliation

Canonical definitions now used and labelled everywhere (builder
`field_guides.json` breakdowns; `Scripts/regression_iteration_15.py`
recomputes them independently from Release 1.7 for all 67 fields):

- **Linked claims** = direct claims (target = field) + claims targeting the
  field's subfields; **linked sources** likewise. Header stats, evidence
  section and orientation footer all show the breakdown.
- **Researcher links** = canonical faculty–field link records for the field.
- **Publication links on field pages** are *derived through mapped
  researchers*, labelled as such (never a direct field–publication claim).

| Issue | Status | Evidence / fix |
|---|---|---|
| FLD-EM-01 header (12 claims / 6 sources) vs Quick Orientation footer (9 / 4) | **FIXED** | Header was linked (9 direct + 3 subfield = 12; 4 + 2 = 6 sources), footer was direct-only, neither said so. Both now state "9 direct + 3 subfield = 12 linked". Regression-asserted. |
| FLD-TF-01 researcher counts orientation vs table | **FIXED** | Counts agreed (10 links = 10 distinct researchers); the defect was presentation — orientation silently sliced 5 of 10. Now "Showing 5 of 10 mapped researchers — full table below", and the table sits in a labelled collapsible. |
| Direct vs derived counted differently without explanation | **FIXED** | Every truncated list on field pages now says "Showing X of Y" (topics, questions, trends, researchers); derived publication counts are labelled "derived through those researchers". Question Explorer already stated totals; field question list capped at 40 now labels overflow. |
| Duplicate related-field lists | **FIXED** | Symmetric `related_to` pairs recorded in both directions rendered twice (verified live on FLD-EM-01: FLD-EM-02, FLD-EM-05 doubled). Builder-side page logic now deduplicates by record with combined relation notes and a unique-record count. The duplicative second "Continue exploring" panel was removed. |

### Priority 0C — Content presentation

| Issue | Status | Evidence / fix |
|---|---|---|
| Broken learning-pathway sentences after citation stripping ("…in /, then…") | **FIXED** | `strip-inline-citations.mjs` now repairs only mechanical remnants (dangling preposition/slash, empty parentheses). Verified on FLD-TF-01 Section I: "start with continuity and Navier–Stokes, then regime classification…" reads correctly; corpus scan of all 67 field pages finds no " in /", " in ,", "( )" remnants. |
| Missing links / field names in progressions and cross-references | **FIXED** | New `linkify-ids.mjs` rehype plugin linkifies validated IDs (`FLD-`, `TOP-`, `QST-`, `SUB-`, `MTH-`, `TEC-`, `SRC-`, `CLM-`) in code chips, plain text and ranges (`QST-TF-01`–`QST-TF-05`); only IDs present in generated data are linked; shorthand (`FLD-SE-06/07`) left as text. Validator: 123,322 internal links, 0 broken (+6,545 vs Iteration 14). |
| Blank or mismatched MTH identifiers in methods tables | **VERIFIED — NOT AN ISSUE** (with one repair) | Scan of all 67 documents: every `MTH-`/`TEC-` mention resolves to a vocabulary ID; no blank or dangling IDs. The `MTH-006/007/008/009` shorthand in Section D tables is now expanded by the derivation; generic prose mentions ("`MTH` data-driven") are authoritative text and were not rewritten. |
| Misleading empty states | **FIXED** | "No method relation is registered" now always paired with the document-named list or an explicit "neither registered nor named in Section D/E" statement. |

### Priority 0D — Trend integrity

| Issue | Status | Evidence / fix |
|---|---|---|
| UNSUPPORTED trends indistinguishable from supported signals | **FIXED** | Audit overlay classification: 5 SUPPORTED, 12 SUPPORTED_WITH_QUALIFICATIONS, 4 WEAKLY_SUPPORTED, **1 UNSUPPORTED (TRD-0009)**. Trends index now renders supported signals in the main grid; TRD-0009 sits in a separated panel, hidden by default behind a labelled toggle (explicit `?cls=UNSUPPORTED` filter also reveals it). Trend detail pages carry an "Unsupported signal — not an established trend" banner; weak support is labelled in place and on field pages. Records and provenance preserved. |

### Priority 0E — Publication-date integrity (PUB-0003)

**VERIFIED — NOT AN ISSUE** (date) + **FIXED** (labelling). PUB-0003 records
`year: 2027`, `publication_status: "Online-first / issue year not a confirmed
publication year"`, DOI `10.1016/j.partic.2026.11.005`, authorship verified
against Crossref (2026-12-12). Five further records share the pattern
(PUB-0006/0007/0015/0021/0059 — all six 2027 records are recorded
online-first). The defect was presentational: the page showed a bare future
year and never displayed `publication_status`. Publication pages now show
the recorded status, label the year as the issue year, and flag
future-dated records with guidance to check the publisher record. No date,
DOI or status was altered.

### Priority 0F — Researcher mapping reliability

Verified against recorded signals: all 150 PRIMARY links carry rationale
"publication-title match" / `DIRECT_PRIMARY`; **108 of 150 rest on exactly
one publication-title hit**, typically with declared-area (124/150) and/or
core-area (116/150) corroboration; 34 have no core-area hit. Audit notes
already recorded cases such as "PRIMARY retained on declared/core-area
corroboration; sole publication evidence has placeholder DOI…".

| Issue | Status | Evidence / fix |
|---|---|---|
| PRIMARY may overstate specialisation on thin evidence | **PARTIALLY FIXED** | No demotions (no defensible public-snapshot rule). Instead: researcher pages now display the per-mapping signal basis in plain language ("1 publication-title match…; declared research area also records this field; N evidence rows"), the collection-wide single-hit count (108/150) is stated where tiers are explained (researcher index + detail limitations), and field-page evidence cells show rationale + strength instead of a vague fallback. Tier-policy change remains an internal-release decision. |
| Publication-based vs declared-area evidence indistinguishable | **FIXED** | Signal line separates publication-title hits from core-area and declared-area hits per mapping. |
| Placeholder/unavailable DOI cases invisible | **FIXED** (already partially) | Publication pages already badge DOI/authorship status; researcher pages link those badges per publication. |
| Implying supervision/endorsement | **FIXED** (wording audit) | Existing non-endorsement disclaimers retained and strengthened on faculty pages; no availability language added. |

### Priority 1A — Scope and terminology

**FIXED.** "Global Research Trends" → "Research trends — qualitative
signals"; default meta description no longer says "global"; home, taxonomy,
field, trends and about pages now distinguish the international-discipline
taxonomy from the faculty dataset covering three Iranian universities
(UT, SUT, AUT). The collection is described as a curated research taxonomy
with a geographically limited faculty dataset. No global-representativeness
claim remains; none was added.

### Priority 1B — Taxonomy structure

**PARTIALLY FIXED** (by design, without redesign). The domain mix
(foundations / unit operations / application sectors / emerging frontiers)
is scientifically defensible for a single-parent hierarchy and is now
explained on the taxonomy page, with cross-references (now linkified)
carrying the other facets. Stable IDs and historical data preserved. A
multi-parent redesign was deliberately not attempted in a public snapshot.

### Priority 1C — Subfields (301)

**FIXED** (labelling). Subfield pages now badge "Indicative subfield" and
state they are taxonomy names under the 67 documented fields, not field
documents; taxonomy/home wording matches. No pages were generated to fake
completeness; the existing thin subfield pages already disclosed this and
were tightened.

### Priority 1D — Reading experience

| Issue | Status | Evidence / fix |
|---|---|---|
| Beginner introductions for 67 fields | **FIXED** | New "Beginner summary — start here" panel on every field page: the document's own Section A prose, markup-stripped, sentence-boundary truncated — 111–240 words (4 fields' Section A is under 150 words; stated on-page as the available text). Nothing invented: prerequisites/applications appear only where Section A states them. |
| Reading hierarchy | **FIXED** | Page order is now: beginner summary → counts with definitions → table of contents → quick orientation → field document (A–I) → evidence status → references → questions → collapsed researcher evidence table → deduplicated related records. Deep sections remain fully available. |
| Repetitive metadata / technical codes dominating reading | **PARTIALLY FIXED** | Status codes keep one-line plain-language glosses at first use (PARTIAL on field pages, verification-depth legend, per-field evidence notes); researcher evidence moved into a collapsible; IDs remain accessible for traceability but no longer headline lists. A full typographic de-emphasis pass is **DEFERRED**. |
| Learning pathways (links, prerequisites) | **FIXED** | See 0C. Summaries explicitly frame orderings as the document's suggested progression, not formal prerequisites. |
| Equations and examples | **VERIFIED — NOT AN ISSUE** / **DEFERRED** | Existing documents already carry Variables/Assumptions/Significance blocks (spot-verified FLD-EM-01 §B). No new worked examples were fabricated; adding supported examples is deferred to content releases. |

### Priority 2 — Evidence and verification communication

**FIXED** (presentation); full-text verification itself **BLOCKED —
REQUIRES AUTHORITATIVE DATA** (full texts are not in this repository).
New `VerificationLegend` component (Evidence Explorer `#verification-depth`,
every claim page, About) quantifies depth from the audit overlay: 921/1,000
claims `REGISTRY_METADATA_ONLY`, 37 `REGISTRY_FULL_TEXT_STATUS`, only 1
`FULL_TEXT_CONFIRMED`; 17/516 sources mention a full-text check, 16 an
abstract check. Each depth code is explained or explicitly left
uninterpreted. No status was upgraded.

### Priority 3 — Trends and global context

**FIXED** (wording + separation, §0D/1A). Limitations now state plainly:
qualitative signals are not bibliometric growth measurements; the faculty
dataset is three Iranian universities; disciplinary scope ≠ global faculty
representativeness. No statistics were fabricated.

## Methods and technologies completeness (all 70 records reviewed)

| Set | Count | With definition/description | Without | Registered in ≥1 field | Listed via documents |
|---|---|---|---|---|---|
| Methods (`MTH-001…056`) | 56 | 22 (MTH-035…056, with `source_ids`) | 34 (MTH-001…034) | 27 distinct; 29 never registered | all 56 named somewhere in Sections D |
| Technologies (`TEC-001…014`) | 14 | 0 | 14 | 14 distinct (63 edges) | all 14 named in Sections E |

No completeness was fabricated: absent definitions/descriptions are labelled
"not recorded", and document-derived mentions are labelled as mentions.

## Count-consistency results

- EM-01: direct 9 + subfield 3 = linked 12 claims; direct 4 + 2 = 6 sources
  — header, footer and evidence section agree (regression-asserted).
- TF-01: 10 researcher–field links = 10 distinct researchers = guide count
  = table rows; orientation labels its 5-row slice.
- All 67 fields: linked = direct + subfield (claims and sources) —
  recomputed independently in `Scripts/regression_iteration_15.py`
  (18/18 checks PASS).
- Registered method/technology counts per field match the relation register
  exactly (122 / 63 edges); document-derived flags never claim registration.

## Validation results

- Builder checksum gate: **CONTENT-RELEASE-1.7 133/133 files verified**.
- Production build: **2,962 pages** (local + CI).
- `Scripts/validate_website.py`: **123,322 internal links checked, 0
  broken** (+6,545 linkified cross-references); new Iteration 15 checks
  (EM-01 breakdown, TF-01 counts, pathway remnants, xref presence, trend
  separation, PUB-0003 status, method/technology completeness, legend
  anchor) pass. Evidence HTML 155,146 B < 400 KB budget; all Iteration 14
  budgets still pass.
- `Scripts/regression_iteration_15.py`: **18/18 PASS**.
- Local preview smoke test: home, EM-01, trends, PUB-0003, MTH-010,
  evidence all 200; unknown path 404. New controls are native
  `<details>`/checkbox/label elements (keyboard-operable by construction);
  no manual screen-reader session was performed, so no WCAG claim is made.
- **Pre-existing frozen-checksum mismatch (unchanged, reported precisely):**
  `verify_freeze_checksums.py` reports 106 verified, 3 problems —
  `Reports/CONTRADICTION_AND_EVIDENCE_GAP_REGISTER.json` (manifest
  `8db90342…` vs actual `fd0412dc…`), `Scripts/_phase1_1_bi_registry_append.py`,
  `Scripts/build_phase2_derived.py`. These files are untouched by this
  iteration (unchanged since the initial snapshot commits) and the
  validator's freeze semantics were not altered; the website's own
  Release 1.7 gate passes. Resolution needs an owner decision (restore exact
  bytes from the internal provenance copy, or annotate the manifest).

## Before / after performance (HTML bytes, local build)

| Page | Before | After | Δ |
|---|---|---|---|
| fields/FLD-EM-01 | 108,460 | 117,614 | +9,154 (beginner summary + derived lists) |
| fields/FLD-TF-01 | 99,555 | 107,890 | +8,335 |
| trends/index | 46,372 | 48,052 | +1,680 (separated unsupported panel) |
| publications/PUB-0003 | 16,145 | 16,786 | +641 (recorded status) |
| methods/MTH-010 | 9,309 | 10,673 | +1,364 (completeness + derived fields) |
| technologies/TEC-001 | 14,054 | 16,762 | +2,708 |
| evidence/index | 149,644 | 155,146 | +5,502 (verification-depth legend) |

Page count unchanged (2,962); the increases are the added explanations
themselves. Search/evidence shard payloads unchanged in structure.

## Commits and deployment

- `f3e4b69` feat(data): derive document-named methods, beginner summaries and count breakdowns (Iteration 15)
- `9f591e7` feat(site): honest methods, counts, trends, verification depth and beginner summaries (Iteration 15)
- `ea87c20` test: Iteration 15 validator checks and independent count regression (Iteration 15)
- `9c46e9a` docs: Iteration 15 changelog and scope notes (Iteration 15)
- plus this report commit (docs-only; site content identical to `9c46e9a`).
- **Final deployed code commit:** `9c46e9a` (report commit on top, docs-only).
- **GitHub Actions:** https://github.com/sajjad-zeinali/chemical-engineering-landscape/actions/runs/50113748781 — **success** (build incl. checksum-gated data generation + validation, then Pages deploy).

## Live-site verification (against deployed commit `9c46e9a`)

20/20 checks passed: EM-01 beginner summary, 9+3=12 breakdown,
document-derived methods label, "Showing 5 of 25", no duplicate related
field; TF-01 pathway repaired with xref links; trends renamed with
unsupported container hidden by default; TRD-0009 banner; PUB-0003
online-first status; MTH-010 completeness + derived fields; TEC-001
completeness note; evidence legend within size budget; taxonomy principle
panel; faculty signal line; question-page derived-methods note; home scope
wording; sitemap 200 with >2,000 URLs.

## Corrections needed in a future internal release (not made here)

1. **Register or formally decline** `uses_method`/`employs_technology`
   relations for the 27 fields with none (DOM-TF/BI/EM; FLD-PI-05/06;
   FLD-PS-01/02/03/04/06; FLD-SE-01), from their Section D/E tables — exact
   candidate lists are in `field_guides.json` (`doc_methods_unregistered`,
   `doc_technologies_unregistered`). Evidence: the release field documents.
2. **Vocabulary definitions** for MTH-001…034 and **descriptions** for
   TEC-001…014, each with sources; fix TEC-014's trailing full stop in its
   recorded name ("digital-twin platform.").
3. **Full-text verification pass** for the 921 `REGISTRY_METADATA_ONLY`
   claims (requires publisher full texts outside this repository) before
   any depth upgrade.
4. **PRIMARY tier policy review**: whether single-publication-title-hit
   PRIMARY links (108/150) remain PRIMARY under the mapping rules.
5. **Frozen-checksum disposition**: restore exact bytes or annotate the
   freeze manifest for the 3 mismatched files (owner decision).
6. Editorial cleanup in field documents: internal registry paths quoted in
   learning pathways (e.g. `Data/registry/sources_PS.json`) and generic
   "`MTH`" mentions without IDs.

No other scientific corrections were silently required by this iteration:
every Critical/High presentation defect was fixable in the presentation
layer without touching authoritative records.
