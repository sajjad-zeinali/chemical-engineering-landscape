# Spelling-Variant Search Recall Audit

Method: replicated the production stemmer (`stemToken`, search page
Iteration 51) in Python; corpus = canonical field/topic/method/
technology names + subfield scopes; variants tested against corpus
presence and stem equality; shard text checked for record-level impact.
Machine-readable: `spelling_variant_audit.json`. **No search code was
changed this iteration.**

## Already handled (no action)

- -ization/-izing/-ize → -isation/-ising/-ise; -lling → -ling: modelling,
  optimization, organization, utilization, stabilization queries all
  converge with corpus forms.
- Hyphenation: `norm()` maps hyphens/slashes to spaces on both query and
  record sides — "scale-up", "scale up", "scaleup"-style token splits
  are already equivalent at token level (scale+up). (Joined single-token
  "scaleup" remains a different token — acceptable; not a measured failure.)
- Plurals (-s, -ies→-y) handled.
- Abbreviations CFD/PSE/emissions goldens verified in I65–I69; CFD long
  form ("computational fluid dynamics") is present in record text, so
  multi-token long-form queries match via text tokens.

## Genuine measured failures (ranked remediation proposal)

| # | Variant pair | Stem equal? | Corpus impact | Proposal |
|---|---|---|---|---|
| P1 | behavior (query) vs behaviour (corpus) | **No** | 7 topic records use “behaviour” (TOP-RE-04, TOP-SE-12, TOP-EM-02, TOP-PI-02, TOP-PS-21, TOP-TF-02…); single-token US query misses them | Add stem equivalence `behaviour→behavior` (or curated token map) in `stemToken` |
| P2 | fertiliser (query) vs fertilizer (corpus) | **No** | TOP-PI-32 “Ammonia, fertilizers…” | Generalize rule: trailing `-izer→-iser` after consonant (fertilizer→fertiliser), or curated map entry; check false positives (e.g. “sizer” —none in corpus) |
| P3 | Abbreviation long forms (DEM, LBM, UHS) | n/a | Present in record text variably; CFD verified in text | Curated alias expansions only where long form verified in corpus text (EXPANSIONS-style, disclosed to user as existing UI does) |

Absent-from-corpus pairs (center/centre, fiber/fibre, labor/labour,
vapor/vapour, odor/odour, programme, catalogue, dialogue): no current
recall loss; **not** proposed for stemmer changes (avoid speculative edits).

## False-positive analysis

P1/P2 token-map entries are exact-token equivalences between established
British/American spellings of the *same* concept — no precision risk
beyond merging those tokens (desired). No edit-distance/fuzzy matching is
proposed anywhere.

## Regression tests for a future implementation iteration

1. Query “behavior” → TOP-RE-04/TOP-SE-12 in results; “behaviour” unchanged.
2. Query “fertiliser” → TOP-PI-32; “fertilizer” unchanged.
3. Goldens unchanged: CFD, PSE, emissions top results identical to I69.
4. “modelling”/“modeling”, “optimization” queries unchanged (already pass).
