# 09 — Structural decisions and DIF-C2 implications (Decision C)

Scope per Iteration 78 §4C: reassessed only for student-experience impact.
No taxonomy change is recommended in this audit; DIF-C2 is presented for the
owner's decision and **not** resolved here. Protected passages were counted,
not modified.

## DIF-C2 — "candidate MTH addition" passages (F03, P2, blocked)

**Exact issue (re-verified in rendered pages):** §D research-methods tables
in FLD-MA-01…08 and FLD-PS-07 present useful but unregistered methods as
"(candidate MTH addition)" / "(candidate MTH)" — taxonomy-workflow language
with no vocabulary ID, definition, or explanation behind it. Rendered census
in this audit: MA-01 ×5, MA-02 ×1, MA-03 ×5, MA-04 ×1, MA-05 ×7, MA-06 ×4,
MA-07 ×6, MA-08 ×4 ("candidate MTH addition" ×33) + PS-07 ×3 ("(candidate
MTH…)" variants) = **36 rendered passages on 9 pages** (I76 source census:
37 including one truncated MA-08 entry not matching the full phrase).
Technical content of the passages is sound (I76); the defect is framing:
a student cannot open the method, because no record exists, and is given
governance vocabulary instead of scientific prose.

### Options and implications (unchanged from I76 §02; audit concurs)

| Option | Student effect | Cost / prerequisites | Risks |
|---|---|---|---|
| **A. Register minimal vocab entries** for ~30 distinct candidates | Methods become openable records with definitions/explanations, like MTH-001…056 | Per-method canonical name/aliases + definition + ≥1 genuine source (vocab governance rule); several passages record NO_CITABLE_DATA_FOUND for dedicated sources (e.g. MA-07 electrochemical tests, MA-05 Raman) → those entries would be thin or still blocked; manifest amendment + gloss-inventory impact | Largest scope; quality unevenness risk if thin entries are forced |
| **B. Demote to prose** — drop "(candidate MTH addition)" tags, keep methods as named-but-unregistered techniques in §D | Jargon vanishes immediately; honesty pattern already exists on method pages ("mentions, not registered") | Zero new records; field-doc wording amendment via release process | Methods remain non-openable (but no longer pretend otherwise) |
| **C. Hybrid (recommended in I76; concurred here)** — register well-sourced candidates (e.g. SEC/GPC backed by CLM-MA00009; controlled-stress rheometry backed by CLM-MA00112), demote the rest to prose | Best-supported methods become findable; jargon gone everywhere | Per-method source verification for the registered subset only; release amendment | Requires sub-decisions per method; still the smallest *complete* fix |

**Consequence of continued inaction:** P2 comprehension friction localised
to 9 §D tables; no correctness impact; no other workstream depends on the
choice. **Decision required: owner picks A, B, or C.** Until then the 36
rendered passages stay verbatim — this audit verified their presence and
changed nothing.

## PI-08 grab-bag scope (F13, P3)

FLD-PI-08 "Minerals Processing and Bulk Chemicals" spans beneficiation,
hydrometallurgy, ammonia/fertilizers, cement, sulfuric acid, kraft pulping,
and nuclear fuel-cycle processing. Student impact after I76 is **low**: the
scope line states the shared-unit-operations logic, six named subfields and
seven industry topics (flotation, leaching/SX, ammonia/fertilizers, cement,
sulfuric acid…) are separable entry points, and §A documents boundaries.
Cost borne today: one 3,609-word page for an industry-specific reader.
**Audit position:** no split/merge/rename recommended on student grounds;
splitting would be a taxonomy-governance act with identifier/content
consequences far beyond this audit's remit. Revisit only if taxonomy
governance reopens PI domain structure.

## BI-36 / BI-37 / BI-40 meta-topics (no finding)

- TOP-BI-36 (quantitative purification performance across media) states its
  cross-unit comparison role and distinguishes itself from TOP-BI-09…13.
- TOP-BI-37 (achieved production metrics) explicitly frames itself as
  "a curated-evidence topic; no universal titre is asserted".
- TOP-BI-40 (thermal-process parameters & nutraceutical stability) states
  the reporting-practice question without asserting product values.

All three pages render coherently with sources and questions (verified).
Their meta/curated character is now *declared in the description a student
reads first*, which resolves the I75 comprehension concern. Whether such
topics belong in the unit-topic sequence is a taxonomy-intent question for
the owner; there is no demonstrated student harm, and no merge/delete is
recommended from this audit.

## topics.json duplication (F12, P3, reframed with evidence)

Three copies exist; only one feeds the site:

| Copy | Records | Identity | Role |
|---|---|---|---|
| `Data/Releases/CONTENT-RELEASE-1.11/taxonomy/topics.json` | 248 | authoritative (manifest-checksummed) | Builder input (`build_website_data.py:48`) |
| `Site/src/data/topics.json` | 248 | **byte-identical** to release (SHA-256 `39783760…`) | Builder output (`:1198`) — normal generated copy, not drift |
| `Data/taxonomy/topics.json` | 248 | differs from release in **247/248** records (pre-I75 stub descriptions) | Frozen Phase-3 lineage; builder never reads it |

Student impact: **zero** (site renders the release copy). Maintainability
impact: a maintainer editing the root copy expecting a site change would be
silently ignored, and the stale copy invites wrong-source edits. Remedy
belongs to release governance (mark root copy frozen/provenance-labelled, or
regenerate under a future release act) — not a student-facing fix, and not
a reason to delay cleanup if cleanup merely documents the authority chain.

## PS-01 "process simulation" subfield overlap (F07, P3)

SUB-PS-01-04 "process simulation" sits under FLD-PS-01 (Process Synthesis
and Design), while FLD-PS-02 *is* Process Modelling and Simulation.
Mitigations already in place: PS-01/PS-02 ledes state the division of
labour; PS-02's card says "choosing what to build is FLD-PS-01". Residual
defect: the subfield landing page itself (0 mentions of FLD-PS-02) presents
PS-01 synthesis context under a simulation title, with honest "no direct
claims / parent-field context" labelling that prevents misinformation but
not misdirection. **Audit position:** keep the registered subfield (it is
§C-verbatim from the field document); add a collision cross-reference
("simulation as a field is FLD-PS-02…") via the smallest builder/template
change the implementer finds clean. No taxonomy redesign.

## Summary table

| Issue | Student impact (this audit) | Recommended owner posture |
|---|---|---|
| DIF-C2 (36 passages) | P2, localised | **Decide A/B/C** (audit: C, fallback B) |
| PI-08 grab-bag | P3, low after I76 | No action; governance only |
| BI-36/37/40 | None demonstrated | No action; intent question only |
| topics.json duplication | None (student); P3 hygiene (maintainer) | Provenance-mark root copy at next release act |
| PS-01 simulation subfield | P3 misdirection on one page | Add cross-ref; keep subfield |
| EN-05 PRC-004 parenthetical (F10) | P3 | Governed wording fix when convenient |
