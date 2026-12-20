# 03 — Execution Cost and Risk (measured 2026-12-20, this tree + I125-built dist)

| Validator | Wall time | Exit | Writes | Deterministic | Needs dist | Failure mode on today's tree |
|---|---|---|---|---|---|---|
| `validate_navigation_integrity.py` | 3.8 s | 1 | none | yes | yes | 12 false positives (stale template path); substantive checks pass |
| `validate_question_researcher_relevance.py` | 0.6 s | 0 | none | yes | yes | — passes |
| `validate_faculty_topic_register.py` | 1.3 s | 1 | none | yes | yes (F10 dist scan) | 1 genuine drift failure (F05/PUB-0107) |
| `validate_educational_layer.py` | 0.5 s | 0 | none | yes | yes (or `--skip-dist`) | — passes |

All four: pure reads (src/data, dist, register/package JSON), no network, no mutation
(verified by code scan for write calls and by unchanged `git status` across today's runs).
Costs are trivial against the existing battery (`validate_website` alone scans 164,981 links).

## CI-fit assessment per brief criteria (important · deterministic · inexpensive · safe)

- **Question-relevance: fits today.** Passes now, 0.6 s, guards a scientific-integrity rule
  (researcher presentation on question pages) that is exactly the class of regression CI exists
  to catch at release time. Ordering: after `npm run build` alongside existing validators
  (needs `dist/`). No prerequisites.
- **Educational: fits today.** Passes now, 0.5 s, independent-by-design contract checks over a
  frozen package — determinism is inherent (hard-coded expected sets). I111 already judged it
  "a reasonable optional add". No prerequisites. (`--skip-dist` exists but CI has dist; run full.)
- **Navigation: does NOT fit today.** It fails deterministically for a stale reason (template
  path). Wiring it unchanged turns CI red for a non-defect — the exact failure I117's plan
  warned about. After a one-line repair (scan `Site/src/scripts/search.ts` `RECORD_ROUTES`
  instead of the `.astro` template), it becomes deterministic at 3.8 s and its check-2 coverage
  (unique) justifies CI; its check-1 duplication argues for trimming §1 or accepting the
  redundant 3.8 s as belt-and-braces. Repair-then-wire is a separate authorized change.
- **Faculty-register: does NOT fit today.** Fails on genuine drift, and its input (internal I67
  register) changes only under governed register regeneration (`build_faculty_topic_register.py`),
  not per push. Wiring it now = permanently red CI until the register is refreshed under
  governance. Its activation guards matter at register-touch time, not per push.

## Frozen/historical dependency notes

- Faculty register: pinned to I67/I68 adjudicated state from Release 1.11 data — historical
  input by design; validator itself is unpinned (not in freeze script_checksums).
- Educational: expected sets hard-coded from the I23 contract — frozen *expectations*, live inputs.
- Navigation: template-scan assumption frozen at I50's inline-script architecture — the one
  genuinely stale dependency found.
- Question-relevance: no frozen inputs; checks derive expectations from current data each run.
