# Abstract Evidence Intake Specification (READY_FOR_INPUT, nothing ingested)

Status: specification only. Zero admissible abstracts/full texts exist
in project records (I69 audit, reconfirmed I70: canonical/derived
publication schemas carry no abstract field; internal repo identical).
No external content was fetched. This spec defines what a future,
separately authorized intake must supply before any abstract may be used.

## Required record (minimal template)

```json
{
  "intake_id": "ABS-0001",
  "publication_id": "PUB-xxxx",
  "doi": "10.xxxx/yyyy",
  "title_match": {"basis": "doi|exact_title|verified_title", "similarity": 1.0},
  "source": {"type": "publisher|repository|other", "name": "Wiley|PMC|…",
             "url_or_stable_id": "https://… or arXiv:…"},
  "retrieved_on": "2026-… (ISO date)",
  "abstract_text": "…exact text as retrieved…",
  "completeness": "complete|truncated",
  "evidence_tier": "T1_fulltext|T2_abstract",
  "topic_claims": [{"topic_id": "TOP-…", "excerpt": "…supporting span…", "rationale": "…"}],
  "adjudication": {"status": "discovery_only|provisional_support|activation_support|rejected",
                   "by": "AI-led|…", "date": "…", "notes": "ambiguity/limits"},
  "independence": {"duplicate_group": "G1|…|none", "counts_toward_independence": true}
}
```

## Validation rules for intake (future validator)

1. `publication_id` resolves; DOI/title match basis recorded and ≥ exact
   or verified-title equality — fuzzy title guesses inadmissible.
2. Source URL/stable ID present; source type in enum; retrieval date
   present and ≤ adjudication date.
3. Completeness explicit; truncated abstracts capped at provisional.
4. Attribution independently verified via active publink (abstract never
   creates attribution).
5. Topic claims cite excerpt spans; sibling-topic discrimination must
   quote the discriminating span, not keywords.
6. Duplicate-group membership recorded; independence counting collapses
   groups (F13 logic extends to abstract-supported records).
7. Retention: intake file versioned alongside register; superseded
   abstracts retained with status, never deleted.

## Promotion combinations (unchanged from I69 policy)

Activation requires T1/T2 subject evidence **plus** verified attribution
**plus** independence ≥2, or the existing title-based path. An abstract
alone (single publication) yields at most provisional. Discovery may use
any tier ≥T4. T6 (snippets/untraceable notes) inadmissible always.
