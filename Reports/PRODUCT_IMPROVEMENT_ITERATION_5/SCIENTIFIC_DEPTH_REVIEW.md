# Scientific Depth Review — Iteration 5

## 1. What "depth" meant here

Depth was treated as the visitor's ability to move from a name to an understanding of: what is studied, which principles underpin it, which methods and technologies are used, where it is applied, which questions remain open, and what evidence supports the statements. No new scientific facts were asserted; the work connected existing records that were previously scattered across templates.

## 2. Principles surfaced from existing records

| Principle / concept | Where it already existed | How it is now visible |
|---|---|---|
| Transport phenomena, thermodynamics, reaction engineering, separation science | Field `scope_design` and the A–B sections of 67 field documents | Field Quick Orientation now links topic descriptions and the full document remains immediately below |
| Scale-up, oxygen transfer, kinetic coupling | Topic descriptions and question statements in bioprocess fields | Topic pages and question pages now show topic/field context together |
| Modelling and simulation | Method relations (`uses_method`) from field documents | Method pages and field guides show method names, definitions where recorded, and the fields that use them |
| Process equipment and systems | Technology relations (`employs_technology`) | Technology pages show the fields employing each system, with explicit distinction from methods and applications |
| Open problems | 406 questions with OPEN / PARTLY_ADDRESSED status | Question pages now show the topic description, field scope and sibling questions, so the problem is understandable in context |

## 3. Boundaries preserved

- A method is described as a way of investigating a chemical system, not as a field.
- A technology is an engineered system, not a method and not an industrial application.
- A publication's research context comes from **validated researcher mappings**, never from title keywords; the page states this explicitly.
- A trend remains a qualitative signal; affected fields and topics are shown as field-level context, not as trend-specific claims.
- A subfield page never claims that parent-field topics, faculty or publications belong to the subfield itself.

## 4. Evidence traceability

Every added explanation points to an existing authoritative field: `topics.json` descriptions, `questions.json` statements/statuses, `relations.json` field→method/technology edges, `claims.json` target/source records, `audit_semantics.json` statuses, `publinks.json` active attributions and `links.json` faculty mappings. No DOI link is generated for placeholder or unverified DOI values.

## 5. Result

The site now provides layered depth: a one-sentence scope, a Quick Orientation with descriptive topics/questions/methods, a full field document, and canonical topic/question/method/technology/claim pages. A visitor can descend from a domain to evidence without encountering an unexplained name or a fabricated connection.

## 6. Limits

No external scientific source was consulted, so explanations do not go beyond the release. The 34 methods and 14 technologies without recorded definitions still lack formal definitions; their pages now explain their role through validated field relations but do not invent a definition.
