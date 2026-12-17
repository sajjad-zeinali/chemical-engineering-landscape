# Remaining Limitations & Recommended Next Step — Iteration 9

## Limitations remaining after Iteration 9

### L1. Status-badge explanations are `title=`-only
`StatusBadge` hints (e.g. what "Partially supported" means) are exposed via the `title`
attribute, which touch and keyboard users cannot reliably reach. Mitigations already in
place: field/claim pages explain statuses in adjacent prose, and every badge shows a
plain-language label plus its code as text. A proper fix (visible hint text or an
accessible disclosure pattern in the shared component) was deferred because it touches
every badge instance site-wide and needs its own careful pass — it should not be rushed
into a template sweep.

### L2. No screen-reader session was performed
Keyboard focus order, visible focus, landmarks, labels, and live regions were verified
in Chromium; actual assistive-technology behaviour (NVDA/JAWS/VoiceOver) was not tested.
Claims in this report are bounded accordingly.

### L3. Subfield pages still have no prose (pre-existing data boundary, IS-004)
301 subfield pages carry a name, parent link, direct claims, and clearly-labelled
parent-field context — but no dedicated narrative, because the release contains none.
Iteration 9 did not invent prose. Closing this needs a content/data iteration with
scientific review, then a formal release.

### L4. Inline ID codes inside field-document prose
Field documents (release data) still mention `FLD-…`/`DOM-…` codes inline. The site
template strips citation markers but these cross-reference codes are part of the
authored documents. Fixing them is a data-release editorial task (Iteration 8's
PS-citation-style class), explicitly out of scope for a no-data-change UX iteration.

### L5. Long-tail interaction polish not attempted
- Explore still uses a native `<select>` (now filterable) rather than a typeahead combobox.
- Wide data tables scroll horizontally inside their container on mobile (contained,
  no page overflow; a card-transform would be a larger responsive redesign).
- Verification-depth wording ("supported") still means metadata-checked for 921/1,000
  claims — disclosed on-site since Iteration 8; changing that meaning requires
  full-text verification work, not UI wording.

### L6. Search relevance is unchanged
Iteration 9 fixed the landing/short-query states only. Ranking behaviour for real
queries (e.g. "polymer" → 209 matches shown capped at 200) is the pre-existing,
validated behaviour; tuning it would need query-log evidence this iteration did not
collect.

## Recommended next step

**The website is ready for the next product-quality stage.** Iteration 9's scoped
objectives are met; the items above are either (a) data/content work requiring their
own reviewed releases (L3, L4, deep part of L5), or (b) one focused accessibility pass
(L1 + a real screen-reader session for L2). If a single next step is chosen, it should
be **L1+L2 together**: make status explanations reachable without a mouse hover and
verify the result with an actual screen reader, since evidence comprehension
(Journey E) is the site's core promise.

No further iteration is begun by this report; nothing has been deployed, published,
or pushed. Release 1.5 remains the authoritative data baseline.
