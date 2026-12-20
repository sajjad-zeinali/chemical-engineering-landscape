# 03 — Scientific and Release Integrity

Question: did Iterations 99–110 (code optimisation + presentation fixes) alter canonical scientific content, and is Release 1.12 still intact? **Answer: intact; no canonical change; every derived-data change is explained below.** This audit re-verifies integrity mechanisms and derived consistency; it does not re-adjudicate the scientific claims of Release 1.12 (governance boundary — see §6).

## 1. Release 1.12 untouched

- `git status`/`git diff HEAD` over `Data/Releases/`, `Data/registry/`, `Data/taxonomy/`, `Global_Research_Taxonomy/`, `Faculty_Research_Mapping/`, `Research_Trends/`: **empty** (the only untracked item under `Data/` is the I101 addendum at `Data/Transfer/CONTENT-RELEASE-1.11_POST_TRANSFER_ADDENDUM.md`, documentation about 1.11, not a release payload).
- Public re-verification (read-only, in-tree): `release_counts.verify_release_manifest(ROOT, "CONTENT-RELEASE-1.12", website_manifest_sha)` → **0 problems** — all 125 manifest entries hash-match, exact on-disk file set, manifest self-checksum matches, website-data manifest records the same manifest SHA. `Site/src/data/meta.json` names `CONTENT-RELEASE-1.12`, consistent across builder resolution (I107), validators §2b/§3, and regressions.
- Builder checksum gate (`builder_io.verify_release`) passed in the replica builder run ("release files verified: 125").

## 2. Freeze integrity

`verify_freeze_checksums.py` (executed in replica; also read-only in-tree): **PASS — verified 92, amended 17, problems 0** (89 canonical-data verified, 1 frozen-report hash-refreshed amendment, 16 build-tooling amendments incl. archived/historical scripts). No freeze-pinned file was altered by I99–I110: the website tooling changed since the freeze (validators, builder modules) is **not** in the freeze `script_checksums` set (19 entries, none of them website validators/builder), so their evolution required no amendments — confirmed by the clean freeze run. Historical scripts under `Scripts/archive/` and `validate_phase1/2/3.py` show no diff.

## 3. Generated data is consistent with canonical inputs (replica proof)

In the isolated replica, `python Scripts/build_website_data.py` (exit 0; "release: CONTENT-RELEASE-1.12 | release files verified: 125 … discovery nodes: 2997 | discovery edges: 15127 | skipped edges: 0") regenerated all outputs **byte-identical** to the working tree: 155/155 website-data-manifest files hash-identical before/after (same-day `generated` date; the determinism claim is therefore date-scoped, as in every prior iteration). The shipped `Site/dist` in the replica rebuilt from those inputs is green under the full battery (`04_…md`).

## 4. Every derived-data difference vs HEAD, explained

Independent HEAD-vs-tree comparison (this audit, not prior reports):

| Derived file | Difference | Cause / verdict |
|---|---|---|
| `field_guides.json` (all 67 guides) | Text fields (`statement`, `detail`, `description`, `assessment`) re-truncated at word boundaries; **IDs, list membership and order unchanged in every guide** (0 non-text diffs) | I99 `short()` fix. Intended presentation change; full text remains on canonical pages |
| `field_guides.json` `publication_count` | −1 in exactly 7 fields (RE-02 35→34, RE-03 24→23, SE-04 47→46, SE-06 12→11, MA-04 33→32, EN-02 44→43, PI-05 55→54) | I99 PUB-0166 exclusion propagating correctly (7 of the 9 formerly-skipped edges were field→PUB-0166 derivations). I102-Q2 noted I99's report omitted mentioning these; traced and intended |
| `search-index/claim.json` | 708 of 1,005 rows: `title` text only | I99 `short()` |
| `search-index/question.json` | 74 of 406 rows: `title` text only | I99 `short()` |
| `search-index/topic.json` | 111 of 248 rows: `sub` text only | I99 `short()` |
| `search-index/field.json` | 13 of 67 rows: `sub` text only | I99 `short()` (+ `sub_full` carried in discovery nodes: 17 nodes) |
| `search-index/faculty.json` | 1 row: `AUT-009` rels drop `PUB-0166` | I99 superseded-publication exclusion |
| `discovery-index.json` + shards | Nodes 2,997 unchanged; edges 14,952 → **15,127 (+175 FLD↔FLD `related_to` reverses, −0 removed)**; skipped 9 → 0; endpoints all resolve | I99 symmetrisation + PUB-0166 exclusion; I110 repartition only (merged == pre-shard graph) |
| `website-data-manifest.json` | 142 → 155 files (+13 discovery shards); 7 entries changed (the files above); 0 removed | I110 manifest inclusion via builder glob |

No other generated file differs. In particular: no claim/source/relation record, status code, count (other than the 7 traced decrements), or identifier changed in any derived output.

## 5. Release-documentation state

- Release 1.11's documented post-transfer divergence (29 files, I100-F01) is recorded in the untracked addendum; it does not affect 1.12, whose public copy verifies clean (§1). The 1.11 transfer script now *reports* the divergence explicitly (`--verify-only`, per I101) rather than passing silently — not re-run here because the transfer validators read the internal repository, which this audit's brief excludes; the public-side substitute verification (§1) covers 1.12.
- README now correctly states public copies 1.1–1.7, 1.11, 1.12 (1.8–1.10 internal-only). Internal `PROJECT_STATUS.md` staleness remains deferred by design (internal repo out of scope).
- Canonical PUB-0166 publink cleanup remains a future governed content amendment (releases are immutable; builder-side exclusion is the correct interim mechanism). PS cross-reference census likewise deferred. Neither blocks this release.

## 6. Boundary of this section's claims

Verified here: checksums, manifests, file sets, schema/count consistency, derived-from-canonical reproducibility, and absence of unintended change. **Not** verified here: the scientific correctness of Release 1.12's claims, sources, or relations (last independently audited at I93; the SEC/GPC amendment chain I90–I93 is untouched by I99–I110). "Release 1.12 intact" in this audit means *byte- and manifest-identical to the published, previously audited release* — not a fresh scientific validation.
