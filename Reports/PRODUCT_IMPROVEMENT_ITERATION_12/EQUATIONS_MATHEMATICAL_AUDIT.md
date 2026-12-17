# Equations and Mathematical Audit — Iteration 12

Inventory: ~1,198 equation occurrences across 67 field documents
(regex count, duplicates included). FLD-RE-01…07 contain none (qualitative
resource/environment fields — plausible, no error evidence found).
**Not every equation was re-derived this iteration.** Priority: re-examine
Iteration 8/8.1 corrections + every equation whose claim linkage changed.

## Re-verified (direct read this iteration)

### Hawkins skin factor — FLD-PI-04 (§B.4, `[CLM-PI00068]`) ✅ CORRECT
`S ≈ (k/k_d − 1)·ln(r_d/r_w)` — standard Hawkins form for a uniform
damaged zone. Variables defined (k, k_d, r_d, r_w), dimensionless ✓.
Assumptions stated: single-phase radial flow, uniform reduced-permeability
zone. Significance statement correct (log dependence ⇒ thin severe zone
dominates). No coefficient/sign error.

### Higuchi square-root relation — FLD-BI-05 (§B.2) ✅ FORM CORRECT; traceability fixed (CORR-0024)
`Q = [D(2A − C_s)C_s·t]^{1/2}` — classical Higuchi planar-matrix form ✓.
Dimensions: D[m²/s]·A[kg/m³]·C_s[kg/m³]·t[s] ⇒ [kg²/m⁴]^{1/2}=[kg/m²]
amount/area ✓. Variables defined; assumptions stated (pseudo-steady-state,
sink, planar, constant D, A≫C_s, fast dissolution) via `[CLM-BI00180]`.
Defect was purely evidentiary: equation claim `CLM-BI00097` unsourced —
corrected in Release 1.6 to Higuchi (1963) `SRC-BI0063`, Crossref-matched.

### SHAP — FLD-EM-01/EM-05/EN-09 method entries ✅ NO ERROR FOUND
Entries present SHAP as post-hoc feature attribution (`MTH-016`) with the
limitation "explains correlation, not causation" stated inline. (The
Iteration-8 "SHAP form" correction concerned attribution wording; no
Shapley-value equation is presented in these entries to re-derive.)

## Not re-derived (limitation)

Remaining ~1,195 equation occurrences were inventoried and rely on
Iteration 8's full-document read + claim-level sourcing (every equation
bears claim markers resolving to sources — 100% resolution verified in
`CLAIMS_AND_SOURCES_AUDIT.md`). A symbol-by-symbol dimensional audit of
all equations would be a separate multi-day exercise; none of the
sampled high-risk items contradicted their sources.
