---
id: "LP-1"
title: "LP-1 — Balances & flow → simulation fidelity ladder"
type: "pathway"
related_ids: "MTH-001,MTH-005,MTH-003,MTH-002,MTH-004"
---

`Conservation balances + Navier–Stokes (strict) → numerical discretisation & closures (CFD, MTH-001) → turbulence statistics (strict for MTH-005) → LES/DNS (MTH-005)`
Branch A: `Newtonian particle mechanics + contact laws (DEM, MTH-003) → fluid–particle drag (strict) → two-way coupling (CFD-DEM, MTH-002)`.
Branch B (parallel, not downstream): `kinetic picture of fluids (strict for MTH-004) → streaming/collision/moments → LBM for complex geometry`.
*Guardrail:* fluid mechanics is part of transport phenomena, not a topic
after it — read the chain in the order above (balances → discretisation), not "transport → fluid mechanics → CFD".
