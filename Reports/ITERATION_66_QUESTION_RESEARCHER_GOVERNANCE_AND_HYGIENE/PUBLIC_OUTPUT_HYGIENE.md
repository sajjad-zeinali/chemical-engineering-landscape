# Public Output Hygiene (HTML Comments)

## Inspection before removal

Full scan of the pre-change dist (3,007 HTML files) found **exactly one
comment kind**, on 3,006 pages, 3,006 occurrences total:

```
<!-- Iteration 61 (AUD60-14): release string moved out of student chrome; it remains in the footer and on About. -->
```

Source: a single line in `Site/src/layouts/BaseLayout.astro` (header
markup included by every page). It is an internal iteration/build
marker with no accessibility, framework, or functional purpose — the
one page without it is consistent with layout-less output. No other
HTML comments existed in public output, so no blanket stripping was
performed or needed; framework/licence comments, had any existed,
would have been preserved by design of this targeted removal.

## Change

The rendered comment line was deleted from `BaseLayout.astro`; the
explanation was moved into a frontmatter source comment (not rendered),
retaining the AUD60-14 provenance for maintainers. No markup, content,
or behaviour change (the line sat between two elements as whitespace).

## Verification (executed)

Post-change scan over all built HTML: **0 HTML comments on 0 pages**
(both reproducibility builds). Byte effect: ≈109 bytes × 3,006 pages
≈ 328 KB gross removed site-wide (partly offset in net dist totals by
the question-page governance content; see `REGRESSION_AND_INTEGRITY.md`).

Representative page types covered by the scan include home, field,
faculty, publication, question, claim, source, search, compare, and
guide pages — i.e. every templated type, since all share the layout.
