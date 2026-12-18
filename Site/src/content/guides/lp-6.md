---
id: "LP-6"
title: "LP-6 — Modelling ladder: equations → surrogates → governed hybrids → twins"
type: "pathway"
related_ids: "MTH-017,MTH-010,TEC-014,MTH-018"
---

`First-principles balances/simulation (strict) → function approximation & validation splits (strict for MTH-017) → surrogate within its sampled region → hybrid correction or PINN residual (MTH-010, strict: the PDE itself) → state-estimated digital twin loop (TEC-014, strict: modelling + monitoring fundamentals; helpful: surrogate speed layer) → active-learning experiment selection (MTH-018) closing the loop with new data`.
*Guardrail:* each rung adds an assumption (sampled region, known PDE,
synchronised sensors); later rungs do not retire the validation duties of
earlier ones (C-3).
