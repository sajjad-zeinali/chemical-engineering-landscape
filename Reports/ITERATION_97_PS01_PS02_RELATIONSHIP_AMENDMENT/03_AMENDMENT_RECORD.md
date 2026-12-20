# 03 — Amendment record (outcome A implemented)

**Route:** established I88/I92 in-place governed amendment of
`CONTENT-RELEASE-1.11` (release files are outside the Phase-3 freeze
manifest; freeze verification unchanged). Pre-edit backups of all four
touched files are in `evidence/backups/*.pre97`; the reproducible apply
script is `evidence/apply_amendment.py` (idempotence-guarded; manifest
round-trip byte check before editing).

## Canonical changes (release — hand-authored, append-only)

- **`registry/relations.jsonl`**: 882 → 884 rows; exactly two rows
  appended (git diff: +2 lines, 0 modified):
  - `FLD-PS-01 --related_to--> FLD-PS-02`, evidence
    `[{field_document: fields/FLD-PS-01.md, section: cross-reference table,
    release: CONTENT-RELEASE-1.11, claims_on_row: [CLM-PS00005, CLM-PS00013]}]`,
    confidence `DOCUMENTED`, note recording the Iteration 97 provenance
    and the uses_method→related_to type adjudication.
  - `FLD-PS-02 --related_to--> FLD-PS-01`, mirror evidence from
    `fields/FLD-PS-02.md`, same claims basis.
  - Key order/set identical to peer rows
    (`from_id, relation, to_id, evidence, confidence, notes`).
- **`STATUS_SEMANTICS.md`**: Stage 16 appended (+5 lines incl. heading):
  basis, type rationale, boundary preservation, scope limit/deferrals.
- **`RELEASE_MANIFEST.json`**: entries for the two files re-hashed
  (relations 267,746→268,973 bytes, sha256 `28f05311…`; semantics
  14,716→15,996 bytes, sha256 `8b8a9fed…`); all other entries/fields
  byte-identical. New manifest SHA-256:
  `1dfd9065c0daa5799c3c64ac202d0f01b8e7206d2800b787b2b732096774911f`
  (pre-amendment `859aca2d…`), written to `MANIFEST_SELF_SHA256.txt`.

## Generated (builder/build — not hand-edited)

`Scripts/build_website_data.py` (checksum gate: 125 files verified) →
`Site/src/data/relations.json` (+2 rows), `meta.json` (manifest SHA),
`website-data-manifest.json`, `Site/public/discovery-index.json`
(edges 14,944→14,946, skipped 0), compare/search shards; `npm run build`
(3,016 pages). No `Site/src/content/**` field-document churn.

## Untouched (verified by git diff)

All other release files (claims, sources, taxonomy, vocabularies, field
documents, faculty, topics, questions, trends); every canonical ID;
dependencies/lockfiles; I95/I96 reports; the frozen Phase-3 baseline
(`Data/registry/*`, `Data/taxonomy/*`). No claim or source record was
added or altered — the cited claims CLM-PS00003/05/13 already existed
with HIGH confidence.

## Student-facing explanation

No prose was written or changed: both scopes and §A statements already
explain the handoff and boundary, and the new edges surface them through
related rails, Explore ("Related fields 1 — Recorded as a related field
in this field's cross-references."), and compare. Register notes carry
the provenance for auditors (Evidence Explorer relations section).
