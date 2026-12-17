# Issue Register — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Audit date:** 2026-12-16
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable)

## Issue severity key

| Severity | Definition |
|----------|------------|
| **Critical** | Scientific error or evidence misrepresentation that could mislead readers |
| **High** | Broken functionality or significant content defect affecting multiple pages |
| **Moderate** | Content or usability defect affecting specific pages or sections |
| **Low** | Minor issue or documented limitation |
| **Info** | Observation, no action required |

## Confidence key

| Confidence | Definition |
|------------|------------|
| **High** | Verified by direct inspection of files/data |
| **Medium** | Verified by automated check or representative sampling |
| **Low** | Inferred from documentation or prior reports |

---

## Issues found in this audit

### IS-001: Broken LaTeX in FLD-EN-07 (lines 51–52)

**Severity:** Moderate
**Confidence:** High
**Location:** `Data/Releases/CONTENT-RELEASE-1.2/fields/FLD-EN-07.md`, lines 51–52
**Description:** Newline inside `$$…$$` display math delimiters in the Advanced Oxidation section. KaTeX may fail to render the hydrogen peroxide and persulfate radical equations.
**Evidence:** Direct file inspection. Lines read:
```
$$\mathrm{H_2O_2 + h\nu \rightarrow 2\,\cdot OH},\qquad
\mathrm{S_2O_8^{2-} + e^-_{aq}/heat/UV \rightarrow SO_4^{\cdot-} + SO_4^{2-}}$$
```
**Can fix at website level:** Yes — add remark plugin to normalize line breaks inside math delimiters.
**Frozen release impact:** No — cannot modify content; website-level rendering fix only.

### IS-002: Broken LaTeX in FLD-EN-08 (lines 53–54)

**Severity:** Moderate
**Confidence:** High
**Location:** `Data/Releases/CONTENT-RELEASE-1.2/fields/FLD-EN-08.md`, lines 53–54
**Description:** Newline inside `$$…$$` display math delimiters in the bioleaching section. KaTeX may fail to render the iron microbe oxidation equation.
**Evidence:** Direct file inspection. Lines read:
```
$$\mathrm{Fe^{2+} \xrightarrow{\text{microbes}} Fe^{3+}},\qquad
\mathrm{M^0 + Fe^{3+} \rightarrow M^{n+} + Fe^{2+}}$$
```
**Can fix at website level:** Yes — same remark plugin as IS-001.
**Frozen release impact:** No — cannot modify content.

### IS-003: 42 unresolved topic→source reference edges

**Severity:** Moderate
**Confidence:** High
**Location:** `Data/Releases/CONTENT-RELEASE-1.2/registry/relations.jsonl` (topic↔source edges skipped during index building)
**Description:** 42 topic→source reference edges cite source IDs not present in `sources.json` (e.g., TOP-BI-06 → SRC-BI0010, TOP-MA-01 → SRC-MA0001). These were skipped during index building; no placeholder source page was invented.
**Evidence:** Iteration 3 Relationship Validation Report; confirmed by inspection of topic source_ids and source registry.
**Can fix at website level:** No — requires a new documented content release to add missing source records or correct the references.
**Frozen release impact:** No — cannot modify content.

### IS-004: Subfield pages lack dedicated prose

**Severity:** Moderate
**Confidence:** High
**Location:** All 301 subfield pages at `/subfields/[id]/`
**Description:** Subfields have no separate narrative document. Pages show only parent-field context (topics, faculty, publications explicitly labelled as field-level context only).
**Evidence:** Direct inspection of subfield page template; 301 subfields confirmed in meta.json.
**Can fix at website level:** No — data limitation; would require dedicated subfield content in a future release.
**Frozen release impact:** No — cannot modify content.

### IS-005: Search requires JavaScript

**Severity:** Low
**Confidence:** High
**Location:** `Site/src/pages/search/index.astro`
**Description:** Search runs entirely in the browser. Visitors with JavaScript disabled cannot use search, though all content remains reachable through static navigation.
**Evidence:** Direct inspection of search page template (client-side script only).
**Can fix at website level:** Yes — add noscript fallback or server-side search. Considered optional.

### IS-006: No dedicated screen-reader testing

**Severity:** Low
**Confidence:** Medium
**Location:** Entire site
**Description:** No NVDA/JAWS/VoiceOver available. Automated axe rules and keyboard traversal were tested, but this is not a WCAG conformance claim.
**Evidence:** Remaining-issues register (Iteration 4/5).
**Can fix at website level:** No — requires external testing environment.

### IS-007: Institutions and Trends only in footer navigation

**Severity:** Low
**Confidence:** High
**Location:** `Site/src/layouts/BaseLayout.astro`
**Description:** Institutions and Trends are in the footer, not the primary navigation. Deliberate trade-off to reduce choice overload.
**Evidence:** Direct inspection of BaseLayout.
**Can fix at website level:** Yes — could add "More" disclosure. Not required.

### IS-008: Methods and technologies lack definitions

**Severity:** Low
**Confidence:** High
**Location:** Methods and technology vocabulary records
**Description:** Some method and technology records show "(no definition recorded)" or "(no description recorded)".
**Evidence:** Evidence Explorer methods/technologies sections.
**Can fix at website level:** No — requires data enrichment in a future release.

---

## Previously identified issues — verified as fixed

| Issue | Previous report | Current status | Verification |
|-------|----------------|----------------|--------------|
| FLD-EN-06 equation error (`ΔP = μu(Rm+Rc)/A`) | Independent Content Audit (Iteration 5) | **FIXED** | Direct inspection: `ΔP = μ u (R_m + R_c)` — correct |
| FLD-MA-02 textual corruption | Independent Content Audit (Iteration 5) | **FIXED** | Direct inspection: text is clean |
| FLD-PS-03 broken LaTeX delimiters | Independent Content Audit (Iteration 5) | **FIXED** | Direct inspection: `\bigl\|…\bigr\|` — correct |
| FLD-BI-05 lost time qualifier ("13 approved liposome therapeutics") | Independent Content Audit (Iteration 5) | **FIXED** | Direct inspection: "at the time of publication" restored |
| TRD-0009 off-topic sources | Independent Content Audit (Iteration 5) | **FIXED** | Sources replaced with SRC-PS0055/SRC-PS0056 (CrossRef-verified) |

---

## Issues intentionally left unresolved

| Issue | Reason |
|-------|--------|
| IS-003 (42 unresolved topic→source edges) | Requires frozen release modification; prohibited. Will be resolved in a future documented content release. |
| IS-004 (subfield pages lack prose) | Data design limitation; no fabricated content will be generated. |
| IS-005 (search requires JavaScript) | Static site design; all content reachable without search. |
| IS-006 (no screen-reader testing) | No testing environment available. |
| IS-008 (methods/technologies lack definitions) | Data enrichment, not a defect; recommended for future release. |

---

## Cross-reference to audit reports

| Issue | Report section |
|-------|---------------|
| IS-001, IS-002 | CONTENT_QUALITY_AUDIT.md (CQ-1, CQ-2) |
| IS-003 | EVIDENCE_AND_PROVENANCE_AUDIT.md (§3.4) |
| IS-004 | SCIENTIFIC_TAXONOMY_AUDIT.md (§3.4) |
| IS-005, IS-007 | UX_AND_ACCESSIBILITY_AUDIT.md (§9) |
| IS-006 | UX_AND_ACCESSIBILITY_AUDIT.md (§3) |
| IS-008 | CONTENT_QUALITY_AUDIT.md (CQ-3) |
