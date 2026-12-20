---
id: "WE-4a"
title: "WE-4a — Bragg spacing from a peak position"
type: "worked_example"
related_ids: "MTH-021,MTH-025,MTH-028"
---

**Problem.** A powder pattern (Cu Kα, `λ = 0.15406 nm`, textbook value) shows
a peak at `2θ = 28.4°` (peak position from illustrative synthetic values). What lattice
spacing `d` does it imply?

**Reasoning.** Bragg's law (MTH-021): `2d·sinθ = n·λ`, first order
`n = 1`, with **θ the Bragg angle = half the measured 2θ**:

```
θ = 14.2°,  sinθ = 0.2453
d = λ / (2 sinθ) = 0.15406 / (2 × 0.2453) = 0.314 nm
```

**Common mistake.** Substituting 28.4° for θ gives `d = 0.162 nm` — wrong by
~2×. The θ/2θ distinction is the most frequent student error with Bragg's law
and is worth a permanent guardrail on any XRD display. Peak *position* gives
spacing/phase; intensities, broadening and shifts carry the further information MTH-021 lists, and none of that is claimed by this one-line
calculation.
