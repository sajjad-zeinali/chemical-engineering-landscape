---
id: "WE-4b"
title: "WE-4b — BET surface area from a linearised isotherm"
type: "worked_example"
related_ids: "MTH-021,MTH-025,MTH-028"
---

**Problem.** From nitrogen uptake at 77 K (illustrative synthetic values,
noise-free points constructed from the parameters below — real data scatter
and need a defensible linear-range choice), find the monolayer capacity and
specific surface area.

**Given (synthetic).** Relative pressures `x = p/p₀` and adsorbed volumes
`V` (cm³ STP/g), generated from the BET equation with `V_m = 100 cm³ STP/g`
and `C = 100` so that the recovery below can be checked exactly:

| x = p/p₀ | V (cm³ STP/g) | y = x/[V(1−x)] |
|---|---|---|
| 0.05 | 88.5 | 0.000595 |
| 0.10 | 101.9 | 0.001090 |
| 0.20 | 120.2 | 0.002080 |
| 0.30 | 139.6 | 0.003070 |

**Method rationale.** In the BET linear range the transform
`x/[V(1−x)] = 1/(V_m·C) + [(C−1)/(V_m·C)]·x` is a straight line whose slope
and intercept return `V_m` and `C` (textbook synthesis; MTH-025
states the model and linear-range fitting in words).

**Step-by-step.**

```
intercept = 1/(V_m·C)        = 0.000100  (g/cm³, from the table)
slope     = (C−1)/(V_m·C)    = 0.00990
V_m = 1/(slope + intercept)  = 1/0.01000 = 100 cm³ STP/g   ✓ (recovers input by construction)
C   = slope/intercept + 1    = 100
```

Area (assumptions stated explicitly, because MTH-025 does not
define the units of `V_m`):

```
n_m = V_m / 22414 cm³·mol⁻¹ = 100/22414 = 4.46×10⁻³ mol/g
     (22414 cm³/mol is the STP molar volume, textbook definition)
S   = n_m · N_A · σ(N₂) = 4.46×10⁻³ × 6.022×10²³ × 0.162×10⁻¹⁸ m²
    = 435 m²/g
```

with `σ(N₂) = 0.162 nm²` the standard nitrogen cross-section assumed in
routine BET practice (textbook synthesis). Dimensional check:
`mol/g × molecules/mol × m²/molecule = m²/g` ✓.

**Interpretation.** ≈ **435 m²/g** for this synthetic material at the assumed
`C` and `σ`. The number is a *model-dependent comparator* (MTH-025 limitations), useful for ranking adsorbents/supports — not a direct
microscope measurement of geometric area.

**Limitations and common mistakes.**

- Using the wrong pressure range (the linear BET range must be selected and
  justified; micropore filling violates the flat-surface picture — all three
  cautions are already in MTH-025).
- Reporting area without adsorbate, temperature, `V_m`, `C` and range — the
  number is not reproducible without them.
- Treating BET area as pore geometry: it gives an equivalent area, not a
  pore-size distribution (MTH-025).

---
