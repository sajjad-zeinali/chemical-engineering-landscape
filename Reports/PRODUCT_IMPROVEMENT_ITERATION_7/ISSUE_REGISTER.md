# Issue Register — Product Improvement Iteration 7

**Project:** Chemical Engineering Research Landscape
**Authoritative release:** `CONTENT-RELEASE-1.2` (immutable, left unchanged)
**Successor release:** `CONTENT-RELEASE-1.3`
**Review date:** 2026-12-16

This register resolves every item from the Iteration 6 issue register (IS-001…IS-008). Each issue is classified as **Corrected**, **Partially corrected**, **Unresolved**, **Intentionally accepted**, or **Not required**.

---

## Severity key

| Severity | Definition |
|----------|------------|
| Critical | Scientific error or evidence misrepresentation that could mislead readers |
| High | Broken functionality or significant content defect affecting multiple pages |
| Moderate | Content or usability defect affecting specific pages or sections |
| Low | Minor issue or documented limitation |
| Info | Observation, no action required |

## Resolution key

| Resolution | Definition |
|------------|------------|
| Corrected | Issue resolved with an implemented, verified fix |
| Partially corrected | Issue improved but a residual limitation remains |
| Unresolved | Issue not resolved; blocker documented |
| Intentionally accepted | Issue reviewed; no action warranted (trade-off or not a defect) |
| Not required | Issue investigated; no defect found or description inaccurate |

---

## Issues from Iteration 6

### IS-001 — Broken LaTeX in FLD-EN-07 (lines 51–52)

**Severity:** Moderate
**Resolution:** **Corrected**
**Description:** Newline inside `$$…$$` in the Advanced Oxidation section caused the math parser to merge blocks into a giant KaTeX error box that hid most of the page.
**Fix:** Website-level rehype plugin `Site/src/plugins/normalize-math.mjs` (registered before `rehype-katex` in `astro.config.mjs`) splits garbled math elements, recovers each equation as a KaTeX span, and formats recovered prose as real HTML. No source files modified.
**Verification:** Build = 2,960 pages, 0 errors. Whole-site scan: 0 `katex-error` spans (was 1 on FLD-EN-07, hiding ~11,271 chars). Equation renders as KaTeX MathML.

### IS-002 — Broken LaTeX in FLD-EN-08 (lines 53–54)

**Severity:** Moderate
**Resolution:** **Corrected**
**Description:** Same root cause as IS-001 in the bioleaching section.
**Fix:** Same `normalize-math.mjs` plugin.
**Verification:** Build = 2,960 pages, 0 errors. Whole-site scan: 0 `katex-error` spans (was 1 on FLD-EN-08, hiding ~8,610 chars). Equation renders as KaTeX MathML.

### IS-003 — 42 unresolved topic→source reference edges

**Severity:** Moderate
**Resolution:** **Corrected**
**Description:** The register's description was inaccurate: `relations.jsonl` contains no topic→source edges. The real structure is `topics[].source_ids` / `questions[].source_ids`. A full scan found **21 dangling references** to **six non-existent source IDs** (SRC-BI0010, SRC-BI0040, SRC-MA0001, SRC-MA0034, SRC-PI0067, SRC-RE0020): 9 in topics, 12 in questions. These IDs appear nowhere else (no claims, field pages, or crosswalk).
**Fix:** Successor release `CONTENT-RELEASE-1.3` removed all 21 dangling references (correction `CORR-0021` in `CORRECTION_HISTORY.jsonl`). No source records fabricated (no evidence to reinstate). `CONTENT-RELEASE-1.2` left immutable. Site rebuilt tracking 1.3.
**Verification:** Post-fix integrity scan: 0 dangling topic→source references, 0 dangling question→source references, 0 dangling relation endpoints (complete entity set). No topic page references a removed source ID.

### IS-004 — Subfield pages lack dedicated prose

**Severity:** Moderate
**Resolution:** **Intentionally accepted**
**Description:** All 301 subfield pages show only parent-field context (topics, faculty, publications explicitly labelled field-level). No subfield-specific narrative document exists.
**Resolution rationale:** Generating subfield-specific prose would require fabricating content with no evidence, which violates the provenance policy. Subfields remain navigable via their parent field and carry field-level context explicitly labelled as such.
**Next required action:** Future release may add evidence-backed subfield content if sources are retrieved.

### IS-005 — Search requires JavaScript

**Severity:** Low
**Resolution:** **Intentionally accepted**
**Description:** Search runs entirely client-side; visitors with JavaScript disabled cannot use search, though all content remains reachable through static navigation.
**Resolution rationale:** All content remains reachable without search. Adding server-side search or a `<noscript>` fallback is optional and not required to satisfy a demonstrated user problem for the primary audience.

### IS-006 — No dedicated screen-reader testing

**Severity:** Low
**Resolution:** **Intentionally accepted**
**Description:** No NVDA/JAWS/VoiceOver available; automated axe rules and keyboard traversal tested but no WCAG conformance claim.
**Resolution rationale:** Requires an external testing environment not available. Skip-to-content, aria-labels, aria-current, and polite live regions are present. Documented limitation.

### IS-007 — Institutions and Trends only in footer navigation

**Severity:** Low
**Resolution:** **Intentionally accepted**
**Description:** Institutions and Trends are in the footer, not primary navigation — a deliberate trade-off to limit primary-navigation choice overload.
**Resolution rationale:** Reassessed: primary navigation already covers fields, evidence, people, and search; Institutions/Trends are one click away in the footer on every page and reachable via Explore. No demonstrated user problem warrants adding a "More" disclosure.

### IS-008 — Methods and technologies lack definitions

**Severity:** Low
**Resolution:** **Intentionally accepted (documented gap)**
**Description:** All 56 methods, 14 technologies, 10 processes, and 9 applications lack definitions ("(no definition recorded)").
**Resolution rationale:** No source-backed definitions are available to add without fabrication. Documented as an enrichment gap for a future release; not a defect in the current data.

---

## Previously identified issues — verified as fixed (from Iteration 6 register)

| Issue | Status | Verification |
|-------|--------|--------------|
| FLD-EN-06 equation error (`ΔP = μu(Rm+Rc)/A`) | Fixed | Direct inspection: `ΔP = μ u (R_m + R_c)` — correct |
| FLD-MA-02 textual corruption | Fixed | Direct inspection: text clean |
| FLD-PS-03 broken LaTeX delimiters | Fixed | Direct inspection: `\bigl\|…\bigr\|` — correct |
| FLD-BI-05 lost time qualifier | Fixed | Direct inspection: "at the time of publication" restored |
| TRD-0009 off-topic sources | Fixed | Sources replaced (CrossRef-verified) |

---

## New issues identified in Iteration 7

None. No new scientific errors or content defects were identified in the 13 field pages reviewed. The two defects found (math rendering, dangling source references) were pre-existing Iteration 6 items.

---

## Summary of resolutions

| Issue | Resolution |
|-------|------------|
| IS-001 | Corrected |
| IS-002 | Corrected |
| IS-003 | Corrected (via CONTENT-RELEASE-1.3) |
| IS-004 | Intentionally accepted |
| IS-005 | Intentionally accepted |
| IS-006 | Intentionally accepted |
| IS-007 | Intentionally accepted |
| IS-008 | Intentionally accepted (documented gap) |
