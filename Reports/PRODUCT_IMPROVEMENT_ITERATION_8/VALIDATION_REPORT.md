# Validation Report — Iteration 8

Validation dimensions are kept separate: build success ≠ scientific correctness ≠ citation
support. Each check below states what it does and does not prove.

## Release integrity

| Check | Result |
|-------|--------|
| Release 1.2 manifest (133 files) | 0 mismatches; self-hash matches |
| Release 1.3 manifest (133 files) | 0 mismatches; self-hash matches (unchanged throughout) |
| Release 1.4 manifest (133 files) | 0 mismatches; self-hash matches; `file_count` = listed files |
| Builder integrity gate on 1.4 | Passed before writing any site data (133 files verified) |
| Phase 3 freeze | Not touched (no writes outside 1.4/Site/project scripts) |

## Structural / referential checks (recomputed, this iteration)

- Field documents: 67/67 with sections A–I; frontmatter counts match cited IDs (0 mismatches);
  every CLM/SRC/MTH/TEC/PRC/APP/TOP/QST identifier cited anywhere resolves (0 missing).
- Taxonomy: 248 topics → fields 0 invalid; 406 questions → topics 0 invalid; topic/question
  source references 0 dangling in canonical **and** split files (post-CORR-0022 recount = 0).
- Claims → sources: 1,301 links, 0 missing. Relations: 585 edges, 0 unresolved endpoints
  against the complete entity set.
- Counts: 9/67/301/248/406/56/14/10/9/22/1,000/516/101/219 all recomputed and equal to
  overlay `authoritative_counts` and site `meta.json`.

## Build and rendering

- Production build: **2,960 pages, 0 errors** (Astro). Existing project validator
  (`Scripts/validate_website.py`): **errors 0, warnings 0, pages 2,960, links 95,101**.
- Math scan over all built HTML: `katex-error` = 0, raw `$$` = 0, KaTeX-inside-`<pre>` = 0
  (whole site, not just EN-07/08 — the BI/EM/PI lone-line pattern renders cleanly).
- Spot checks in built HTML: EN-07 (4 KaTeX spans; sections A–I headings present), BI-01 (3),
  PI-08 (8), EM-02 (7), all 0 errors; PS-07 footer shows `CONTENT-RELEASE-1.4/fields/…`;
  PI-04 page contains the corrected r_d form; EN-04 page no longer contains CLM-EN00016
  anywhere (body or references list) and contains CLM-EN00024; field evidence panel and claim
  page show verification depth (`REGISTRY_METADATA_ONLY` present on CLM-BI00001 page).
- Internal-link spot check (FLD-TF-04 page targets): 0 broken of 26 sampled targets;
  full link validation is covered by the project validator (95,101 links, 0 errors).
- One transient Astro "Duplicate id" glob-loader warning per edited content file (I8-17);
  content directory contains exactly 67 files and built pages for the edited fields were
  verified correct, so the warning is a cache artefact of same-path updates, not lost content.

## Content-change verification

- Site data diff vs pre-change backup: only expected semantic diffs (meta release fields,
  overlay release field/note, institution `fields_basis` label, data-manifest hashes);
  `topics.json`/`questions.json` semantically identical (formatting only).
- Site content diff: exactly the 14 corrected field documents; site copies otherwise identical
  to Release 1.4 ( EN-01 YAML quoting and RE-06 line endings are builder/accounted-for
  derivations, verified by the builder's own output log: "quoted scalars: 1").
- Every CORR-0022 edit was applied by exact-string replacement (tool-verified single
  occurrences); the two equation corrections were verified against external standard sources
  (SHAP: Lundberg & Lee 2017 form via two independent expositions; Hawkins skin: journal
  article stating S = (k/k_skin − 1)·ln(r_skin/r_w) with r_skin the damaged-zone radius).

## What validation does NOT prove

- A clean build and zero KaTeX errors prove rendering, not correctness.
- Registry resolution proves identifiers exist and link up, not that a source's full text
  supports its claim (921/1,000 at metadata-only depth — now disclosed on the site).
- Scientific correctness of the 54 pages rests on the full reads documented in
  FIELD_BY_FIELD_SCIENTIFIC_AUDIT.md, not on any automated check above.
