# Content Quality Audit — Baseline and Improvement Plan

**Date:** 2026-12-16
**Method:** Read representative pages from each major content type (overview, taxonomy, field, subfield, claim, faculty, publication, trend, evidence) and inspect the release-derived data structures used to generate them. No authoritative file was edited.

## What is already strong

- The 67 field documents are detailed, sourced, and explicitly separate foundations, methods, applications and open problems.
- Evidence statuses, DOI statuses, attribution qualifications and the 16 evidence-gap claims are preserved verbatim.
- Iteration 3 claim and subfield pages are honest about missing data rather than inventing content.

## Problems found

1. **Field pages open with a one-line scope** such as "Transport rates, mechanisms and couplings" (FLD-TF-02), then go straight into long limitations and evidence panels. A student cannot quickly see what subfields, topics, methods, applications or questions the field contains. The rich data already exists in the release but is scattered across later sections.
2. **Subfield pages depend on parent-field context** that is useful but not summarized; the same context must be explained consistently on all 301 pages.
3. **Claim type is easy to misread.** `VERIFIED_FACT` is a registry self-description, NOT an audit outcome, but claim pages and the Evidence Explorer show the raw term without that clarification. Readers may mistake it for verification.
4. **Evidence Explorer mixes raw identifiers and status codes** with explanatory prose. There is no short legend distinguishing claim type from audit status, or confidence from evidence status.
5. **Faculty pages present field tiers and confidence codes** before explaining in plain language what PRIMARY/SECONDARY/OCCASIONAL and High/Medium/Low mean in this collection. The existing limitations panel is correct but dense.
6. **Trend pages preserve important qualifications** but lead with raw dimension/maturity labels; a short plain-language "what this signal represents" line would help without changing the qualitative claim.
7. **Homepage counts eight statistics** before explaining what the collection contains; this is presentation rather than content, but it reduces perceived usefulness.

## Improvement approach (non-authoritative only)

- Generate a deterministic `field_guides.json` **from release-derived records** containing, per field: subfield names, research topics, methods and technologies from registered relations, open questions, trend signals, mapped faculty count and publication links (labelled as derived). Render it as a "Quick orientation" panel on every field page. No scientific text is rewritten.
- Add a **claim-type explanation** to claim pages and an **evidence legend** to the Evidence Explorer, using the release's own `status_semantics` note that `VERIFIED_FACT` is a registry self-description and the exact StatusBadge hints.
- Add a short **"How to read this profile"** panel to faculty pages using existing limitation wording in simpler sentences, without changing any mapping or status.
- Add a short **"What this signal represents"** line to trend detail pages using the existing assessment/dimension data, explicitly retaining QUALITATIVE and the exact support classification.
- Simplify the homepage to four primary figures and a single clear set of four discovery purposes.

## Editorial standard

All added copy is drawn from or directly describes existing records; nothing asserts a new scientific fact, application, career outcome or relationship. Terms are explained in accessible academic English. Established facts, interpretations, emerging directions and uncertain evidence remain visibly distinct.
