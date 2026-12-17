# Claim Page Specification — Iteration 3

## Route and generation

`/claims/<CLM-ID>/` — 1,000 static pages generated from `claims.json`. The Research Explorer, Evidence Explorer, field reference panels and source claim lists now link here.

## Page structure

1. **Header** — claim ID, claim type badge, exact evidence status badge with code, recorded confidence.
2. **Scientific statement** — the verbatim statement in its own panel, with the canonical target (field / subfield / topic), recorded locator and confidence. The statement is never rewritten or summarised.
3. **Evidence assessment** — separate panel: exact status code and label, the canonical explanation (e.g. "Partially supported — evidence is partial or weak; the claim is not fully verified"), and an explicit reminder that qualified/partial/unverifiable/unsupported statuses are not shown as fully verified. If no overlay status exists, this is stated rather than assumed.
4. **Limitations** — three fixed disclosures: status is carried verbatim; sources are only those registered on the claim; claim type/confidence do not replace the audit status.
5. **Recorded note** — shown only when the release has one.
6. **Supporting sources** — table of title, tier, year, DOI status and verification status, each linked to its canonical source page. Only `REAL_DOI` with a value may become a DOI link on the source page; the claim page itself never builds DOI links.
7. **Continue exploring** — canonical context record and the Evidence Explorer view filtered to this claim. No claim-to-claim relation is shown because none is registered in the release.

## Qualification rules verified

- `VERIFIED_WITH_QUALIFICATIONS` keeps its label and hint; never "verified" alone.
- `PARTIALLY_SUPPORTED`, `UNVERIFIABLE`, `UNSUPPORTED`, `NOT_APPLICABLE` and `CONTRADICTED` retain exact code and meaning.
- Claims with no `source_ids` display "No source is registered for this claim" and are labelled evidence-gap records.
- No source is inferred from shared field, keyword or DOI text.
- PUB-0113/SUT-019 exclusion and TRD-0009 `UNSUPPORTED` remain on their own canonical pages and were re-checked.

## Verified behaviour

Browser QA opened `CLM-SE00004` from a search result, confirmed statement/assessment separation and `PARTIALLY_SUPPORTED`, opened an evidence-gap claim and confirmed no invented source, and checked DOI-status behaviour on source and publication pages. All 1,000 routes exist in the built output.
