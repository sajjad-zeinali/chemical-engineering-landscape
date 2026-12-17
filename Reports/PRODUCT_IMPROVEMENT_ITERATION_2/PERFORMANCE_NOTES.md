# Performance Notes — Iteration 2

## 1. Static architecture

- No backend, search API, database, AI service, analytics or authentication.
- The site remains Astro 5 `output: 'static'`; the explorer is an Astro `<script>` bundled by the existing Vite build.
- No new npm dependency was added.

## 2. Index loading

`Site/public/search-index.json` is fetched **once** on the Research Explorer page, in a single request, through `basePath + 'search-index.json'` (subpath-safe). No per-keystroke fetch occurs; all matching, filtering and ranking runs in memory over that one array. The previous site had a separate 1,658-record index for search; it was extended rather than duplicated, so no second full corpus is shipped.

| Measure | Value |
|---|---|
| Records | 2,959 (was 1,658) |
| Raw JSON | 2,372,548 bytes |
| gzip (level 9) | 336,927 bytes |
| Fetch count per explorer visit | 1 local JSON request |
| Search index checksum | `4596ff44…ea2` (recorded in website-data-manifest.json) |

## 3. Bounding browser work

- Searchable text is capped at generation time: fields 900 chars, publications/sources 600, claims 500, others 1200.
- Relationship lists are capped (typically 6–8 IDs per kind; domains at 9).
- Rendering is capped at 200 result cards with an explicit "showing first N of M" message, so a broad query cannot create thousands of DOM nodes.
- Result cards render at most three relationship groups with two named links each.
- URL writes are debounced at 350 ms for typing; selects write immediately. `history.pushState` is skipped when the URL is unchanged.
- Advanced facet controls are hidden when inapplicable, reducing control density without removing capability.

## 4. Host compatibility

Assets and links are base-relative through `import.meta.env.BASE_URL`; no absolute-path assumption was introduced. The index is a plain static file, so GitHub Pages or any static host can serve it. Compression is left to the host; the gzip figure above shows that standard server compression keeps the transfer near 337 KB.

## 5. Known trade-offs and future options

- The full 2.37 MB index is parsed on every explorer visit, including when the user only wants to browse one facet. A future iteration could split the index into a small summary file plus lazily loaded per-type detail files.
- Facet option counts are not precomputed; each keystroke rescans the in-memory array. At 2,959 records this is fast, but a larger corpus could justify precomputed inverted indexes.
- gzip/brotli configuration belongs to the deployment stage; none was changed here.
