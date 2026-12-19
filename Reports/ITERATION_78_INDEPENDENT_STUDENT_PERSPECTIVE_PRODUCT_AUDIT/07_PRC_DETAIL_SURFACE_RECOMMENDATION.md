# 07 — PRC detail-surface recommendation (Decision A)

## Recommendation

**Implement a dedicated process surface — as a single anchored index page
mirroring `/applications/`, plus PRC linkification and search records —
in the next iteration. Do not build ten standalone detail pages yet.**

This is a *lightweight dedicated surface*, chosen over both alternatives
below on observed evidence. Owner approval of this scope (index + anchors,
not detail pages) is requested as part of the decision; the audit does not
implement it.

## What students currently lose (observed)

1. **The definitions themselves.** I76 enriched all 10 PRC records
   (40–54-word definitions stating denotation, engineering purpose, home
   field, and key distinctions, with mined `source_ids` — PRC-006 excepted:
   definition present, `source_ids` absent in vocab). Recomputation across
   the built site: **0 of 10 definitions render on any page**
   (`evidence/prc_coverage.csv`). The I76 texts exist only in
   `Site/src/data/vocab.json` payloads that no student page displays.
2. **The distinctions I76 wrote.** PRC-003's definition carries the
   SE-01-science vs PI-05-refinery-application distinction; PRC-004's
   refuses EN-05's loose parenthetical; PRC-009 separates SE-06 home from
   BI-03/07 formulation use. None of this is reachable. A student meets
   `PRC-004` on EN-05 §E as code text followed by the confusing
   parenthetical (F10) — the canonical correction exists but is invisible.
3. **Followability of IDs.** PRC IDs occur on 29 built pages — 24 field
   pages plus /applications/ (PRC-006 inside APP-005's definition);
   PRC-003 alone appears on 5 pages, PRC-005 on 1. The ID linkifier covers
   FLD/TOP/QST/SUB/MTH/TEC/SRC/CLM — PRC is the only family left unlinked,
   so the ID is a dead end by construction.
4. **Searchability.** The search manifest has 14 types including
   `application` but no `process`. Reproduced: query `PRC-003` → 1 result
   (guide C-7); query `steam reforming` → 14 results (claims, publications,
   topics, subfields) with no process record and no definition snippet.
   A student who copies an ID from a field table — the behaviour the rest
   of the site trains — is punished for it here.
5. **Cross-field identity.** Processes are precisely the objects shared
   across fields (distillation: SE-01/PI-03/PI-05/PS-06/TF-02 mentions;
   hydrocracking: PI-03/05/06/TF-01; injection moulding: MA-01/02/RE-06).
   Without a canonical home, each field page re-contextualises the name
   locally and the student must do the joining work the taxonomy exists to
   do. Relations register counterparties are sparse (e.g. PRC-001↔PI-08
   only; PRC-006 none) — field-doc §E mentions carry much of the linkage,
   which is exactly why a curated index card (definition-stated home field)
   adds value beyond the raw relation table.

## Do existing surfaces already provide an adequate alternative? No.

- **Applications page** proves the pattern and its absence for processes is
  conspicuous: 9/9 APP definitions render with serving fields and
  related-content search. A student reasonably asks why distillation —
  arguably more central to ChE than any APP — has less support than
  "soil remediation".
- **Field pages** describe processes in §E prose, but (a) unevenly (PRC-005
  appears on one page only; PRC-006's home EN-07 §E vs BI-01 cross-link
  must be triangulated), (b) without the I76 distinctions, and (c) with no
  single place to compare PRC-004 (swing) vs PRC-003 (distillation) vs
  PRC-005 (RO) as *separation processes* — a Task-4/T5 need.
- **Search** returns claims/publications mentioning the process name, which
  answers "who wrote about steam reforming" but not "what is steam
  reforming in this collection" (Task 3).
- **Methodology** defines method/technology/application but never defines
  *process* as a record kind — students cannot even learn the category.

## Options considered

| Option | Student benefit | Cost / risk | Verdict |
|---|---|---|---|
| **A. Retain current design** (payloads only) | None observed; dead IDs remain | Zero build cost; permanent F02 | Rejected — leaves I76 work invisible |
| **B. Integrate into existing surfaces only** (inline definition snippets at each field-doc mention) | Fixes dead ends locally | Mention sites are frozen field-doc prose (release amendment per wording change); same process defined 5× with drift risk; still no search identity or cross-field comparison | Rejected as sole fix; linkification (below) achieves the followability without touching prose |
| **C. Dedicated lightweight index** (recommended) | Canonical definition once per process; jump-to-anchor from every mention; searchable; comparable side-by-side | One new index route + builder/plugin deltas; data already complete | **Recommended** |
| **D. Ten detail pages** (`/processes/PRC-001/`…) | Room for future relations (fields, topics, claims per process) | Today most cards would duplicate the index card + field §E; 10 routes to maintain for ~14 recorded relations; evidence for per-process questions/sources does not exist as registered relations (would need derivation labelling everywhere) | Deferred — justified only if/when per-process relations are governed into existence |

## Minimum useful content and interaction model (Option C)

Mirror `/applications/` (proven pattern, same builder family):

1. **Route:** `/processes/` index. Lede defining *process* vs method/
   technology/application (linking /methodology/ definitions — which should
   gain the missing process definition, F09-adjacent wording fix), stating
   "10 registered industrial processes; definitions synthesised from field
   documents (I76); a process record is not a field, method, or claim".
2. **Cards** (anchored `#PRC-001`…, sorted by name with ID visible):
   name + ID chip; definition (exists verbatim); "Home field" as stated in
   the definition (SE-01 for PRC-003, EN-07 for PRC-006, MA-02 for
   PRC-010…); "Also appears in" fields from the relations register **plus**
   field-doc §E mentions, labelled by basis (registered relation vs
   document mention — the site's existing honesty pattern); source links
   from `source_ids` (PRC-006: none recorded — card must say sources are
   reached via FLD-EN-07's §E claims, not invent any); "Search related
   content →" (the APP-card pattern).
3. **Linkification:** extend `linkify-ids.mjs` VALID/ROUTES with PRC
   (from `vocab.json` processes) → `../../processes/#PRC-00X` relative to
   field pages (and correct depth elsewhere). This alone converts 29 dead
   mentions into navigation.
4. **Search:** add `process` records to the search index (title = name,
   text = definition + home field, href = `/processes/#PRC-00X`, type
   label "Industrial process"), mirroring the existing `application`
   indexing in the builder. Acceptance: `PRC-003` and `steam reforming`
   land on the definition card.
5. **Field related-rail (optional, same iteration only if trivial):** none
   required — linked §E mentions + index suffice for v1.

Explicit non-goals: no new relations, sources, or definitions written;
no changes to EN-05 §E wording (F10 stays a governed content fix);
PRC-006's missing `source_ids` stays visibly missing.

## Does the benefit justify the complexity? Yes — narrowly, and only in Option C form.

Benefit is concrete (10 definitions × 29 page occurrences × search dead-end,
Tasks 3/5), data is complete, the APP pattern de-risks design, and the
change surface is one page + plugin entry + builder indexing block.
Complexity risk is low *because* Option D is rejected: no new relation
semantics are invented. If a future governed pass registers per-process
topics/questions/claims, Option D can be revisited with real content.

**Severity if deferred:** F02 remains P2 — noticeable to any student who
follows a PRC ID, but field prose prevents misinformation. It should not
block the code-cleanup phase provided the cleanup scope either includes
this surface or explicitly preserves the vocab/builder/plugin seams it
needs (§11 sequencing).
