# 05 — Important corrections and distinctions (technical notes)

## FBA (041) vs FVA (042) vs ¹³C-MFA (043) — three different questions
- **FBA** answers: *what is the best achievable flux distribution under stated bounds/objective?* (one LP optimum; underdetermined, alternative optima common).
- **FVA** answers: *what range can each flux take across the feasible space (at a stated objective level)?* — defensibility ranges + blocked reactions; thermodynamic ΔG-sign constraints are a separate, concentration-conditional layer. Quoting an FVA range without its objective level (or thermodynamic basis) is meaningless.
- **¹³C-MFA** answers: *what fluxes are consistent with measured isotope labelling?* — it closes exactly the degrees of freedom stoichiometry leaves free, at the cost of tracer experiments, MS/NMR data and an atom-transition model; outputs are estimates, not measurements. Entries cross-refuse answer-swapping (041 limitations name 043; 043 purpose names FBA's gap).

## D / z / F₀ (049)
D_T is organism+matrix-specific time for one log₁₀ reduction at temperature T; z is the temperature shift changing D tenfold (log D_T = log D_ref − (T−T_ref)/z); F₀ integrates a profile into equivalent minutes at a *stated* reference (conventionally 121.1 °C, z=10 °C — other bases must be declared). FLD-BI-07 records no verified product-specific values (CLM-BI00148); payload asserts none. Non-log-linear tails invalidate simple integrals — stated.

## HACCP (050) vs HAZOP (MTH-033, already complete)
HACCP is a preventive *management system* (7 principles: hazard analysis → CCPs → critical limits → monitoring → corrective actions → verification → records) owned by operations; HAZOP is a qualitative deviation study. Payload states this contrast; prerequisite is per-product hazard data, not a generic checklist.

## MPC (053) — identity resolved from project evidence
Former "definition" was FLD-PS-03 §D's limitation cell ("Online computation and model fidelity [CLM-PS00029]"). Canonical identity from PS-03 §A ("explicit model inside repeated constrained optimization", CLM-PS00027) + fragment: receding-horizon, constraint-explicit, multivariable — distinguished from PID single-loop control. Limitation content preserved in payload (computation/model fidelity, horizon/terminal-condition dependence).

## AF4 general (039) vs AF4-for-liposomes (045)
039 teaches the instrument principle incl. the essential normal↔steric elution-order inversion. 045 is the *application record* restricted to the ASTM E3409-24 recognised scope for liposomes — same physics, narrower claim. Mode/recovery/dilution caveats inherited explicitly.

## 051 disentanglement; 055 lineage
051: hierarchy (decision order) ≠ shortcut estimates (correlation sizing) — conflating them (old definition) hid both. 055 LOPA: IPL crediting arithmetic vs tolerable risk; independence is an assumption to be audited, not a free multiplier (common-cause failure named).
