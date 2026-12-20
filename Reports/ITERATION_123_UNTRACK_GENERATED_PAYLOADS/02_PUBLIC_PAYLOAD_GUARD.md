# 02 — Public Payload Guard (implemented before untracking)

## Design

New script **`Scripts/check_generated_payloads.py`** (stdlib only, no new dependency): loads
`Site/src/data/website-data-manifest.json` (the builder's own inventory of required outputs),
selects entries under `Site/public/`, and verifies each exists on disk. Exit 1 lists every
missing path plus the regeneration command; exit 0 prints the count verified. If the manifest
itself is missing it fails with the builder command — this is the fail-fast behaviour the
`public/` silent-404 mode requires (I122 §02). Existing validators were not reused as the guard
because `validate_website.py` runs *after* the build (too late to abort it) and checks hashes —
the existence gate is a distinct, prebuild-time concern; the script is 38 lines.

## Wiring (standard build/CI path)

`Site/package.json` gained one line: `"prebuild": "python ../Scripts/check_generated_payloads.py"`.
npm runs `prebuild` automatically before `build`, so the guard fires in local builds **and** in
CI (`.github/workflows/pages.yml` runs the builder, then `npm run build`) with no workflow edits.
`dev`/`preview`/`check` scripts unaffected. JSON validity verified (`python -m json.tool`).

## Induced-failure test (targeted, controlled, restored)

1. Pass case: `python Scripts/check_generated_payloads.py` → `57 required files present`, exit 0.
2. Moved `Site/public/search-index.json` out of the tree (pre-move sha256 `b1b77b23…36851` recorded).
   Direct run → exit 1, `MISSING Site/public/search-index.json` + regeneration hint.
   `npm.cmd run build` → prebuild printed the same error, **exit 1, Astro never started**.
3. Restored the file; sha256 identical (`b1b77b23…36851`); guard exit 0 again.
   No generated file was left missing at any subsequent step; the post-restore builder run
   (§04) regenerated the full set byte-identically regardless.
