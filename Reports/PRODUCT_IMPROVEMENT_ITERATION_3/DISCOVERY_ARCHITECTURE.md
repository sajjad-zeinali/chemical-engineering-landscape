# Discovery Architecture — Iteration 3

## 1. Choice: structured step explorer, not a graph widget

The guided experience uses a **list-based, step-by-step interface**. It was chosen over an SVG/network graph because:

- the validated relationships are directional and descriptive (e.g. "Faculty working in this field"), which a labelled list communicates better than unlabelled nodes;
- it is keyboard-accessible and screen-reader-friendly without extra ARIA engineering;
- it is usable on narrow screens without zoom/pan controls;
- it needs no graph dependency and no canvas rendering;
- the scientific content, not the visualisation, remains primary.

The UI itself is the list-based alternative; no separate fallback is required.

## 2. Data pipeline

`Scripts/build_website_data.py` verifies the 1.2 release, then generates `Site/public/discovery-index.json` deterministically from the same derived records that feed the Research Explorer:

- **Nodes (2,959):** one per canonical entity, reusing `id`, `type`, human `title`, `sub`, canonical `href`, domain list and status/authorship/DOI/tier where recorded.
- **Edges (14,137):** grouped by source node; each edge has a human-readable `rel` label, target `id` and an optional `note` preserving qualification (tier, confidence, evidence status).

The file is included in `website-data-manifest.json`; `validate_website.py` verifies its checksum. Only `/explore/` fetches it (one local request, ~3.47 MB raw / ~240 KB gzip).

## 3. Supported exploration paths

A path is a possible route, not a mandatory hierarchy. Common validated routes:

- Domain → Field → Subfield → Claims → Sources
- Domain → Field → Research topics → Questions / Sources
- Field → Faculty → Publications
- Field → Trend signals → Sources
- Topic → Questions / Sources / Claims
- Claim → Supporting sources; Source → Claims supported by it
- Subfield → Parent field → Sibling subfields
- Publication → Researchers linked to it (active attributions only)

Every step is drawn from an explicit release relationship. Field → publication is the documented two-hop derivation via mapped researchers and is labelled as such. No text-similarity edge exists.

## 4. Interaction model

- Entry points: a `<select>` with optgroups built at build time from real domains (9), fields (67), topics (248), researchers (101), trends (22) and questions (406), plus nine direct domain links.
- Current entity card: type badge, title, context, preserved status badges, canonical page button and "Back one step".
- Next steps: grouped by relationship label, ordered in a conceptual sequence (subfields → topics → faculty → publications → claims → sources), with each option showing the target title, type and qualification note.
- Trail: clickable breadcrumb of visited entities; clicking a step truncates the path there.
- Restart clears the path; "Back one step" removes the last node; an explicit empty state appears when no further validated connection exists.
- Visited nodes are not offered again, preventing loops.

## 5. URL state

Format: `?path=DOM-SE/FLD-SE-01/SUB-SE-01-02/CLM-SE00001/SRC-SE0002`. IDs are canonical release IDs; entity types are derived from ID prefixes. Slashes are written literally for readability; each segment is URL-encoded. `pushState` is used for user actions, `popstate` restores state, and the initial load uses `replaceState`. Unknown or repeated IDs are dropped with a visible notice; the page still renders a valid trail.

## 6. Accessibility and motion

Native buttons and selects are used throughout; focus indicators come from the global stylesheet. The trail uses `aria-current="step"`, status messages use `role="status"`/`aria-live`, and the smooth scroll after selecting a step becomes instant when `prefers-reduced-motion: reduce` is set.

## 7. Limitations

- Only edges whose endpoints have canonical nodes are included; 42 skipped edges are disclosed in the validation report.
- The graph has no semantic search or graph zoom; those are out of scope.
- Some entity types (methods, technologies, questions) are reachable as steps but are not top-level entry groups, to keep the starting control compact.
