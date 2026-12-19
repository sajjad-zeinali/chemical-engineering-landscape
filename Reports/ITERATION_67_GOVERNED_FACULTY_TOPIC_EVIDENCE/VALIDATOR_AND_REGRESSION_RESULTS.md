# Validator and Regression Results

## New validator: Scripts/validate_faculty_topic_register.py — 11/11 PASS

| Check | Guards |
|---|---|
| F01 IDs unique/well-formed | FTM-nnnn integrity |
| F02 status candidate/review | no premature activation framing |
| F03 all `active=false` | accidental activation impossible without failing validation |
| F04 no human-review claim | epistemic honesty (AI-audited ≠ human-reviewed) |
| F05 referential integrity | faculty/topic/field/publication IDs resolve; supporting pubs have active links |
| F06 per-class evidence rules | eligible ≥2 pubs + field-consistent; single-hit flag exact; excluded empty |
| F07 no duplicate (faculty, topic) | one decision per pair |
| F08 counts block recomputed | register self-consistency |
| F09 preserved candidates carry reasons | no silent discards (154) |
| F10 public output clean | no FTM IDs / topic-group headings anywhere in dist HTML |
| F11 question IDs resolve | context pointers valid (no direct-question claim made) |

Test cases exercised by data: positive (4 eligible), negative (3 excluded
with empty supporting sets), ambiguous (12 review-queue sibling/half-scope
records), single-hit (8 flagged records + 59 preserved single-pub pairs),
attribution-excluded (PUB-0097 removed from supporting set; 3
excluded-only publications contribute nothing).

## Re-run suites (all executed I67)

| Suite | Result |
|---|---|
| `regression_current.py` (22 invariants) | **22/22 PASS** |
| `validate_question_researcher_relevance.py` (I66) | **11/11 PASS** (I66 guarantees preserved; public site unchanged) |
| `validate_navigation_integrity.py` | OK — 0 broken links; 2,994 search records resolved |
| `validate_website.py` | errors 0, warnings 0 (3,007 pages) |
| `verify_freeze_checksums.py` | **PASS** strict canonical protection |
| Register builder rerun | SHA-256 identical (`02229a7d…`) — deterministic |
| Search goldens / compare / lazy shards / shortlist | Unaffected: no site/search/compare source changed in I67; shards and lazy loading untouched (I66 shard-level golden counts stand: CFD 64 / PSE 13 / emissions 28) |
| Browser journeys | Not applicable — no public presentation change (deferred by decision); static F10 scan substitutes |

## Canonical-data statement

`git status` for `Data/`: clean. Register lives only under this report
directory (internal-only). No existing faculty–field mapping, publication,
topic, question, or source record was edited. Freeze validator PASS
confirms checksum integrity of the canonical release.

## Performance impact

Zero public impact (nothing rendered). Register JSON size: 27 mappings +
154 preserved candidates — internal artefact; builder runtime seconds.
If activated later, affected routes are ≤7 question pages + 4 faculty
profiles (eligible set), to be re-measured at activation per gate step 5.
