# 02 — Discovery Validator in CI (Fix 2, F-111-03 / I111 S-1)

## Validator contract (inspected before editing)

`Scripts/validate_discovery_relationships.py` is the authoritative discovery-integrity validator. CLI: `python Scripts/validate_discovery_relationships.py` (no required args; optional `--output <path>` writes the JSON summary — CI uses the bare form, stdout verdict only, no file writes). It `return`s 0 iff `errors` is empty, 1 otherwise, via `sys.exit(main())` — already exit-coded correctly, no validator change needed. Inputs: `Site/public/discovery-index.json` + the 13 `discovery-edges/*.json` shards (merge with duplicate-source / wrong-type-shard / edge-total-vs-declared asserts), `Site/src/data/{claims,sources,links,publinks}.json`, the release named by the graph (`Data/Releases/<release>/registry/claims.jsonl`, `taxonomy/fields.json` for canonical counts), and `Site/dist` route existence for every node href. **Dependencies therefore require: builder generation (shards) + Astro build (dist) to have run first.**

## Workflow change (+2 lines)

```yaml
      - name: Validate built site
        run: python Scripts/validate_website.py
      - name: Validate discovery relationships
        run: python Scripts/validate_discovery_relationships.py
      - name: Run regression suite (current release)
```

Placement rationale: immediately after website validation (both validators gate the same build output), before the regression battery — existing regression order and content are otherwise untouched — and well before `upload-pages-artifact` and the `deploy` job (`needs: build`, unchanged). The step has no `continue-on-error`, so a non-zero validator exit fails the job and blocks upload/deploy by standard GitHub Actions semantics. No new dependencies, no duplicated logic, no validator-side changes.

## Verification

- **YAML structure (PyYAML parse of the edited workflow):** parses cleanly; step order is … `Build static site` (5) → `Validate built site` (6) → `Validate discovery relationships` (7) → regressions current/15/96/99/101 (8–12) → `upload-pages-artifact` (13); discovery step = `{name, run}` only, `continue-on-error` absent; `deploy.needs == build`; triggers unchanged (`push: [main]`, `workflow_dispatch`).
- **Positive:** validator against current generated output exits 0 — in-tree (`PASS nodes 2997 edges 15127 errors 0 warnings 0`) and in replica after builder regeneration + rebuild.
- **Negative (failure blocks success):** in the replica, `edge_count` in `Site/public/discovery-index.json` was incremented by 1 (15,127 → 15,128); the validator reported `FAIL … errors 1` ("Sharded edge total != declared edge_count") and **exited 1**; the file was then restored byte-identically from the working tree and the validator returned to PASS/exit 0. Combined with the workflow structure (no `continue-on-error`, deploy gated on `needs: build`, upload after the step), a discovery failure in CI now stops the workflow before artifact upload.
- **Ordering dependency respected:** because the step runs after the builder (shard generation) and after `npm run build` (dist routes), the validator sees exactly the artifacts it checks; running it earlier would have produced spurious route failures.

Limitation (unchanged from I111): the hosted workflow itself still has never run; first-run observation by the owner after push remains release step M-3. Local YAML parse + identical-command replica execution is the strongest evidence available without pushing.
