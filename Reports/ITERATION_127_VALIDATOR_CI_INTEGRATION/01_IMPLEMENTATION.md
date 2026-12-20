# 01 — Implementation

Three files changed by I127 (all unstaged modifications; staged state untouched):
`.github/workflows/pages.yml` (+6), `Scripts/validate_navigation_integrity.py` (+3/−1),
`CONTRIBUTING.md` (+16). No validator logic changed for the two already-passing validators.

## CI wiring (`.github/workflows/pages.yml`)

Inserted immediately after "Validate discovery relationships" and before the regression
suites — the existing post-build validator group, same conventions (`- name:` + `- run: python Scripts/…`):

```yaml
      - name: Validate question-researcher relevance
        run: python Scripts/validate_question_researcher_relevance.py
      - name: Validate educational layer
        run: python Scripts/validate_educational_layer.py
      - name: Validate navigation integrity
        run: python Scripts/validate_navigation_integrity.py
```

Failure propagation: default GitHub Actions semantics — any non-zero step fails the job and
blocks artifact upload/deploy. Each validator's exit codes were verified locally first
(0 = pass). No duplicate invocations (parsed step list in `03_…md`).

## Navigation repair (summary; detail in `02_…md`)

One source line: scan target `Site/src/pages/search/index.astro` →
`Site/src/scripts/search.ts` (where `RECORD_ROUTES` lives since I109), plus a 2-line comment.
All assertions, messages, and behavioral checks preserved verbatim.

## Faculty register (Step 3 — unchanged by design)

`Scripts/validate_faculty_topic_register.py` not edited, not wired, not regenerated.
Known issue documented in CONTRIBUTING (below) and here: F05 fails on
`FTM-0012 → PUB-0107` (link demoted in CONTENT-RELEASE-1.12; 1.11-era register stale).
Activation/leakage guards (F03/F04/F10) still pass and were not modified or suppressed.
Re-confirmed unchanged today: `git diff` on the file is empty; run result identical to I126
(13/14, exit 1, F05 only).
