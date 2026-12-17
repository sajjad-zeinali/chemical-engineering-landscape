# Research Questions Review — Iteration 5

## 1. Whole-corpus assessment

| Check | Result |
|---|---|
| Questions reviewed programmatically | 406 / 406 |
| Empty statements | 0 |
| Duplicate statements | 0 |
| OPEN | 244 |
| PARTLY_ADDRESSED | 162 |
| Statement length | min 73, median 121, max 223 characters |

The statements are scientifically specific (e.g. QST-BI-01 asks how `kLa` can be predicted across vessel geometries without re-measurement; QST-SE-01 asks how minimum-reflux and pinch calculations can be made reliable for strongly non-ideal multicomponent systems). Rewriting them was neither necessary nor appropriate because they are authoritative records.

## 2. Systematic weakness and fix

The weakness was **isolation**: a question page previously showed only the statement, a topic link and raw source identifiers. A reader could not see what the topic studied, which field it belonged to, which sources were registered, or what other questions shared the topic.

Question pages now provide:
- Research context with the topic's verbatim description and the parent field's scope, domain, and canonical links.
- A sources table with title, tier, year and DOI status instead of raw IDs.
- Other questions in the same topic, with their recorded statuses.
- An explicit note that the status describes how far the collection documents an answer, not a new finding.

## 3. Editorial distinction maintained

No question was rewritten, merged, or generated. The wording "An open question is not the same as a documented engineering limitation" is retained. Questions remain distinguishable from claims and from established limitations.

## 4. Sampling

Representative question pages checked in-browser: `QST-BI-01` (OPEN) and sibling questions in TOP-BI-01. The remaining 406 pages share the same template and were covered by automated link and build validation, not by eye.

## 5. Remaining gap

Questions with no source still show an explicit "No source is attached" state rather than an invented reference. No question-specific explanatory essay was added because the release does not provide answer material.
