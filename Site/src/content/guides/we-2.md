---
id: "WE-2"
title: "WE-2 — Is pore diffusion disguising the kinetics? Thiele modulus diagnostic (MTH-030)"
type: "worked_example"
related_ids: "MTH-030"
---

**Type:** reaction engineering. **Links:** MTH-030 (reactor
experimentation; differential vs integral designs, η and φ₁ definitions, which this example uses).

### 1. Engineering problem

Intrinsic kinetics were measured on crushed catalyst. Will the same rate be
observed in a 2 mm pellet (radius `R` = 2 mm) used in the reactor, or will
reactant starvation inside the pellet disguise the kinetics?

### 2. Given and assumptions (illustrative synthetic values + textbook synthesis)

First-order reaction, intrinsic rate constant per pellet volume
`k = 0.020 s⁻¹`, effective diffusivity `D_eff = 2.0×10⁻⁹ m²/s`. Spherical,
isothermal pellet; constant `D_eff`; surface concentration equal to bulk
(no external film — tested separately, §7); irreversible first-order kinetics.

### 3. Method-selection rationale

Before fitting any reactor model, the experimenter must know whether the
measured rate is kinetic or transport-controlled. The Thiele modulus compares
reaction rate to pore-diffusion rate; the effectiveness factor `η` converts
the intrinsic rate to the rate actually observed in the pellet. This is the
diagnostic MTH-030 names but does not numerically illustrate.

### 4. Step-by-step reasoning

Equations (MTH-030, textbook form for a first-order spherical pellet):

```
φ₁ = R · √(k / D_eff)
η  = (3/φ₁²) · (φ₁ · coth φ₁ − 1)
observed rate constant  k_obs = η · k
```

Dimensional check first: `√[(s⁻¹)/(m²·s⁻¹)] = m⁻¹`, times `R` [m] → φ₁
dimensionless ✓.

| Pellet radius R | φ₁ | η | k_obs = ηk |
|---|---|---|---|
| 2.0 mm | 6.32 | 0.40 | 0.0080 s⁻¹ |
| 0.5 mm | 1.58 | 0.87 | 0.0173 s⁻¹ |
| 0.2 mm (crushed) | 0.63 | 0.97 | 0.0195 s⁻¹ |

Worked line for `R` = 2.0 mm:
`φ₁ = 0.002 × √(0.020 / 2.0×10⁻⁹) = 0.002 × 3162 = 6.32`;
`η = (3/6.32²)(6.32·coth 6.32 − 1) ≈ 0.40`.

### 5. Interpretation

In the 2 mm pellet only ~40 % of the pellet volume is effectively used: the
observed rate is 2.5× lower than the intrinsic rate. An engineer who fitted
`k_obs` as if it were intrinsic `k` would under-design the reactor and would
read a distorted (transport-flattened) temperature dependence. Crushing to
0.2 mm recovers η ≈ 0.97 — which is precisely why intrinsic kinetics are
measured on crushed catalyst, and why MTH-030 insists on varying particle size.

### 6. Limitations and common mistakes

- **Mistaking `k_obs` for `k`.** The single most consequential error this
  diagnostic prevents.
- The η–φ₁ formula above is only for first-order, isothermal, spherical
  pellets with constant `D_eff`. Changing order, geometry or strong
  non-isothermality changes the relation (textbook synthesis; not derived here).
- Internal diffusion is only half the disguise: external film resistance must
  be tested separately by varying flow/agitation (MTH-030), and heat effects
  checked independently. A φ₁ test alone does not clear an experiment.
- `D_eff` is itself estimated (porosity/tortuosity models); its uncertainty
  propagates directly into φ₁.

---
