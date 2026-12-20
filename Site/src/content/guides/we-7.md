---
id: "WE-7"
title: "WE-7 — Factorial experiment: seeing an interaction OFAT cannot (MTH-006 / MTH-007)"
type: "worked_example"
related_ids: "MTH-006,MTH-007"
---

**Type:** experimental design / statistics for process optimisation.
**Links:** MTH-006 (RSM/DoE), MTH-007 (ANOVA).

### 1. Engineering problem

Does temperature (A) and concentration (B) each affect yield, and does the
effect of A depend on B? A 2² factorial in coded units (−1 = low, +1 = high)
is run once per corner (illustrative synthetic yields, %):

| Run | A (temp.) | B (conc.) | Yield (%) |
|---|---|---|---|
| (1) | −1 | −1 | 42 |
| a | +1 | −1 | 55 |
| b | −1 | +1 | 48 |
| ab | +1 | +1 | 68 |

### 2. Method-selection rationale

Changing one factor at a time (OFAT) from the low–low corner would measure
A's effect only at low B (55−42 = 13 points) and B's effect only at low A
(48−42 = 6 points), then extrapolate additively to high–high predicting
42+13+6 = 61 % — missing the observed 68 %. The factorial estimates both main
effects averaged over both levels *and* their interaction from the same four
runs (MTH-006 operating principle).

### 3. Step-by-step reasoning

Effect = (mean response at high level) − (mean at low level), i.e.
contrast ÷ 2 for a 2² design:

```
Effect A  = [(55+68) − (42+48)]/2 = 16.5 percentage points
Effect B  = [(48+68) − (42+55)]/2 =  9.5 percentage points
Effect AB = [(42+68) − (55+48)]/2 =  3.5 percentage points
mean      = (42+55+48+68)/4       = 53.25 %
```

Coded model (coefficients = effect/2):
`ŷ = 53.25 + 8.25·x_A + 4.75·x_B + 1.75·x_A·x_B`,
which reproduces all four runs exactly (a saturated fit — see §5).

### 4. Interpretation

Temperature is the larger lever (+16.5 points on average), concentration
second (+9.5), and the positive interaction (+3.5) means A's benefit is
larger at high B (68−48 = 20 points) than at low B (13 points) — the effect
OFAT would misstate. For optimisation, RSM (MTH-006) would next add centre /
axial points to fit curvature and locate an optimum *inside* the studied
region; this 2² screen alone must not be extrapolated.

### 5. Limitations and common mistakes

- **No replication → no error estimate → no ANOVA F-test.** With one run per
  corner the model is saturated (zero residual degrees of freedom), so
  MTH-007 significance testing is impossible from these four numbers alone.
  Replication (and ideally centre points) is what turns effects into tested
  effects — MTH-007 states this plainly; the example shows why.
- Effects are in **percentage points** of yield, not percent relative change.
- A two-level design assumes local linearity between levels; curvature is
  invisible until centre/axial points are added (MTH-006 limitations).

---
