# Taxonomy and Research Landscape Audit — Iteration 12

## Structural verification (100%)

- 9 domains, 67 fields, 301 embedded indicative subfields, 248 topics,
  406 questions — recomputed; **0 duplicate IDs** in any collection.
- Every field's `domain_id` resolves (0 bad). Every topic/question
  `source_ids` entry resolves (668 + 679 refs, 0 bad).
- Fields with **no** faculty mapping: FLD-EM-05, FLD-PI-06, FLD-RE-07,
  FLD-SE-07 — recomputed identically from `faculty_field_links.json`;
  website presents these as gaps (not hidden), consistent everywhere.
- Methods (56) / technologies (14) / trends (22) counts match derived
  metadata; trend records carry sources + limitations (dataset design,
  spot-checked via derived `trends.json` keys in Iter. 11).

## Semantic assessment (targeted)

- Domain→field placement spot-checked via field documents read in
  `EQUATIONS_MATHEMATICAL_AUDIT.md` (PI-04 petroleum/wellbore content sits
  correctly under its domain; BI-05 drug-delivery content coherent).
  No misplacement confirmed. Full semantic re-adjudication of all 67
  placements rests on Iteration 8's full read; this iteration found no
  contradicting evidence.
- Interdisciplinary inclusion (e.g. ML methods under EM, petroleum under
  PI): ChE relevance is explicit in field scope statements examined;
  no adjacent-discipline creep identified in sampled material.
- **No taxonomy additions recommended.** No important, defensible omission
  was established by this targeted audit; expanding scope to enlarge the
  dataset would violate the brief and the project's governance (additions
  belong in future content releases with sources, not audit patches).

## Cross-domain relationships

`relations.jsonl` (585 relations per derived metadata) exists and resolves
through the same ID system (0 unresolved in sampled recomputation of
claim/topic/question refs). A full relation-by-relation semantic audit
was out of targeted scope; no structural defects found.
