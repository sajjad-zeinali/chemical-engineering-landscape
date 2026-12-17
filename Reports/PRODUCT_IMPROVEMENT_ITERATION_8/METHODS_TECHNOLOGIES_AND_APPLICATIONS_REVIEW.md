# Methods, Technologies and Applications Review — Iteration 8

## Methods vs topics vs technologies

The method/topic/technology distinction is maintained with unusual discipline across all 54
pages: methods tables state what each method investigates and its principal limitation; topics
are objects of study; equipment is treated as technology, not as a research topic. Recurring
correct handling includes TF-04 ("DFT is a method used to study surface chemistry, which is
the topic"), SE-04 (IAST as screen vs breakthrough as evidence), and PS-07 (PCA/PLS/SHAP as
methods, digital-twin platform as technology).

**Vocabulary completeness is the weak point, and the pages know it.** The controlled vocabulary
(`config/vocabularies.json` v1.1) contains 56 methods and 14 technologies. Several methods
discussed as central in EM-domain pages have no vocabulary entry — molecular dynamics,
Monte Carlo/GCMC, DFT, COSMO-RS/SAFT (EM-02 §D reports this gap explicitly and invents no IDs),
microscopy and soft lithography (EM-03), mechanical/electrical characterisation and FEA
(EM-04), Bayesian optimisation (EM-06). This is the documented IS-008 limitation class extended
to missing entries, not only missing definitions. No page fabricates an ID: verified across all
67 documents, every MTH/TEC/PRC/APP identifier actually cited exists in the vocabulary
(0 missing), and every TOP/QST identifier cited exists in the canonical taxonomy (0 missing).

**Definitions:** all 56 methods, 14 technologies, 10 processes and 9 applications still lack
formal definitions in the vocabulary (IS-008, carried from Iterations 6–7). The website handles
this honestly — method/technology pages state "No formal definition is recorded…" and field
pages append "(no definition recorded)" where applicable. The individual field documents
compensate by explaining each method's role and limitation in their own §D tables, which is
where a student actually learns what the method does. Verdict: presentation honest, vocabulary
incomplete (documented, not corrected — supplying definitions without retrieved sources would
repeat the fabrication risk the project has consistently avoided).

## Industrial applications and maturity claims

Every field page's §F separates established commercial, pilot/demonstration, and laboratory
claims, and this review found **no maturity inflation**:

- Vendor/platform claims are labelled `INDUSTRY_CLAIMED` at the sentence level (SE-09 ASU
  figures, PI-06 UOP processes, PS-02 equation-oriented platform, PS-05 gFLARE) and, where
  possible, independently corroborated or explicitly left uncorroborated.
- Simulation/TEA outputs are identified as such (SE-09 NGL/helium Aspen studies, SE-04 Svante
  FEED costs $146→124/t, PS-01 debottlenecking studies without extracted capacity figures).
- Laboratory breakthrough/panel results carry their scale (MA-08/EM-03/SE-04 purities and
  platform percentages; EM-03's platform percentages explicitly flagged "not market shares").
- Quantitative industrial figures that are asserted are either agency statistics with dates
  (IRENA, IEA, EPA) or named pilot measurements (TCM MEA 3.67 GJ/t at stated capture range),
  each preserved with its scope. The one cross-page tension (SE-05 SWRO ~1.8 kWh/m³ modern-best
  vs EN-07's 2.5–4.0 kWh/m³ membrane-step range) reflects different boundaries/vintages and
  both are qualified in place — recorded as a boundary note, not corrected.
- Economic/environmental comparisons are consistently hedged: regeneration-duty spreads
  preserved rather than averaged (SE-02 supplier range 2.2–3.6 GJ/t CO₂), GDP-attribution
  disagreement preserved (RE-02/RE-07), IEA capacity disagreement preserved (EN-05).

## Research directions

Open questions are field-specific and falsifiable (e.g., SE-08 static-mixer pressure-drop
proxy, PI-07 cushion-gas strategy, EM-06 batch Bayesian optimisation under safety constraints),
not generic placeholders. Speculative directions are labelled as speculation/interpretation in
every case found (RE-02 digital-twin coupling, PS-02 automated twins, EM-05 closed-loop
coupling). Interdisciplinary connections are drawn through the cross-reference tables with
stated bases, and the taxonomy's object-of-study rule (application ≠ field home) is respected
in both directions (e.g., EN-05 vs SE-02/04/05; EM-01 vs PS-07).

**Verdict:** methods/technologies/applications presentation is scientifically honest and
pedagogically effective; the remaining gaps are vocabulary completeness (IS-008 family),
recorded above and in REMAINING_LIMITATIONS.md.
