# Search Index Specification — Iteration 2

## 1. Generation

`Scripts/build_website_data.py` is the only generator. It verifies all 133 `CONTENT-RELEASE-1.2` files and the manifest self-hash before reading anything, then writes `Site/public/search-index.json` deterministically in release order. The file is included in `Site/src/data/website-data-manifest.json`, so `validate_website.py` detects drift. No runtime service builds or modifies the index.

Final output: **2,959 records**, 2,372,548 bytes raw / 336,927 bytes gzip. SHA-256: `4596ff446aade9cdd51510b63270dbeda11c2fd6a440cd1dec873f098bb04ea2`.

## 2. Record schema

| Field | Meaning | Used for |
|---|---|---|
| `id` | Canonical release identifier | Exact-ID lookup, relation targets |
| `type` | One of 12 entity types | Result grouping, type facet |
| `title` | Human-readable name / statement excerpt | Primary display and ranking. Never starts with an internal ID |
| `sub` | Short context (scope, journal/year, tier) | Secondary display and ranking |
| `text` | Normalised searchable text from meaningful descriptions only | Partial matching |
| `href` | Base-relative canonical destination | Navigation; no duplicate content |
| `domains` | Domain IDs derived from authoritative field/domain links | Domain facet and result context |
| `fields` | Field IDs where a direct field link exists | Result context |
| `unis` | Institution codes from validated faculty links | Institution facet |
| `evidence` | Claim audit status or trend classification (verbatim code) | Evidence facet and badge |
| `confidence` | Recorded claim or mapping confidence (uppercased) | Confidence facet |
| `authorship` | Publication authorship status (verbatim code) | Authorship facet and badge |
| `doi` | DOI status (verbatim code) | DOI facet and badge |
| `tier` | Source tier | Source context |
| `doc_status` | Field documentation status (COMPLETE/PARTIAL), kept separate from evidence | Field badge only |
| `rels` | Capped arrays of related IDs, by relationship kind | Discovery links in result cards |

Fields not applicable to a record are omitted, not filled with placeholders. No DOI value is written for `DOI_NOT_AVAILABLE`, `DOI_NOT_VERIFIED` or placeholder records; a real DOI value is included in source text only for `REAL_DOI`.

## 3. Text preparation

`clean()` removes display math delimiters, inline `[CLM-/SRC-/QST-/...]` markers and Markdown punctuation, normalises Unicode dashes to `-`, splits hyphenated and slash-separated terms into words, collapses whitespace and caps length. Field bodies are capped at 900 characters, publication and source text at 600, claim statements at 500; other descriptions at 1200. Internal IDs are deliberately **not** inserted into `text`, so arbitrary metadata cannot create noisy matches.

The browser applies the same normalisation to the query: lowercase, NFKD, dashes/slashes/commas/periods to spaces, whitespace collapse.

## 4. Relevance

1. Reject multi-term records that do not contain every term.
2. Score: exact title 120, title-start 80, title-contains 50, context 12, body 6, ID 3 per term.
3. Add 200 for an exact identifier query.
4. Break ties by original release order.
5. Cap rendering at 200 records with an explicit "showing first N of M" note.

Result counts reflect the records actually rendered; group counts are computed from the rendered set.

## 5. Supported facets and provenance

| Facet | Source in release | Applies to |
|---|---|---|
| Domain | `domains`, field `domain_id`, link-derived field domains | All records with a domain path |
| Institution | `faculty.university`, active `publinks` | Faculty, publications |
| Evidence status | `AUDIT_OVERLAY.json` claim status / trend classification | Claims, trends |
| Confidence | Claim `confidence`, faculty mapping `confidence` | Claims, faculty |
| Authorship status | `publications.authorship_status` | Publications |
| DOI status | `sources.doi_status`, `publications.doi_status_normalized` | Sources, publications |

Advanced facet controls are hidden when the currently selected type has no records carrying that metadata.

## 6. Deliberate exclusions

- No claims or subfields were invented; each corresponds to a release record.
- No word-similarity relationship is indexed.
- No relation target without a canonical route (`APP-*`, `PRC-*`, `SUB-*`) is offered as a link; `SUB-*` claims are mapped to their parent field only.
- The excluded PUB-0113 ↔ SUT-019 publication link contributes no faculty or institution facet value.
- No secrets, environment variables or private file content is read by the generator.
