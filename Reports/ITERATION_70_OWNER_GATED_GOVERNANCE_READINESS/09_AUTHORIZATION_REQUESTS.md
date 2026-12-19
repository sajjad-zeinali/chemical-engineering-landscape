# Exact Owner Authorization Requests (each independently approvable)

No bundled authorization is requested. Each item can be approved,
deferred, or rejected independently; none was executed in I70.

| ID | Action | Scope (exact) | Effect | Rollback |
|---|---|---|---|---|
| AUTH-DEPS-1 | Install dev tooling | `npm install --save-dev @astrojs/check@0.9.12 typescript@5.9.3` in `Site/`; run `npm run check` | `.astro` type diagnostics become available; devDeps + lockfile checker tree added | Remove devDeps, revert lockfile |
| AUTH-RECORDS-1 | Preserve historical records | One internal-repo commit adding the 4 named directories (41 files, pathspecs in `07_…`) | Records survive working-tree loss; public repo untouched | `git reset --soft HEAD~1` (pre-push) |
| AUTH-DEDUP-A | Execute confirmed dedup (G1) | Supersede PUB-0166 → PUB-0165: additive flag, publink exclusion, page/search alias, rebuild | Publications 219→218; AUT-009 profile count −1; register unchanged | Revert single governed commit |
| AUTH-DEDUP-B2 | Execute likely dedup G2 | PUB-0094→PUB-0099, **after** authorship ruling (SUT-010 stub vs SUT-013 verified) | 218→217 (or 219→218 standalone) | Same |
| AUTH-DEDUP-B3 | Execute likely dedup G3 | PUB-0176→PUB-0177 | −1 publication; AUT-013 count −1 | Same |
| AUTH-DEDUP-B4 | Execute likely dedup G4 | PUB-0189→PUB-0190 | −1 publication; AUT-018 count −1 | Same |
| AUTH-ABS-1 | Enable abstract intake | Authorize collecting abstracts **with the provenance fields in `03_…`** into canonical records (source selection is part of authorization) | T2 evidence becomes possible; 6 queue cases re-adjudicable | Intake records versioned; removal by status flag |
| AUTH-SEARCH-1 | Implement spelling P1/P2 | Stemmer token equivalences behaviour/fertiliser (+ tests in `05_…`) | US/UK single-token recall fixed for 8 records | Revert template change |

Explicitly **not** requested: any commit/push to the public repository,
deployment, publication of internal reports, fuzzy search, coverage
targets, or threshold changes. Dedup items B2–B4 each require their own
approval; Plan A (AUTH-DEDUP-A) does not imply them.
