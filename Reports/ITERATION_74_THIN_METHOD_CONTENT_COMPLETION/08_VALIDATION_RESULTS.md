# 08 — Validation results

## Scientific validation
- Every payload sentence traced to fragment text and/or mined field-claim passages (§04 record); no numbers, protocols, limits or adoption claims introduced (049 symbolic only; 040/046/048 state collection evidence limits verbatim-grounded).
- Equations checked: kLa driving-force form, S·v=0, ΔG concentration dependence, log D_T relation, F₀ integral with stated 121.1 °C/z=10 basis, LRV log₁₀ definition — all match fragment/field sources with symbols+units defined.
- Distinctions verified against field docs: FBA/FVA/¹³C-MFA (BI-04), D/z/F₀ notation caveat (BI-07 §B + CLM-BI00148), HACCP-vs-HAZOP (050 fragment + 033), MPC identity (PS-03 §A CLM-PS00027), AF4 modes (039 fragment), LOPA IPL conditions (055 fragment + PS-05).
- Diff audit vs pre-I74 vocab backup: only `definition` + `educational` changed on the 19; technologies/processes/applications byte-identical records.

## Content validation
- 19/19 explicit COMPLETE classifications; register CSV has before/after words, payload flags, edu-entry status, source lists.
- No duplication beyond one-line purpose overlap (fragment intuitive vs vocab technical layers by design); no stale short text remains (scope-phrase lede absent in dist samples; builder "methodsWithDefinition" count now 56/56 at ≥10w).
- Remaining gaps explicit in entries (see §06 of this package).

## Website validation (all run post-final-edit)
| Check | Result |
|---|---|
| Builder release gate (125 files) | PASS (after manifest amendments ×2: vocab, semantics) |
| Astro build | PASS 3,005 pages |
| `validate_term_glosses.py` | PASS — 70 glosses, fingerprint matches, hrefs resolve |
| `validate_educational_layer.py` | PASS (errors 0; fragment set/shape/ledes intact — edu package untouched) |
| `validate_website.py` | 0 errors, 0 warnings (3,006 pages) |
| `regression_current.py` | PASS |
| Dist HTML sampling (13 methods + 2 controls) | Panels/lede/distinctions as §07 |
| Playwright rendered (desktop MTH-053, mobile MTH-038) | Panels present; readable (unstyled local-serve caveat) |

Note: `validate_phase3` pre-existing 1-error item from I73 unchanged (not re-run; unrelated frozen lineage).
