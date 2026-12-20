# 04 — Diff and integrity

## Final state

- HEAD `3eeaf505239147dfa9aa3a8c3e54b369a61c734e`, branch `main` —
  unchanged; nothing staged, committed, pushed or deployed.
- Tracked modifications: **23** (unchanged count — `build_website_data.py`
  was already tracked-modified by I99; Step 4 added hunks within it:
  diff vs HEAD now +70/−21 for that file). No new tracked file.
- Untracked change by design: `Scripts/release_counts.py` gained
  `resolve_active_release()` (still untracked, as since I101; 8,368 B,
  SHA-256 `8d8193d509171463b8babd3cf485a3829a3775c5b76fddc4dc365f0ea9509d88`).
  Its pre-Step-4 bytes are preserved in the I104 snapshot.
- Builder after-state: 79,240 B, SHA-256
  `18eecff853864a75643ca6a8bab40df53ce3e83cf0662068667db8a0a5f3fae4`.

## Preservation verification (programmatic, post-implementation)

| Item | Result |
|---|---|
| 20 I99/I101 tracked files excl. builder | Byte-unchanged (hashes vs I104 snapshot manifest) |
| `pages.yml` (I104) | `afd28654…` unchanged |
| `global.css` (I105) | `8c0c7d26…` unchanged |
| `transfer_educational_layer_1_2.py` (I106) | `721d2f81…` unchanged |
| I104 snapshot (5 copies + manifest) | Intact; originals unchanged except `release_counts.py` (Step-4 by design) |
| Historical/freeze-pinned scripts | Zero diff — `Scripts/archive/**`, `validate_phase1/2/3.py` absent from diff; freeze verifier green |
| Legitimate 1.12/1.11 pins in other scripts | Untouched (transfer 1.12/1.11, educational 1.2, regression guards) — inventoried in `01_…md` §1 |
| Release 1.12 payload & manifests | Unchanged (`Data/Releases` diff empty; §2b + transfer gates green) |
| Generated scientific data | Byte-identical (142/142 hash gate, `03_…md`) |

## Answers to the required statements

- **Authoritative metadata source:** `Site/src/data/meta.json`
  (`release_id` + `release_manifest_sha256` + `data_source`),
  cross-checked against `Data/Releases/<id>/RELEASE_MANIFEST.json`.
- **Exact files changed:** `Scripts/build_website_data.py` and
  `Scripts/release_counts.py` (plus this report folder; builder-run
  outputs byte-identical, so no generated file changed).
- **Fixture/negative results:** 25/25 PASS (`02_…md`), including
  different-ID resolution, 11 metadata failure shapes, 3 conflict
  classes, and 2 runtime builder fail-closed replicas writing nothing.
- **Builder and validators agree?** Yes — same module, same
  authoritative field; real-repo resolution equals
  `current_release_id()` and website §2b/§3 pass on it.
- **Generated outputs byte-identical?** Yes — 142/142 SHA-256 equal
  before/after a full builder run.
- **Step 4 complete? Yes — verdict `PASS`.**
- **Step 5 safe to begin? Yes.** Optional test/plumbing consolidation
  is independent of release resolution; run it as its own iteration
  against the now-23-file working tree (with `release_counts.py`
  content as modified here).

Stop point honoured: Step 4 only. No commit, push, or deployment.
