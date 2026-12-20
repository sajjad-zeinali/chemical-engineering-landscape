# 02 — Overlap and Failure-Mode Analysis

## 1. Navigation vs CI (`validate_website.py` §4–5 + regressions)

- **Href resolution (check 1): DUPLICATED.** `validate_website.py:113-147` already resolves every
  internal href (base-path and relative, ~164,981 links, in CI on every push). Navigation's
  164,944/0-broken result adds nothing new.
- **`technologys/` scan (check 3): effectively duplicated.** Any generated `technologys/` href
  pointing at a nonexistent page fails §4; a generated page *at* that wrong path cannot occur
  (routes come from `getStaticPaths` over records).
- **Search-record resolution (check 2): UNIQUE.** `validate_website.py:150-171` verifies shard
  existence and record *counts* vs the manifest, but never resolves each of the 3,019 shard
  records through the route map to an existing page (search results are client-rendered, so their
  hrefs never appear in static HTML for §4 to check). `regression_current` has zero search-index
  coverage. This is the one failure mode — "search returns a record whose page doesn't exist /
  wrong route" (the I50 `technologys` bug class) — that **no CI check catches today**.
- **Why it fails today:** check 2's *template-prefix scan* (line 87 reads
  `Site/src/pages/search/index.astro`) went stale when I109 extracted the search script to
  `Site/src/scripts/search.ts`. The behavioral half (3,019 records resolved, 0 broken — using the
  validator's own map) passes; only the literal-prefix assertion false-fails ×12. It passed as
  recently as I88 (pre-extraction), then rotted silently precisely because it is manual-only.

## 2. Question-relevance vs CI

**No overlap found.** Grep of `regression_current.py` for question/researcher/LEVEL concepts:
zero hits. V01–V11 uniquely pin data-model invariants (claims/relations never target questions;
faculty links are field-level only; source-ID disjointness) and rendered-page contracts
(parent-field membership, governance explanation text, profile-rule publication counts,
honest empty panel). Distinct failure mode: a future data-model or template change presenting
researchers as "working on" a question without direct evidence — a scientific-integrity
regression no other check would catch. Inputs are current (1.12 data + fresh dist); it has
passed continuously I66→today whenever run.

## 3. Faculty-register vs CI

**No overlap.** The builder (`build_faculty_topic_register.py`) *produces* the register; this
validator is its only integrity/activation guard. F03/F04/F10 (nothing activated, no human-review
claims, no inactive leakage into public pages) are unique — nothing in CI would catch an
accidental activation of a provisional faculty–topic mapping. Its F05 failure today is **genuine
drift detection working as designed**: FTM-0012 references PUB-0107, whose active link was
demoted by 1.12 governance (CHANGELOG 1.12 entry); the 1.11-era register was never regenerated.
The register is an internal governance artifact with its own lifecycle (I67/I68), not a per-push input.

## 4. Educational-layer vs CI

**No equivalent.** `validate_term_glosses.py` (in CI via `validate_website`) guards the *gloss*
inventory — a different artifact. Regression suites touch educational content only through
fixtures. This validator's hard-coded I23-contract expected sets are independent *by design*
(docstring: "a transfer error cannot silently redefine them") — that independence is the value:
builder-derived checks cannot catch a builder/transfer misclassification, this can. Distinct
failure modes: wrong promoted/fragment sets, deferred records leaking, caveat-string loss,
guide-body regression, shard text drift. Inputs current (Layer 1.2 package + manifest + dist);
passed at every recorded run (I37→today, incl. I106–I112 release gates).

## Summary matrix

| Validator | Unique failure mode caught | Duplicated parts | Fails today? |
|---|---|---|---|
| navigation | search record→page resolution (check 2 behavioral half) | href resolution (≈§4), technologys scan | Yes — stale template scan only |
| question-relevance | L1–L4 governance/presentation invariants | none found | No |
| faculty-register | accidental activation / public leakage guards | none found | Yes — F05 stale-register drift (1 check) |
| educational | independent contract sets for edu package/guides | none found | No |
