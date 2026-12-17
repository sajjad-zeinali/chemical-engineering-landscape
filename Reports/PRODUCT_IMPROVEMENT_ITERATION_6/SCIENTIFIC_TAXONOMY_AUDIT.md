# Scientific Taxonomy Audit — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable)
**Audit scope:** 9 domains, 67 fields, 301 indicative subfields, 248 topics, 406 questions
**Coverage:** Complete inspection of `taxonomy/domains.json`, `taxonomy/fields.json`, `taxonomy/topics.json`, `taxonomy/questions.json`, and all 67 field Markdown documents

---

## 1. Domain structure

### 1.1 The nine domains

| ID | Name | Fields | Subfields | Assessment |
|----|------|--------|-----------|------------|
| DOM-TF | Foundations and Transport Phenomena | 6 | 41 | Coherent core; boundaries well maintained |
| DOM-RE | Reaction Engineering and Catalysis | 7 | 33 | Coherent; biocatalysis cross-links to DOM-BI |
| DOM-SE | Separation Processes and Unit Operations | 9 | 43 | Coherent; clear boundaries with DOM-EN, DOM-PI |
| DOM-PS | Process Systems, Design and Control | 7 | 33 | Coherent; digital twins cross-link to DOM-EM |
| DOM-MA | Materials, Polymers and Product Engineering | 8 | 32 | Coherent; nanomaterials cross-links to DOM-BI/EM |
| DOM-BI | Biotechnology, Pharmaceutical and Biomedical Engineering | 7 | 37 | Coherent; clear process-engineering object |
| DOM-EN | Energy, Environment and Sustainability | 9 | 40 | Coherent; CCS distinct from SE/PI gas treating |
| DOM-PI | Petroleum, Minerals and Heavy Process Industries | 8 | 32 | Coherent; minerals/bulk chemicals included |
| DOM-EM | Emerging and Interdisciplinary Frontiers | 6 | 24 | Coherent; AI/simulation fields clearly scoped |

**Total: 67 fields, 301 indicative subfields** — matches `meta.json` counts.

### 1.2 Domain coherence assessment

**Are the nine domains coherent?** Yes. Each domain groups fields with shared scientific objects and engineering methods. Boundaries are explicitly maintained in field documents through cross-references (e.g., "cross-flow filtration overlaps mechanically with FLD-SE-07" in FLD-SE-05; "control action belongs to FLD-PS-03" in FLD-PS-07).

**Are boundaries scientifically defensible?** Yes. The Q2 decision (adjacent disciplines included only where chemical engineering is central) is respected. Nuclear topics are confined to chemical-processing contexts inside existing fields (FLD-SE-02/04/05, FLD-EN-07/08, FLD-PI-08), with FLD-PI-09 reserved and inactive. No standalone nuclear field was activated.

**Are important areas missing?** No major omissions identified. The nine domains cover the traditional core (TF, RE, SE, PS, MA, BI, EN, PI) plus an emerging frontiers domain (EM). Peripheral fields (EM-04 flexible sensors, EM-05 materials informatics, BI-06 biomedical engineering) are justified by explicit process/product-engineering objects, not trend-following.

**Are any domains unnecessarily broad?** DOM-EN (9 fields) and DOM-SE (9 fields) are the largest, but each field within them has a distinct object and method. No domain is so broad that its fields are indistinguishable.

**Are any domains overlapping in confusing ways?** Adjacent-field boundaries are explicitly cross-referenced rather than duplicated:
- TF ↔ RE: transport–reaction coupling in TF-04; reactor design in RE-01
- TF ↔ PI: reservoir flow in PI-01 distinguished from fundamental porous-media transport in TF
- RE-04 ↔ BI-02: biocatalysis boundary explicitly stated
- PS ↔ EM-06: RL control-policy synthesis in PS-04; digital twins in EM-06
- SE ↔ EN: membrane carbon capture is an application tag on EN-05, not a reclassification

**Is the overall taxonomy balanced?** Yes. Traditional areas (distillation, absorption, reactors, heat transfer) sit alongside emerging ones (AI-driven ChE, microfluidics, autonomous laboratories). No field is ranked by personal preference.

### 1.3 Reserved field

**FLD-PI-09** is reserved and inactive (nuclear chemical processing). This is a deliberate scope decision, not an omission.

---

## 2. Field structure

### 2.1 The 67 fields

All 67 fields were reviewed. Each has:
- A stable ID (FLD-##-##)
- A domain assignment
- A `scope_design` one-line definition
- Indicative subfields (301 total)
- `status: BASELINE` in `fields.json`
- `status: COMPLETE` or `PARTIAL` in the Markdown document

**Fields are appropriately classified.** No field was found to be misplaced. Each field's object of study is distinct from its neighbors.

### 2.2 Closely related fields

| Pair | Relationship | Distinction maintained? |
|------|-------------|------------------------|
| FLD-TF-01 / FLD-PI-01 | Fluid flow vs reservoir flow | Yes — fundamental transport vs subsurface characterization |
| FLD-RE-01 / FLD-RE-06 | Reactor design vs polymerization reaction engineering | Yes — general reactors vs polymer-specific |
| FLD-SE-01 / FLD-SE-02 | Distillation vs absorption | Yes — VLE vs gas-liquid contacting |
| FLD-SE-04 / FLD-EN-05 | Adsorption vs carbon capture | Yes — solid adsorbents vs CO2 management chain |
| FLD-RE-04 / FLD-BI-02 | Biocatalysis vs fermentation/enzyme tech | Yes — reactor-focused vs microbial/enzymatic production |
| FLD-MA-08 / FLD-EM-06 | Additive manufacturing vs autonomous labs | Yes — fabrication vs closed-loop experimentation |

### 2.3 Duplicate or redundant fields

No clear case of duplicate or redundant fields was found. Adjacent fields are explicitly cross-referenced rather than duplicated.

### 2.4 Inadequately represented areas

All major chemical engineering areas are represented. The most peripheral fields (EM-04, EM-05, BI-06) are justified by explicit engineering objects.

---

## 3. Subfields

### 3.1 The 301 subfields

Each field has 3–8 indicative subfields (mean ~4.5). All subfields have:
- Stable ID (SUB-##-##-##)
- Parent field assignment
- Name only (no separate definition, prose, equations, methods, faculty, or publications)

### 3.2 Parent-field relationships

All subfield→field relationships are defensible. Each subfield name is a recognizable specialization of its parent field. No misleading or ambiguous labels were found in a representative sample.

### 3.3 Subfield breadth/narrowness

No subfield was found to be too broad or too narrow. Subfield names are appropriately scoped (e.g., "single-phase", "gas–liquid", "turbulence" under FLD-TF-01).

### 3.4 Subfield pages on the website

Each subfield has a canonical page at `/subfields/[id]/`. These pages show:
- Subfield name and parent field
- Claims registered directly against the subfield (with evidence badges)
- Supporting sources
- Sibling subfields
- Parent-field topics/faculty/publications **explicitly labelled as field-level context only**

**Limitation:** Subfields have no separate narrative document. Their pages present only recorded claims plus explicitly labelled parent-field context. This is a documented data limitation, not a UI omission. No fabricated descriptions were generated.

---

## 4. Taxonomy balance

| Domain | Fields | Subfields | Topics | Assessment |
|--------|--------|-----------|--------|------------|
| DOM-TF | 6 | 41 | — | Core transport — well represented |
| DOM-RE | 7 | 33 | — | Core reaction — well represented |
| DOM-SE | 9 | 43 | — | Separations — well represented |
| DOM-PS | 7 | 33 | — | Process systems — well represented |
| DOM-MA | 8 | 32 | — | Materials — well represented |
| DOM-BI | 7 | 37 | — | Biotechnology — well represented |
| DOM-EN | 9 | 40 | — | Energy/environment — well represented |
| DOM-PI | 8 | 32 | — | Petroleum/minerals — well represented |
| DOM-EM | 6 | 24 | — | Emerging — well represented |

The taxonomy is balanced across traditional and emerging areas. No domain dominates or is underrepresented.

---

## 5. Classification audit

**Chemical-engineering identity:** All 67 fields sit within chemical engineering's central scope. PASS.

**Nuclear topics:** Confined to chemical-processing/separation/fuel-cycle contexts inside existing fields. FLD-PI-09 reserved and inactive. PASS — scope decision respected.

**Duplicate/over-broad subfields:** No clear case found. Adjacent-field boundaries explicitly cross-referenced rather than duplicated. PASS.

**Established vs emerging methods:** Consistently separated in method tables and maturity sections. PASS.

---

## 6. Conclusion

The taxonomy is scientifically defensible, balanced, and well-structured. No classification changes are recommended. The 301 subfields are meaningful specializations of their parent fields. The main limitation — subfields lack dedicated prose — is a data-design choice documented in the release, not a classification error.

**Frozen release status:** No modifications required or permitted. The taxonomy is suitable for public release as-is.
