# 04 — Diff and integrity

## Final tracked diff

`git diff HEAD`: **23 files** — the preserved 22 plus this step’s one file:

| File | Change in this iteration |
|---|---|
| `Scripts/transfer_educational_layer_1_2.py` | **+2 / −6** (single hunk: local `def sha256` → shared-helper alias import, lines 46–51 → 46–47) |

After-state: 47,437 bytes, SHA-256
`721d2f816880549f1e9bc0c2112b87d7b3da7466df64e64233d6f580a5ff4698`
(before: 47,508 bytes, `c5030e5c…`). Hunk inspection confirms no other
line in the file changed — call sites, manifest recording, CLI entry
(`if __name__ == "__main__": main()`), and error behaviour
(`SystemExit("FAIL CLOSED: …")` gates) are byte-identical except that
`sha256` now resolves to `_hashing.sha256_file`, proven semantically
identical in `02_…md`.

## Integrity checklist

| Check | Result |
|---|---|
| HEAD / branch | `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` / `main` — unchanged; nothing staged or committed |
| 22 pre-existing tracked modifications preserved | **Yes** — 20 I99/I101 files hash-unchanged vs I104 snapshot manifest; `pages.yml` and `global.css` hashes identical to their I104/I105 after-states |
| Shared helper preserves previous semantics | **Yes** — character-identical algorithm; 9-file equivalence + missing-file behaviour PASS; alias identity confirmed (`mig.sha256 is sha256_file`) |
| Active transfer verification passes | **Yes** — Phase-1 gate replicated read-only with migrated helper (manifest + both pins PASS); `validate_educational_layer.py` PASS/0 errors; public package pin `92e805e5…` unchanged |
| Historical/freeze-pinned scripts untouched | **Yes** — zero diff in `Scripts/archive/**`, `validate_phase1/2/3.py`, regression-local copies, untracked 1.1 transfer (`03_…md`) |
| Release 1.12 payload / generated data / manifest hashes unchanged | **Yes** — `Data/Releases` and edu payload/manifest diffs empty; transfer `--verify-only` + website §2b green; no builder/Astro rerun needed (file outside build graph, `02_…md` §4) |
| Full battery | **PASS** — freeze, transfer 1.12, discovery, regressions 15/96/99/current/101, website validation (`02_…md` §3) |

## Answers to the required statements

- **Exact files changed:** `Scripts/transfer_educational_layer_1_2.py`
  (+2/−6) as the sole tracked change; this report folder added; nothing
  deleted, renamed or moved.
- **Shared helper preserves previous semantics?** Yes — exactly
  (algorithm, chunking, binary mode, digest format, error behaviour).
- **Active transfer verification passes?** Yes, via the script’s own
  Phase-1 gate exercised read-only (it has no `--verify-only` CLI; the
  bare script writes outputs and was deliberately not run), plus the
  roadmap’s `validate_educational_layer` gate at PASS/0.
- **Historical scripts remain untouched?** Yes — all archived,
  freeze-pinned and regression-local copies are byte-identical.
- **Step 3 complete? Yes — verdict `PASS`.**
- **Step 4 safe to begin? Yes.** Builder release-ID derivation touches
  only the builder (with its byte-identical-regeneration gate) and is
  independent of this change; it should run as the next separately
  scoped iteration against the now-23-file working tree.

Stop point honoured: Step 3 only. No commit, push, or deployment.
