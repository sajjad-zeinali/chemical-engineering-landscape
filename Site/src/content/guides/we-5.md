---
id: "WE-5"
title: "WE-5 — Electrolyser bookkeeping: Faraday's law in a stack (TEC-007, contrast TEC-008)"
type: "worked_example"
related_ids: "TEC-007,TEC-008,TEC-009"
---

**Type:** energy / electrochemical systems. **Links:** TEC-007
(electrolyser), TEC-008 (fuel cell), TEC-009 (redox-flow battery, contrast in
C-5). **All voltages below are illustrative operating values, not measured
device data** (illustrative synthetic values); the relations are textbook synthesis.

### 1. Engineering problem

A bipolar electrolyser stack has 50 cells in electrical series, operated at
200 A. How much hydrogen is produced, how much electrical power is consumed,
and what specific energy does that imply? Where does the fuel cell differ?

### 2. Given and assumptions

`N = 50` cells, stack current `I = 200 A`, assumed cell voltage
`V_cell = 1.90 V`, Faradaic efficiency 100 % (assumed — see §6), water
splitting `2H₂O → 2H₂ + O₂`, `n = 2` electrons per H₂, `F = 96 485 C/mol`.

### 3. Method-selection rationale

Production rate in electrochemistry is set by **charge**, not by voltage:
Faraday's law counts electrons. Voltage sets the *energy cost per electron*.
Separating the two questions (rate vs cost) is the reasoning this example
teaches, and it is exactly the electrolyser/fuel-cell/RFB distinction in C-5.

### 4. Step-by-step reasoning

Per cell, moles of H₂ per second = `I/(nF)`. In a bipolar series stack the
*same* current passes through every cell and *every* cell produces hydrogen,
so the stack rate multiplies by `N`:

```
rate per cell = 200 / (2 × 96485) = 1.036×10⁻³ mol/s
stack rate    = 50 × 1.036×10⁻³  = 0.0518 mol/s  (= 186.6 mol/h)
volume (STP)  = 186.6 × 22.414 L/mol ≈ 4.18 m³/h (old-STP molar volume 22.414 L/mol; the modern IUPAC STP value is 22.711 L/mol, a 1.3% difference)
mass          = 186.6 × 2.016 g/mol ≈ 0.376 kg/h
```

Power (each cell consumes `V_cell × I`; series stack sums voltages):

```
P = N · V_cell · I = 50 × 1.90 × 200 = 19 000 W = 19.0 kW
specific energy = 19.0 kW / 0.376 kg/h = 50.5 kWh/kg(H₂)
```

Dimensional check: `C/s ÷ C/mol = mol/s` ✓; `V × A = W` ✓.

### 5. Interpretation — and the efficiency-basis trap

Two textbook reference voltages exist and must never be mixed:
reversible potential ≈1.23 V (25 °C, standard textbook value) and
thermoneutral voltage ≈1.48 V (HHV basis). Against the assumed 1.90 V/cell:

```
voltage efficiency (reversible basis)   = 1.23/1.90 = 64.7 %
voltage efficiency (thermoneutral basis) = 1.48/1.90 = 77.9 %
```

Both describe the same stack; they answer different questions (Gibbs vs
enthalpy basis). Quoting "efficiency" without its basis is meaningless —
a recurring error in student and popular treatments alike.

**Fuel-cell contrast (same bookkeeping, reversed direction).** If a 50-cell
fuel-cell stack ran at the same 200 A but an assumed 0.75 V/cell, it would
deliver `50 × 0.75 × 200 = 7.5 kW` while consuming hydrogen at the same
Faradaic molar rate per cell (before utilisation/crossover losses). The
device is *not* simply the electrolyser run backwards in practice —
catalysts, pressure, duty cycle and water management are optimised
differently (TEC-007/TEC-008 limitations) — but the charge bookkeeping is
identical, which is why the pair belongs in one comparison (C-5).

### 6. Limitations and common mistakes

- **Forgetting the `N` factor** (rates and power both scale with cell count
  in a bipolar stack; current does not multiply).
- Assuming 100 % Faradaic efficiency and stack-only power: real systems add
  crossover, shunt currents, balance-of-plant and degradation, so the
  50.5 kWh/kg above is a stack-level teaching figure, not a system rating.
- Confusing cell voltage with stack voltage, or reversible with
  thermoneutral efficiency bases (§5).
- Treating electrolyser, fuel cell and redox-flow battery as interchangeable:
  in an RFB energy scales with tank volume while power scales with stack
  size (TEC-009); here both scale with
  the stack because reactants are fed, not stored.

---
