# Contradiction and Evidence-Gap Register

**Date:** 2026-12-12  **Issues:** 30

Status labels: `UNRESOLVED` (both positions retained), `OPEN_QUESTION` (scientific question, not missing evidence), `ACCEPTED_EXCEPTION` (documented limitation), `RESOLVED` / `RESOLVED_WITH_PROVENANCE` (fixed with audit trail), `OPEN_FOR_FUTURE_RESOLUTION` (maintenance item).

| ID | Affected entity | Nature | Resolution | Status | Confidence |
|---|---|---|---|---|---|
| `ISS-0001` | FLD-EN-08 | Different denominators (collected vs total generated), scopes and reporting rule | Both retained side by side; no single global rate asserted. Confirms PARTIAL status for FLD-EN-08. | UNRESOLVED | High for each source; low for any combined single number |
| `ISS-0002` | FLD-PI-08 | Different scope/aggregation of operating envelope; source-specific conditions | Both ranges retained; no universal design condition asserted. | UNRESOLVED | Medium |
| `ISS-0003` | FLD-PI-03 | Genuine scientific debate with method-dependent evidence | Recorded as an OPEN research question, not an evidence gap; TGA-FTIR subfield evidence gap closed. | OPEN_QUESTION | Medium |
| `ISS-0004` | FLD-PI-03 | Different thermal/depositional sensitivity and alteration effects | Preserved as an open maturity-proxy question. | OPEN_QUESTION | Medium |
| `ISS-0005` | FLD-SE-08 | Different impeller, baffling, regime and definition of power number | Contradiction preserved; no single exponent adopted. | UNRESOLVED | Medium |
| `ISS-0006` | FLD-SE-05 | Different pore/transport regimes and modelling scopes | Both positions retained; no consensus asserted. | UNRESOLVED | Medium |
| `ISS-0007` | FLD-EM-02 | Different publication milestones (communication vs full paper) | Both dates retained with DOI metadata; no silent resolution. | RESOLVED_WITH_PROVENANCE | High |
| `ISS-0008` | FLD-MA-05 | Resident anion and pH dependent; competing layer attraction/repulsion effects | Preserved as system-dependent; no universal spacing rule asserted. | UNRESOLVED | Medium |
| `ISS-0009` | FLD-MA-04 | Documented trade-off, reaction-dependent net effect | Trade-off retained; sources disagree on net effect for specific reactions. | UNRESOLVED | Medium |
| `ISS-0010` | FLD-EN-05 | Different snapshot years and installed/operating/announced scope | Figures retained with scope labels; planned capacity not reported as installed. | RESOLVED_WITH_PROVENANCE | High |
| `ISS-0011` | 16 claim records | Intentional evidence-gap records, not source-less factual claims | Retained; future schema must exempt them from 'claim without source' failure. | ACCEPTED_EXCEPTION | High |
| `ISS-0012` | FLD-BI-07, FLD-EN-08, FLD-RE-05, FLD-SE-07 | Genuine absence of accessible evidence for named subfields or quantitative value | Retained honestly; no promotion to COMPLETE to improve statistics. | ACCEPTED_EXCEPTION | High |
| `ISS-0013` | Faculty coverage | Definitional inconsistency, not a data error | Reconciled in Phase 3: any-tier 63/4; PRIMARY+SECONDARY 60/7. No mapping record changed. | RESOLVED | High |
| `ISS-0014` | Phase 1 registries | Same document registered in two domains | Canonicalized; retired IDs retained as aliases. | RESOLVED | High |
| `ISS-0015` | FLD-* claim markers | Formatting defect, not a scientific disagreement | Normalized to one [CLM-XX#####] marker each; 0 non-standard markers remain. | RESOLVED | High |
| `ISS-0016` | Data/taxonomy/topics_PI.json | Serialization defect | Repaired and re-merged; 248 topics / 406 questions restored. | RESOLVED | High |
| `ISS-0017` | Method vocabulary | Vocabulary governance gap | Registered as MTH-035..056 with definitions, aliases and sources; vocabulary v1.1. | RESOLVED | High |
| `ISS-0018` | SRC-PS0007 | Bibliographic mis-link | URL corrected and verification status set to VERIFIED_BIBLIOGRAPHIC_RECORD. | RESOLVED | High |
| `ISS-0019` | Faculty mapping | Evidence-strength limitation, not a contradiction | Retained with explicit tiers; no promotion to PRIMARY. | ACCEPTED_EXCEPTION | Medium |
| `ISS-0020` | Faculty mapping | Coverage gap in parent evidence | Classified from declared areas only; NO_PUBLICATION_RECORD recorded. | ACCEPTED_EXCEPTION | Medium |
| `ISS-0021` | Source metadata | Missing DOI in parent UT/SUT/AUT records | No DOI invented; enrichment only on verified match (none applied). | ACCEPTED_EXCEPTION | High |
| `ISS-0022` | Vendor-derived claims | Potential commercial-overstatement risk | Labelled INDUSTRY_CLAIMED; corroboration sought where available. | ACCEPTED_EXCEPTION | Medium |
| `ISS-0023` | BI 3D-printed stationary phase | Provenance layering, not a contradiction | Both records retained; earlier caveat preserved for audit. | RESOLVED_WITH_PROVENANCE | High |
| `ISS-0024` | Global trends | Sampling limitation | No growth rates, rankings or shares computed; limitation stored per signal. | ACCEPTED_EXCEPTION | High |
| `ISS-0025` | Parent profiles | Path staleness | Paths preserved verbatim as source text; no file copied from unverified path. | OPEN_FOR_FUTURE_RESOLUTION | High |
| `ISS-0026` | FLD-EN-09 | Accessible-evidence limitation | Explicit NO_CITABLE_DATA_FOUND retained; no characterisation factors asserted. | ACCEPTED_EXCEPTION | High |
| `ISS-0027` | Phase 2 blacklist scan | Negation false positive | Scanner made negation-aware; provenance text preserved. | RESOLVED | High |
| `ISS-0028` | FLD-RE-05 | Quantitative evidence gap | Field remains PARTIAL; values not invented. | ACCEPTED_EXCEPTION | High |
| `ISS-0029` | FLD-SE-07 | Recent-literature and plant-data gap | Field remains PARTIAL. | ACCEPTED_EXCEPTION | High |
| `ISS-0030` | FLD-BI-07 | Subfield and quantitative gap | Field remains PARTIAL; D/z/F0 retained as notation, not values. | ACCEPTED_EXCEPTION | High |

## Detailed records

### ISS-0001 — FLD-EN-08

- **Conflict/gap:** UNEP/ISWA report ~15% of collected MSW incinerated with energy recovery and 25-29% thermal WtE in selected jurisdictions; Eurostat reports 25.2% of total generated municipal waste incinerated in EU-27 (2023) and 43.3% prepare-for-reuse/recycle vs 48.0% headline.
- **Sources:** CLM-EN00049, CLM-EN00093, CLM-EN00094, CLM-EN00095
- **Nature:** Different denominators (collected vs total generated), scopes and reporting rules
- **Authority note:** S5 intergovernmental statistics preferred over S2 summary, but neither is discarded
- **Resolution:** Both retained side by side; no single global rate asserted. Confirms PARTIAL status for FLD-EN-08.
- **Status:** UNRESOLVED · **Confidence:** High for each source; low for any combined single number
- **Limitation:** Rates are not interchangeable; no averaging performed.

### ISS-0002 — FLD-PI-08

- **Conflict/gap:** Haber-Bosch conditions reported as ~450 C / 10 MPa in one source and 350-550 C / 100-450 bar in others.
- **Sources:** CLM-PI00130, CLM-PI00152
- **Nature:** Different scope/aggregation of operating envelope; source-specific conditions
- **Authority note:** S1/S3 peer-reviewed and textbook evidence; S6 not used
- **Resolution:** Both ranges retained; no universal design condition asserted.
- **Status:** UNRESOLVED · **Confidence:** Medium
- **Limitation:** Values are source-specific, not a single process specification.

### ISS-0003 — FLD-PI-03

- **Conflict/gap:** Asphaltene island (single aromatic core) vs archipelago (multicore) structural models; newer work indicates sample- and method-dependence.
- **Sources:** CLM-PI00039, CLM-PI00051, CLM-PI00148, CLM-PI00149
- **Nature:** Genuine scientific debate with method-dependent evidence
- **Authority note:** S1 primary structural studies preferred; both positions retained
- **Resolution:** Recorded as an OPEN research question, not an evidence gap; TGA-FTIR subfield evidence gap closed.
- **Status:** OPEN_QUESTION · **Confidence:** Medium
- **Limitation:** No consensus; no single universal asphaltene structure asserted.

### ISS-0004 — FLD-PI-03

- **Conflict/gap:** Vitrinite reflectance Ro and hopane/sterane/terpane biomarker ratios disagree as maturity proxies.
- **Sources:** CLM-PI00045, CLM-PI00046
- **Nature:** Different thermal/depositional sensitivity and alteration effects
- **Authority note:** S2 reviews and S3 textbook material
- **Resolution:** Preserved as an open maturity-proxy question.
- **Status:** OPEN_QUESTION · **Confidence:** Medium
- **Limitation:** No single maturity indicator asserted as universally valid.

### ISS-0005 — FLD-SE-08

- **Conflict/gap:** Published impeller power/scale-up exponents span approximately -1 to +0.5 across studies.
- **Sources:** CLM-SE00070
- **Nature:** Different impeller, baffling, regime and definition of power number
- **Authority note:** S1/S3 sources; disagreement explicitly reported by the retrieved review
- **Resolution:** Contradiction preserved; no single exponent adopted.
- **Status:** UNRESOLVED · **Confidence:** Medium
- **Limitation:** Full-scale validation of a scale-up rule remains an evidence gap.

### ISS-0006 — FLD-SE-05

- **Conflict/gap:** The solution-diffusion model is simultaneously challenged and defended in recent membrane literature.
- **Sources:** CLM-SE00045
- **Nature:** Different pore/transport regimes and modelling scopes
- **Authority note:** S1/S2 review and commentary sources
- **Resolution:** Both positions retained; no consensus asserted.
- **Status:** UNRESOLVED · **Confidence:** Medium
- **Limitation:** Model validity is regime-dependent.

### ISS-0007 — FLD-EM-02

- **Conflict/gap:** SAFT origin attributed to 1989 Fluid Phase Equilibria communication and 1990 I&EC Research paper.
- **Sources:** CLM-EM00014
- **Nature:** Different publication milestones (communication vs full paper)
- **Authority note:** S1/S3 bibliographic records
- **Resolution:** Both dates retained with DOI metadata; no silent resolution.
- **Status:** RESOLVED_WITH_PROVENANCE · **Confidence:** High
- **Limitation:** Distinction recorded in the source notes.

### ISS-0008 — FLD-MA-05

- **Conflict/gap:** Increasing LDH layer charge density reported to narrow interlayer spacing in some systems and expand it in others.
- **Sources:** CLM-MA00108
- **Nature:** Resident anion and pH dependent; competing layer attraction/repulsion effects
- **Authority note:** S1/S2 experimental and review sources
- **Resolution:** Preserved as system-dependent; no universal spacing rule asserted.
- **Status:** UNRESOLVED · **Confidence:** Medium
- **Limitation:** Design rule remains contested.

### ISS-0009 — FLD-MA-04

- **Conflict/gap:** Hierarchical zeolites: added mesoporosity improves diffusion/accessibility but can reduce micropore shape selectivity and acid-site density.
- **Sources:** CLM-MA00049, CLM-MA00050
- **Nature:** Documented trade-off, reaction-dependent net effect
- **Authority note:** S2 reviews and S1 original studies
- **Resolution:** Trade-off retained; sources disagree on net effect for specific reactions.
- **Status:** UNRESOLVED · **Confidence:** Medium
- **Limitation:** No averaged performance claim.

### ISS-0010 — FLD-EN-05

- **Conflict/gap:** IEA capture capacity figures reported as >40, almost 45 and >50 MtCO2/yr; announced 2030 capacity >430 MtCO2/yr.
- **Sources:** CLM-EN00031, CLM-EN00032
- **Nature:** Different snapshot years and installed/operating/announced scope
- **Authority note:** S5 agency sources preferred; dates retained
- **Resolution:** Figures retained with scope labels; planned capacity not reported as installed.
- **Status:** RESOLVED_WITH_PROVENANCE · **Confidence:** High
- **Limitation:** No single capacity number used.

### ISS-0011 — 16 claim records

- **Conflict/gap:** Sixteen claim records have empty source_ids: NO_CITABLE_DATA_FOUND gap records, ASSUMPTION boundary rules and UNCERTAIN notes.
- **Sources:** none — evidence-gap record
- **Nature:** Intentional evidence-gap records, not source-less factual claims
- **Authority note:** Methodology RESEARCH_METHODOLOGY.md §3.2 permits explicit gap records
- **Resolution:** Retained; future schema must exempt them from 'claim without source' failure.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** They carry no factual assertion requiring a source.

### ISS-0012 — FLD-BI-07, FLD-EN-08, FLD-RE-05, FLD-SE-07

- **Conflict/gap:** Four taxonomy fields remain PARTIAL after Phase 1.1 deepening.
- **Sources:** none — evidence-gap record
- **Nature:** Genuine absence of accessible evidence for named subfields or quantitative values
- **Authority note:** Gap notes in field front matter and Phase 1.1 report
- **Resolution:** Retained honestly; no promotion to COMPLETE to improve statistics.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** Core treatments remain evidence-backed.

### ISS-0013 — Faculty coverage

- **Conflict/gap:** Phase 2 reported 63/67 represented fields alongside 7 unrepresented fields using two different tier bases.
- **Sources:** none — evidence-gap record
- **Nature:** Definitional inconsistency, not a data error
- **Authority note:** Canonical mapping records are authoritative
- **Resolution:** Reconciled in Phase 3: any-tier 63/4; PRIMARY+SECONDARY 60/7. No mapping record changed.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** Both views documented with explicit definitions.

### ISS-0014 — Phase 1 registries

- **Conflict/gap:** Five cross-domain duplicate sources and one later duplicate DOI (SRC-BI0056/SRC-RE0020) were registered under two IDs.
- **Sources:** SRC-BI0056, SRC-RE0020
- **Nature:** Same document registered in two domains
- **Authority note:** Bibliographic identity by DOI and title
- **Resolution:** Canonicalized; retired IDs retained as aliases.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** Alias provenance preserved.

### ISS-0015 — FLD-* claim markers

- **Conflict/gap:** 104 multi-ID/trailing-text claim brackets and 13 four-digit IDs were not resolvable by the exact-marker site resolver.
- **Sources:** none — evidence-gap record
- **Nature:** Formatting defect, not a scientific disagreement
- **Authority note:** Claim registry IDs are canonical
- **Resolution:** Normalized to one [CLM-XX#####] marker each; 0 non-standard markers remain.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** Check output of Scripts/normalize_claim_markers.py.

### ISS-0016 — Data/taxonomy/topics_PI.json

- **Conflict/gap:** Interrupted batch wrote literal escape sequences and a trailing comma, dropping 17 PI topics/questions from the merge.
- **Sources:** none — evidence-gap record
- **Nature:** Serialization defect
- **Authority note:** Earlier validated registry state
- **Resolution:** Repaired and re-merged; 248 topics / 406 questions restored.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** No content was invented.

### ISS-0017 — Method vocabulary

- **Conflict/gap:** 22 method labels were proposed but unregistered in BI and PS documents.
- **Sources:** none — evidence-gap record
- **Nature:** Vocabulary governance gap
- **Authority note:** Each label had a distinct object and an existing supporting source
- **Resolution:** Registered as MTH-035..056 with definitions, aliases and sources; vocabulary v1.1.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** Taxonomy remains v1.0.

### ISS-0018 — SRC-PS0007

- **Conflict/gap:** Source URL pointed to an unrelated 2019 MDPI article.
- **Sources:** SRC-PS0007
- **Nature:** Bibliographic mis-link
- **Authority note:** Institutional bibliography and corroborating claims
- **Resolution:** URL corrected and verification status set to VERIFIED_BIBLIOGRAPHIC_RECORD.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** Full text not retrieved; claims corroborated by SRC-PS0046/0043.

### ISS-0019 — Faculty mapping

- **Conflict/gap:** 124 OCCASIONAL and 84 INFERRED links rest on declared or weak evidence.
- **Sources:** none — evidence-gap record
- **Nature:** Evidence-strength limitation, not a contradiction
- **Authority note:** Publication-backed evidence preferred
- **Resolution:** Retained with explicit tiers; no promotion to PRIMARY.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** Medium
- **Limitation:** Must be displayed with tier labels on the website.

### ISS-0020 — Faculty mapping

- **Conflict/gap:** UT-035, SUT-001, SUT-007, SUT-012 have no publication record in the parent dataset.
- **Sources:** none — evidence-gap record
- **Nature:** Coverage gap in parent evidence
- **Authority note:** Identity records authoritative; absence is not inactivity
- **Resolution:** Classified from declared areas only; NO_PUBLICATION_RECORD recorded.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** Medium
- **Limitation:** No default field assigned.

### ISS-0021 — Source metadata

- **Conflict/gap:** 123 of 219 parent publications carry DOI_NOT_AVAILABLE.
- **Sources:** none — evidence-gap record
- **Nature:** Missing DOI in parent UT/SUT/AUT records
- **Authority note:** Official profile URLs retained as evidence
- **Resolution:** No DOI invented; enrichment only on verified match (none applied).
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** Website must display the sentinel, not a blank.

### ISS-0022 — Vendor-derived claims

- **Conflict/gap:** gPROMS, UOP residue-upgrading and ASU capacity statements are vendor/industry reports.
- **Sources:** SRC-PS0039, SRC-PI0047
- **Nature:** Potential commercial-overstatement risk
- **Authority note:** S6 evidence lower than S1/S4/S5
- **Resolution:** Labelled INDUSTRY_CLAIMED; corroboration sought where available.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** Medium
- **Limitation:** Not treated as independent proof of maturity.

### ISS-0023 — BI 3D-printed stationary phase

- **Conflict/gap:** Earlier preprint-only evidence for mAb purification now has a peer-reviewed journal version; preprint records retained.
- **Sources:** CLM-BI00056, CLM-BI00166
- **Nature:** Provenance layering, not a contradiction
- **Authority note:** S1 peer-reviewed version preferred
- **Resolution:** Both records retained; earlier caveat preserved for audit.
- **Status:** RESOLVED_WITH_PROVENANCE · **Confidence:** High
- **Limitation:** No blanket retraction of old records.

### ISS-0024 — Global trends

- **Conflict/gap:** 22 trend signals are qualitative; no representative bibliometric dataset exists for growth/share claims.
- **Sources:** none — evidence-gap record
- **Nature:** Sampling limitation
- **Authority note:** Curated source registry and 219-publication faculty set are non-representative
- **Resolution:** No growth rates, rankings or shares computed; limitation stored per signal.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** Website must label trends as qualitative syntheses.

### ISS-0025 — Parent profiles

- **Conflict/gap:** All profile file paths in parent metadata point to a stale <project-root>/Desktop location.
- **Sources:** none — evidence-gap record
- **Nature:** Path staleness
- **Authority note:** Faculty ID is authoritative
- **Resolution:** Paths preserved verbatim as source text; no file copied from unverified path.
- **Status:** OPEN_FOR_FUTURE_RESOLUTION · **Confidence:** High
- **Limitation:** Re-resolution by ID/pattern is a later maintenance task.

### ISS-0026 — FLD-EN-09

- **Conflict/gap:** Primary ISO 14040/14044 standard texts and green-solvent performance data were not retrieved.
- **Sources:** none — evidence-gap record
- **Nature:** Accessible-evidence limitation
- **Authority note:** S4 standards explainer and S2 review used for framing only
- **Resolution:** Explicit NO_CITABLE_DATA_FOUND retained; no characterisation factors asserted.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** No invented solvent data.

### ISS-0027 — Phase 2 blacklist scan

- **Conflict/gap:** Inherited text 'no supervision capacity claimed' triggered a personalization blacklist flag.
- **Sources:** none — evidence-gap record
- **Nature:** Negation false positive
- **Authority note:** Blacklist must detect affirmative claims only
- **Resolution:** Scanner made negation-aware; provenance text preserved.
- **Status:** RESOLVED · **Confidence:** High
- **Limitation:** No personalization data present.

### ISS-0028 — FLD-RE-05

- **Conflict/gap:** Microscale Nusselt/Sherwood coefficients, two-phase regime maps and named commercial plant capacities unavailable.
- **Sources:** none — evidence-gap record
- **Nature:** Quantitative evidence gap
- **Authority note:** S1/S2 reviews used for qualitative transport metrics only
- **Resolution:** Field remains PARTIAL; values not invented.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** Simulation/review figures labelled as such.

### ISS-0029 — FLD-SE-07

- **Conflict/gap:** No post-2014 sources for centrifugation, cyclones or evaporation; no full-scale plant dataset.
- **Sources:** none — evidence-gap record
- **Nature:** Recent-literature and plant-data gap
- **Authority note:** Post-2014 cross-flow sources added; others absent
- **Resolution:** Field remains PARTIAL.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** Coverage fact only.

### ISS-0030 — FLD-BI-07

- **Conflict/gap:** No dedicated nutraceutical formulation/stability data and no verified D/z/F0 values for a named product.
- **Sources:** none — evidence-gap record
- **Nature:** Subfield and quantitative gap
- **Authority note:** Food-safety and preservation guidance used for scope only
- **Resolution:** Field remains PARTIAL; D/z/F0 retained as notation, not values.
- **Status:** ACCEPTED_EXCEPTION · **Confidence:** High
- **Limitation:** No invented thermal-process numbers.
