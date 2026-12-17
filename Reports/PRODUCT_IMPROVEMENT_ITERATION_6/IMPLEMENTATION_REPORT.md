# Implementation Report — Product Improvement Iteration 6

**Project:** Chemical Engineering Research Landscape
**Audit date:** 2026-12-16
**Authoritative release:** `Data/Releases/CONTENT-RELEASE-1.2` (frozen, immutable — not modified)

---

## 1. Changes implemented

### Change C-001: LaTeX math normalization plugin (website-level fix for IS-001/IS-002)

**Problem:** Two field documents in the frozen release contain newlines inside `$$…$$` display math delimiters:
- `FLD-EN-07.md` lines 51–52 (H₂O₂/persulfate radical equations in Advanced Oxidation)
- `FLD-EN-08.md` lines 53–54 (iron oxidation equation in Bioleaching)

These can cause KaTeX to fail to render the equations, exposing raw LaTeX source.

**Fix:** Added a rehype plugin (`Site/src/plugins/normalize-math.mjs`) that runs before `rehypeKatex` and collapses internal newlines inside math elements to single spaces. The plugin:
- Operates only on presentation whitespace — never changes scientific content, variable names, or equation structure
- Never modifies source Markdown files (they remain identical to CONTENT-RELEASE-1.2)
- Runs before `rehypeKatex` in the rehype pipeline

**Files changed:**
- Created: `Site/src/plugins/normalize-math.mjs`
- Modified: `Site/astro.config.mjs` — added `normalizeMath` to `rehypePlugins` before `rehypeKatex`

**Build verification:** `cmd /c npm.cmd run build` completes successfully — 2,960 static pages, 0 errors.

**Note:** If the plugin does not fully resolve rendering (due to how the markdown pipeline splits multi-line math across nodes), the issue remains documented as IS-001/IS-002 and requires either further pipeline investigation or a future content release.

---

## 2. Changes NOT made (by design)

| Issue | Reason |
|-------|--------|
| IS-003: 42 unresolved topic→source reference edges | Requires frozen release modification; prohibited. Will be resolved in a future documented content release. |
| IS-004: Subfield pages lack dedicated prose | Data design limitation; no fabricated content will be generated. Documented in release. |
| IS-005: Search requires JavaScript | Static site design; all content reachable through static navigation. |
| IS-006: No screen-reader testing | No testing environment available. Requires external accessibility audit. |
| IS-007: Institutions/Trends only in footer | Deliberate UX trade-off to reduce choice overload. |
| IS-008: Methods/technologies lack definitions | Data enrichment, not a defect; recommended for future release. |

---

## 3. Previously fixed issues (verified, no action needed)

| Issue | Previous fix | Verification |
|-------|-------------|--------------|
| FLD-EN-06 equation error | CONTENT-RELEASE-1.2 correction | Direct inspection: equation is correct |
| FLD-MA-02 textual corruption | CONTENT-RELEASE-1.2 correction | Direct inspection: text is clean |
| FLD-PS-03 broken LaTeX delimiters | CONTENT-RELEASE-1.2 correction | Direct inspection: delimiters correct |
| FLD-BI-05 lost time qualifier | CONTENT-RELEASE-1.2 correction | Direct inspection: "at the time of publication" restored |
| TRD-0009 off-topic sources | CONTENT-RELEASE-1.2 correction | Sources replaced with SRC-PS0055/SRC-PS0056 |

---

## 4. No changes to protected content

- `Data/Releases/CONTENT-RELEASE-1.2/` — NOT modified (frozen, immutable)
- `Data/Releases/CONTENT-RELEASE-1.1/` — NOT modified
- Parent project (`D:\ChE_MSc_Selection`) — NOT modified, not accessed for credentials
- No `.env`, `.env.local`, credential, or secret files opened
- No deployment, publication, or push to GitHub performed

---

## 5. Build verification

| Check | Result |
|-------|--------|
| `astro build` | Completed successfully |
| Pages built | 2,960 |
| Build errors | 0 |
| TypeScript check | Not run separately (build includes type generation) |
