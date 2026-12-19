# Q5 Presentation Decision: IMPLEMENTED for activated mappings only

Four mappings satisfied the activation rule, so the smallest safe
presentation-layer implementation was made (working tree only; no
commit/push/deploy).

## Changed file

`Site/src/pages/questions/[id].astro`:

- Imports builder-exported `Site/src/data/faculty_topics.json`.
- When activated mappings exist for the question's topic, renders a
  distinct section **before** the parent-field section:
  “Researchers recorded for this topic” — faculty name/profile link,
  institution, linked supporting-publication titles (→ publication
  pages), basis line (“N independent supporting publications recorded
  for this topic mapping”), and the standing disclaimer that this is
  topic evidence, not work on the specific question.
- I66 governance panel bullet 2 is now conditional: with an activated
  mapping it points to the level-2 section; without one it states that
  no qualifying topic mapping is recorded for this topic (topic
  mappings exist for only a small number of topics collection-wide).
- Level 3 (parent-field context), level 4 (no supported researcher),
  and level 1 (direct question evidence: still absent everywhere) are
  unchanged.

## Affected pages (7)

QST-EM-03, QST-EM-04 (TOP-EM-02) · QST-PI-003 (TOP-PI-02) ·
QST-PI-031, QST-PI-032 (TOP-PI-29) · QST-MA-53, QST-MA-54 (TOP-MA-27).
Provisional AUT-009 questions (QST-EN-05/06) correctly render **no**
level-2 group.

## Verification

- Static: F10 validator asserts activated faculty present in group on
  exactly their questions; inactive mappings absent; no FTM IDs in HTML.
- Browser (Playwright, local dist server): QST-EM-03 renders the level-2
  region correctly at desktop and 390px mobile (heading hierarchy,
  disclaimer, faculty link, 3 supporting-publication links, basis line).
  Local-server console errors were base-path asset 404s
  (`/chemical-engineering-landscape/_astro/…` when serving dist at
  root) — content/DOM unaffected; production base path is unaffected.
- Page sizes: affected pages 19,778–26,405 bytes; question-page total
  7,841,100 → 7,858,116 bytes (+17,016, +0.22% over I66 state). No new
  CSS/JS/assets.

## Q5 journey reassessment (recovered I63 definition)

“Identify a researcher relevant to a topic” — now answerable on 7
question pages (4 topics) with inspectable supporting publications;
“understand the basis” — basis line + linked publications + methodology
context; “distinguish topic from direct question relevance” — explicit
disclaimer + unchanged I66 panel; “recognize insufficient evidence” —
399 questions without level-2 groups say so via the conditional bullet.
Honest scope: Q5 surface improved for 1.7% of questions; the remaining
99.3% rely on parent-field context exactly as in I66. Faculty-profile
“Recorded topics” block deferred (not needed for the question journey;
avoid scope growth).
