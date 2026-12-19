# 07 — Website integration and consistency results

## Rendering path (existing structure, no new surfaces)
Method pages (`methods/[id].astro`): definition lede ← new vocabulary definitions (scope-phrase fallback no longer triggers for any of the 19; verified `scopePhraseLede: False` in dist for all sampled). Panels: promoted edu entry → single panel (unchanged); fragment/none → fragment panel (unchanged text, draft badge) **plus** new "Vocabulary explanation" panel (operating principle / purpose / applications / limitations / prerequisites). Technologies page guard aligned identically (no TEC fragments exist; behaviour unchanged for TECs with promoted entries).

## Discoverability gains without new features
- **Term glosses 51 → 70:** builder gloss derivation (≥15-word definitions) now publishes glosses for all 19; gloss validator re-audited per its documented procedure (EXPECTED_IDS all MTH-001..056 + TEC-001..014, EXCLUDED empty, fingerprint regenerated `32a9234c…`). Glosses appear wherever terms are linked (field docs, guides) — e.g. FBA/¹³C-MFA/HACCP/MPC now gloss inline.
- **Method index/field guides** automatically pick up new definitions via payloads (short-phrase truncation unchanged by design).
- **Search shards** carry educational text (educational-layer validator confirms shard checks pass).

## Consistency
- Fragment texts vs new vocab texts: synthesised from fragments, no contradictions (spot-checked 035/041/042/047/049/050/053/055 full texts). Fragment *intuitive* layer + vocab *technical* layer are complementary by panel design; purpose overlap is one line each.
- Field §D rows unchanged and consistent with new definitions (051's §D limitation cell remains a limitation *cell* — correct there; definition no longer copies it).
- Guides untouched; C-1/C-2/C-3 references to MTH-001/005/008/009/010/017 unaffected.
- Dist verification (13 completed-methods sampled + controls): fragment+vocab panels where expected; MTH-004 promoted shows no vocab panel; MTH-001 vocab panel intact.
- Recognised artefact: local static-serve screenshots are unstyled (subpath CSS not resolved under root serving, as in I73); DOM/a11y/mobile-viewport structure verified via Playwright (MTH-053 desktop, MTH-038 mobile 390px).
