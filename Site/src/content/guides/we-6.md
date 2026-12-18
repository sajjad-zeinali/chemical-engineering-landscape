---
id: "WE-6"
title: "WE-6 — Pinch targeting by the heat cascade (MTH-034)"
type: "worked_example"
related_ids: "MTH-034,TEC-006"
---

**Type:** process systems / optimisation. **Links:** MTH-034
(pinch analysis) and TEC-006 (exchangers sized after targeting).

### 1. Engineering problem

Four streams (below) must be heated/cooled. What are the *minimum* hot and
cold utility demands at `ΔT_min = 10 K`, and where is the pinch — before any
exchanger network is designed?

### 2. Given and assumptions (illustrative synthetic values)

Constant heat-capacity flow rates `CP` [kW/K]; steady state; no phase change;
no utility structures assumed in advance.

| Stream | Type | Supply → Target (°C) | CP (kW/K) | Duty (kW) |
|---|---|---|---|---|
| H1 | Hot | 160 → 30 | 1.0 | 130 |
| H2 | Hot | 210 → 60 | 3.0 | 450 |
| C1 | Cold | 20 → 230 | 1.5 | 315 |
| C2 | Cold | 100 → 200 | 1.5 | 150 |

Total hot duty available 580 kW; total cold demand 465 kW.

### 3. Method-selection rationale

Pinch analysis targets utility *before* network design: shift every hot
temperature down by `ΔT_min/2` and every cold temperature up by `ΔT_min/2`,
then cascade heat down the resulting temperature intervals. Any interval where
cumulative surplus goes negative must be fed by hot utility at the top — that
most-negative cumulative value *is* the minimum hot utility. This is the
procedure MTH-034 describes in words ("shifted by ΔTmin/2 …
closest approach defines the pinch").

### 4. Step-by-step reasoning (heat cascade)

Shifted interval boundaries (°C): 235, 205, 155, 105, 55, 25.
Interval surplus = `(ΣCP_hot − ΣCP_cold) × ΔT_interval` in that interval.

| Shifted interval (°C) | ΣCP_hot − ΣCP_cold (kW/K) | Interval surplus (kW) | Cumulative (kW) |
|---|---|---|---|
| 235 → 205 | 0 − 1.5 = −1.5 | −45 | −45 |
| 205 → 155 | 3.0 − 3.0 = 0 | 0 | −45 |
| 155 → 105 | 4.0 − 1.5 − 1.5 = +1.0 | +50 | +5 |
| 105 → 55 | 4.0 − 1.5 = +2.5 | +125 | +130 |
| 55 → 25 | 1.0 − 1.5 = −0.5 | −15 | +115 |

The most negative cumulative value is −45 kW (at shifted 205 °C), so
`Q_H,min = 45 kW`. Overall balance gives
`Q_C,min = Q_H,min + Σsurplus = 45 + 115 = 160 kW`.
Check: `Q_H + hot duties = 45 + 580 = 625`; `cold duties + Q_C = 465 + 160 = 625` ✓.

### 5. Interpretation

**Minimum hot utility 45 kW, minimum cold utility 160 kW**, with an interior
pinch at shifted 205 °C — i.e. hot-side pinch temperature 210 °C and cold-side
200 °C (approach = `ΔT_min` = 10 K, as constructed). Above the pinch the
process is a net heat sink (needs the 45 kW precisely at the top, because C1
must reach 230 °C while the hottest hot stream supplies only 210 °C); below
it, a net source rejecting 160 kW. No heat may be transferred across the
pinch in a utility-optimal network (MTH-034 "no heat across pinch" rule).

### 6. Limitations and common mistakes

- **Designing exchangers before targeting.** Sizing hardware first (WE-1)
  without the utility targets can lock in avoidable utility use.
- Treating `ΔT_min` as given by nature: it is an economic choice (smaller
  `ΔT_min` → less utility, more area). Optimising it needs the cost trade-off
  of TEA (MTH-032) — pinch gives the energy target, not the economic optimum.
- Constant-`CP`, steady-state, single-phase assumptions; real streams with
  phase change or strong `cp(T)` need segmented intervals. Controllability
  and dynamics are outside the method (MTH-034 limitations).

---
