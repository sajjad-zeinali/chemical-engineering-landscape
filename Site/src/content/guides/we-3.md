---
id: "WE-3"
title: "WE-3 — From isotherm to usable capacity: Langmuir equilibrium and breakthrough (MTH-028 → MTH-029)"
type: "worked_example"
related_ids: "MTH-028,MTH-029,TEC-013"
---

**Type:** separation processes. **Links:** MTH-028 (adsorption
isotherms), MTH-029 (breakthrough tests), TEC-013 (adsorbent contactor).

### 1. Engineering problem

An adsorbent is characterised by a Langmuir isotherm. What is its equilibrium
loading at feed conditions, and how long can a bed actually run before
breakthrough — which is *not* the same number?

### 2. Given and assumptions (illustrative synthetic values)

Langmuir parameters `q_sat = 4.0 mol/kg`, `K = 2.0 bar⁻¹`; feed partial
pressure `p = 0.15 bar`; bed mass 100 kg; mass-transfer-zone utilisation
factor 0.70 (assumed, see §7); feed supply of the adsorbing species
0.075 mol/s (e.g. 0.50 mol/s total gas at 15 mol % — illustrative pilot scale).
Single component, isothermal, no competing adsorbates, equilibrium stated at
`p` only (kinetics enter only through the utilisation factor).

### 3. Method-selection rationale

Equilibrium (`q(p)`) answers "how much *can* the solid hold at this
concentration?" Breakthrough answers "how much will it hold *in flowing,
cyclic operation before the front exits the bed*?" Designing a cycle from
equilibrium alone systematically overstates run length; MTH-029 exists to
measure the difference.

### 4. Step-by-step reasoning

Langmuir equation (MTH-028): `q = q_sat·K·p / (1 + K·p)`.

```
q(0.15 bar) = 4.0 × 2.0 × 0.15 / (1 + 2.0 × 0.15) = 1.20 / 1.30 = 0.92 mol/kg
q(1.0 bar)  = 4.0 × 2.0 × 1.0  / (1 + 2.0 × 1.0)  = 8.0 / 3.0  = 2.67 mol/kg
```

Units: `K·p` dimensionless (bar⁻¹ × bar) ✓; `q` in mol/kg ✓. Note the
saturation shape: raising `p` 6.7× raises `q` only 2.9× — capacity is
bought cheaply at low pressure and expensively near `q_sat`.

Usable inventory before breakthrough (utilisation 0.70 applied to the
*feed-condition* equilibrium loading, not to `q_sat`):

```
n_usable = 100 kg × 0.92 mol/kg × 0.70 = 64.6 mol
t_break  ≈ n_usable / 0.075 mol/s = 862 s ≈ 14.4 min
```

### 5. Interpretation

**14 min** of feed capture before the mass-transfer zone exits, under the
stated pilot-scale assumptions. The bed is far from saturated at breakthrough:
≈30 % of its equilibrium inventory sits in the unused mass-transfer zone.
That gap — stoichiometric capacity vs usable capacity — is the central design
quantity of MTH-029, and the reason a breakthrough curve, not an isotherm
point, sizes a cycle.

### 6. Limitations and common mistakes

- **Using `q_sat` (4.0 mol/kg) or even `q(p)` without utilisation as the
  working capacity.** Here `q(p)` with utilisation wrongly set to 1 gives
  20.5 min vs the 14.4 min usable estimate (+43 %); using `q_sat` instead
  gives 88.9 min — a 6.2× overstatement of run time.
- The 0.70 utilisation is an *assumed teaching value*; in practice it comes
  from the measured breakthrough curve (MTH-029) for the actual feed, flow
  rate and particle size. It is not a property of the isotherm.
- Single-component Langmuir ignores competition (e.g. water) and mixture
  effects; MTH-028 notes pure-component isotherms need not
  predict mixtures without IAST or mixture data. Temperature swings, pressure
  drop, attrition and ageing also shift real cycles (TEC-013 limitations).
- Gas-phase holdup in the voids is neglected in the hand balance above —
  acceptable at this scale for teaching, not for plant design.

---
