# 04 — Diff and integrity

## Final tracked diff

`git diff HEAD --stat`: **22 files changed** — the 21 preserved
pre-existing modifications plus exactly one new file of change:

| File | Change |
|---|---|
| `Site/src/styles/global.css` | **+1 / −23** (8 hunks; only the seven dead groups removed; the +1 is the grouped media line minus `.glance-grid`) |

Hunk-by-hunk inspection confirms: no adjacent rule altered, no selector
consolidated or renamed, no formatting cleanup, no change inside the
retained members of the grouped `@media (max-width:640px)` rule beyond
dropping the dead token. Selector-inventory diff (HEAD vs now) removes
exactly the 8 candidate class names and adds none (156 → 148).

## Preservation verification (all re-checked after implementation)

| Item | Result |
|---|---|
| HEAD / branch | `3eeaf505239147dfa9aa3a8c3e54b369a61c734e` / `main` — unchanged |
| 20 Iteration 99+101 tracked files | **Byte-unchanged** — per-file SHA-256 re-verified against the Iteration 104 snapshot `MANIFEST.json` |
| Iteration 104 CI change (`.github/workflows/pages.yml`) | **Intact** — SHA-256 `afd286547fa39c3d771e303cc3393f144e16448162d41808c95e2cf9473a5943`, identical to its I104 after-state; diff vs HEAD still the pure +10/−0 insertion |
| Iteration 104 snapshot (outside repo) | **Intact** — all 5 copied files re-hash to the manifest values; originals also unchanged |
| Generated scientific data (tracked) | **Unchanged** — tracked diff contains no `Site/src/data`, `Site/src/content`, `Site/public` or `Data/**` change beyond the preserved 21; the builder was not run |
| Release 1.12 / canonical data | **Unchanged** — `git diff HEAD -- Data/Releases` empty; transfer `--verify-only` and website §2b green inside the battery |
| Untracked reports/files | Preserved; the only addition is this Iteration 105 report folder (`Site/dist/` rebuild is git-ignored build output) |
| Commit / push / deployment | **None** — nothing staged or committed by this iteration |

## Answers to the required statements

- **CSS groups removed:** 7 (`.header-meta`; `.start-grid` + `.start-step`;
  `.field-toc`; `.glance-grid`; `.empty-state-note`; `.shortlist-actions`;
  `.compare-tools`) — 8 class names, 16 rules incl. media-query variants.
- **Retained due to uncertainty:** 0.
- **Exact files changed:** `Site/src/styles/global.css` (+1/−23) as the
  sole tracked change; rebuilt `Site/dist/**` (git-ignored); this report
  folder added. Nothing deleted, renamed or moved.
- **Validation:** Astro build PASS (3,022 pages); CSS audit PASS
  (selectors 156→148, shipped CSS −1,182 B, zero candidate occurrences in
  rebuilt HTML/JS/CSS); battery PASS (freeze, transfer 1.12, discovery,
  regressions 15/96/99/current/101, website 0/0); browser spot-checks
  PASS at desktop and mobile on home/institutions/compare/explore.
- **Step 2 complete? Yes — verdict `PASS`.**
- **Step 3 safe to begin? Yes.** The educational-transfer hash migration
  (C-04 partial) touches no CSS/site rendering path and is gated by its
  own validator + package-hash checks; it should run as the next
  separately scoped iteration, preserving the now-22-file working tree
  (21 prior + `global.css`) exactly as it found it.

Stop point honoured: Step 2 only. No commit, push, or deployment.
