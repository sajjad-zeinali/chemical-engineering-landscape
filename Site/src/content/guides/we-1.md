---
id: "WE-1"
title: "WE-1 — Sizing a counter-current heat exchanger by LMTD (TEC-006)"
type: "worked_example"
related_ids: "TEC-006,MTH-034"
---

**Type:** transport phenomena / energy. **Links:** TEC-006
(heat exchanger, `Q = U·A·ΔT_lm`); targeting context MTH-034.

### 1. Engineering problem

Recover heat from a hot stream to a cold stream in a single counter-current
exchanger. How much area is needed for a specified duty and terminal
temperatures, at an assumed overall coefficient?

### 2. Given and assumptions (illustrative synthetic values)

| Stream | Inlet | Outlet (specified) | Heat-capacity rate `ṁ·cp` |
|---|---|---|---|
| Hot | 90 °C | 50 °C | 12 kW/K |
| Cold | 20 °C | 50 °C | 16 kW/K |

Assumed overall coefficient `U = 0.50 kW·m⁻²·K⁻¹` (500 W·m⁻²·K⁻¹, taken as
already fouling-inclusive for this estimate). Steady state, constant `cp`,
no phase change, negligible heat loss.

### 3. Method-selection rationale

A `Q = U·A·ΔT_lm` calculation is appropriate because both terminal temperatures
are fixed, the flow is single-phase, and a single mean driving force is
meaningful along the exchanger. Counter-current flow is chosen because it keeps
a positive approach at both ends (see §7 for the co-current failure mode).

### 4. Step-by-step reasoning

Duty from either side (must agree — this is the first check):

```
Q = (ṁcp)_hot · (90 − 50) = 12 × 40 = 480 kW
Q = (ṁcp)_cold · (50 − 20) = 16 × 30 = 480 kW   ✓ balance closes
```

Terminal approaches for counter-current flow:

```
ΔT1 = 90 − 50 = 40 K   (hot-in end, vs cold-out)
ΔT2 = 50 − 20 = 30 K   (hot-out end, vs cold-in)
ΔT_lm = (ΔT1 − ΔT2) / ln(ΔT1/ΔT2) = (40 − 30) / ln(40/30) = 34.8 K
```

Area:

```
A = Q / (U · ΔT_lm) = 480 / (0.50 × 34.8) = 27.6 m²
```

### 5. Equations and symbols

`Q = U·A·ΔT_lm`, where `Q` duty [kW], `U` overall coefficient
[kW·m⁻²·K⁻¹] combining both films and the wall, `A` area [m²], `ΔT_lm`
log-mean temperature difference [K]. TEC-006 states this relation;
the symbol order in its one-line definition is clarified here.

### 6. Units and dimensional check

`kW·m⁻²·K⁻¹ × m² × K = kW` ✓. `480 kW / (0.50 × 34.8 kW·m⁻²)` gives m² ✓.

### 7. Interpretation

About **28 m²** at the assumed `U`. The answer is only as good as `U`: if
fouling halves `U`, the area doubles for the same duty — `U`, not the
log-mean, is usually the dominant uncertainty in early sizing.

### 8. Limitations and common mistakes

- **Arithmetic mean instead of log mean.** `(40+30)/2 = 35 K` happens to be
  close here, but for approaches of 60 K and 10 K the log mean is 27.9 K while
  the arithmetic mean is 35 K — a 25 % area error (illustrative contrast).
- **Co-current temperature cross.** In co-current flow the outlet approaches
  would be 90−20 = 70 K and 50−50 = 0 K: the cold stream can never exceed the
  hot outlet, and the required area diverges. Checking both end approaches
  (no cross, both ≥ the plant's chosen minimum approach) comes *before* area.
- Ignoring fouling, pressure-drop limits, and materials; treating a
  phase-change duty with a single LMTD without checking the temperature
  profile. Pinch targeting (WE-6) decides whether this duty should be recovered
  at all before any exchanger is sized.

---
