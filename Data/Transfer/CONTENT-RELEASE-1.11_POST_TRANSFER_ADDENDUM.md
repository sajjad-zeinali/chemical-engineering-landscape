# CONTENT-RELEASE-1.11 — Post-transfer divergence addendum (append-only)

**Added:** Iteration 100/101 audit (2026-12-20). This note **supplements**;
it does not modify `CONTENT-RELEASE-1.11_MANIFEST.json` (hash-pinned record
of the transfer as executed) or any 1.11 payload file.

## Finding

The transfer manifest records 124 of 133 source files as "byte-identical
copy" (8 documented exclusions; `README.md` sanitised). A full entry-hash
comparison of the two release copies (computed 2026-12-20) shows **29 common
files differ** between the internal transfer source and the public copy.
The public side is the newer one: spot inspection shows later amendments
present publicly and absent internally, e.g.

- `fields/FLD-MA-05.md`: internal "(candidate MTH addition)" wording absent
  publicly (Iteration 88 DIF-C2 remediation);
- `registry/relations.jsonl`: public copy additionally carries the
  `FLD-MA-01 uses_method MTH-057` (SEC/GPC) relations;
- `publications/publications.json`: public copy carries PUB-0166
  `superseded_by` / `supersession_note` fields (AUTH-DEDUP-A).

By contrast, CONTENT-RELEASE-1.12 (current) verified byte-identical on all
125 common files in the same comparison.

## The 29 differing files (public bytes vs internal bytes)

| Path | Public | Internal |
|---|---|---|
| AUDIT_OVERLAY.json | 314634 | 312690 |
| README.md | 3378 | 3393 |
| STATUS_SEMANTICS.md | 15996 | 7511 |
| config/vocabularies.json | 145797 | 97901 |
| derived/doi_status_summary.json | 652 | 652 |
| fields/FLD-EM-02.md | 19408 | 19361 |
| fields/FLD-EN-04.md | 10370 | 10370 |
| fields/FLD-MA-01.md | 20698 | 20822 |
| fields/FLD-MA-02.md | 12587 | 12612 |
| fields/FLD-MA-03.md | 13324 | 13411 |
| fields/FLD-MA-04.md | 13169 | 13194 |
| fields/FLD-MA-05.md | 16483 | 16582 |
| fields/FLD-MA-06.md | 19183 | 19229 |
| fields/FLD-MA-07.md | 22059 | 22083 |
| fields/FLD-MA-08.md | 16923 | 16963 |
| fields/FLD-PI-03.md | 21419 | 21379 |
| fields/FLD-PI-08.md | 25572 | 25045 |
| fields/FLD-PS-07.md | 18618 | 18566 |
| fields/FLD-TF-05.md | 19784 | 19835 |
| publications/publication_links.json | 58549 | 58265 |
| publications/publications.json | 381724 | 381460 |
| registry/claims.jsonl | 495105 | 491654 |
| registry/claims_MA.jsonl | 63210 | 59755 |
| registry/relations.jsonl | 268973 | 264485 |
| registry/sources.json | 406994 | 405325 |
| registry/sources_MA.json | 45452 | 43747 |
| taxonomy/fields.json | 58357 | 54543 |
| taxonomy/topics.json | 166635 | 116523 |
| trends/trend_signals.json | 18050 | 17919 |

(`README.md` is the one documented sanitisation; the other 28 are the
undocumented post-transfer amendments. Byte counts are from each side's
release manifest.)

## Disposition

- The public 1.11 copy is **retained as-is**: website history between the
  1.11 and 1.12 publications was built against it, and restoring
  byte-identity would falsify that history. 1.11 is superseded by 1.12
  (byte-identical, verified) for all current purposes.
- The internal 1.11 directory remains the transfer-time source of record.
- Going forward, post-transfer amendments to a public release copy must be
  recorded in an addendum of this form at the time they are made, and the
  transfer `--verify-only` cross-check belongs in the release checklist.
- Since Iteration 101, the routine website validator re-verifies the
  *current* release copy against its manifest on every run
  (`validate_website.py` §2b), so an undetected recurrence against the
  current release will fail validation immediately.
