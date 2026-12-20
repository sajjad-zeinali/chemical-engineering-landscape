# 02 — Validation results

Build pipeline exercised in order: `python Scripts/build_website_data.py`
(release checksums verified: 125 files; discovery edges 14,944, skipped 0)
→ `cmd /c npm.cmd run build` in `Site/` (3,016 pages) → focused regressions
→ site validator → browser verification of the rebuilt dist under its
production base path (Chromium, 1280×900 + 390×844).

## Focused tests — `Scripts/regression_iteration_96.py` (new, 13 checks)

```
[PASS] F06 registered counts match typed relations (all 67 fields)
[PASS] F06/F04 guide rows equal typed registered sets (no prefix-only rows)
[PASS] F06 EM-02 registered technologies = 0 (TEC-011/013 are related_to, not employs)
[PASS] F04 guide method/tech rows match registered counts (no silent cap)
[PASS] F07 no raw provenance notes in discovery index
[PASS] F01 EM-02 trail has a Methods group (document-named DEM)
[PASS] F01 EM-02 doc-named method edge targets MTH-003 (DEM)
[PASS] F02 PI-01 renders static flow figure
[PASS] F02 PI-01 flowchart source preserved in fallback details
[PASS] F02 all PI-01..08 render flow figures
[PASS] F05 methods index has no 'other methods' section hiding CFD family
[PASS] F05 CFD appears in computational grouping
[PASS] F04 EN-01 field page lists all 11 registered methods
ALL ITERATION 96 CHECKS PASSED
```

During verification this suite caught a real defect in the first mermaid
parser pass (plain `-->` edges unmatched; PI-03/05/08 fell back to code).
The tokenizer was fixed, the site rebuilt, and the full suite re-run green
— the fallback behaved as designed while the bug existed, so no incorrect
diagram was ever shipped.

## Existing validations

- `Scripts/regression_iteration_15.py` (expectations updated to typed
  semantics for F06): **ALL CURRENT-RELEASE REGRESSION CHECKS PASSED**,
  incl. zero-registered-methods field = FLD-EM-02 only.
- `Scripts/validate_website.py`: **exit 0 — errors 0, warnings 0, pages
  3,017, links 164,661**. (A pre-existing Windows thread-decoding traceback
  from the validator's own subprocess reader prints to stderr on this
  machine; the validator's verdict line and exit code are clean. Unchanged
  by this iteration.)

## Browser verification (representative records from I95 evidence register)

| Check | Result | Screenshot |
|---|---|---|
| EN-01 trail order: Methods (11) 3rd, before Faculty/Publications; caps + "Show all" present | PASS | `01-explore-EN01-order-desktop.png` |
| Expand publications group (31): hidden 25 → reveals all, button confirms expanded | PASS | — (DOM-verified) |
| SE-05 trail: Methods 3rd; Publications 49 capped ("Show all 49… 39 more") | PASS | `07-explore-SE05-cap-desktop.png` |
| EM-02 trail: "Methods named… (not registered)" DEM before Faculty; Technologies-named TEC-011/013 | PASS | `02-explore-EM02-methods-desktop.png` |
| Trail notes student-facing ("A method recorded for research in this field.") | PASS | `01` |
| EN-01 field page: "11 registered" lists all 11 methods (TEA, surrogate, active learning now visible) | PASS | `06-field-EN01-methods-full-desktop.png` |
| Methods index: computational section 12 incl. MTH-001 CFD; no "other methods" section | PASS | `04-methods-index-computational-desktop.png` |
| PI-01 §E: static flow figure, 7 nodes, decision distinct, no/yes + loop annotations; source in details | PASS | `03-field-PI01-flow-desktop.png` |
| PI-03 §E: flow figure renders (8 nodes) | PASS | — (DOM-verified) |
| PI-01 flow at 390 px: no horizontal overflow (375 ≤ 375), figure 313 px wide | PASS | `05-field-PI01-flow-mobile390.png` |

## Integrity checks

- `git diff -- Site/package.json Site/package-lock.json`: unchanged (no
  dependency installed).
- Builder regeneration touched only derived outputs (`field_guides.json`,
  `discovery-index.json`, compare/search shards, manifest); no
  `Site/src/content/**` or release files modified.
- Canonical IDs unchanged; no duplicate records; no new registered
  relations asserted (doc-named trail edges are labelled mentions derived
  mechanically from §D/§E, mirroring field-page semantics).
- Pre-existing untracked work preserved; nothing staged or committed.
