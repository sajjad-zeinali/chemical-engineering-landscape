#!/usr/bin/env python3
"""Iteration 50 route-integrity check for the generated site.

Checks (read-only against Site/dist):
1. Every internal href in generated HTML resolves to an existing
   generated file (absolute base-path and page-relative hrefs).
2. Search route generation: the search template must define an
   explicit record-type -> route map (no type+'s' pluralisation),
   and every record in every shipped search shard must resolve
   through that map to an existing generated page.
3. No generated href contains the known misspelled route segment
   'technologys/'.

Exit code 0 = all checks pass; 1 = defects found (printed).
"""
import pathlib, re, sys, json

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "Site" / "dist"
BASE = "/chemical-engineering-landscape/"
errors = []

# --- 1. Static internal links -------------------------------------------------
href_re = re.compile(r'href="([^"]+)"')
checked = 0
broken = []
# Iteration 84: dist existence set built once (set lookup instead of up
# to three filesystem stats per href); the 'technologys/' page scan is
# collected during this same pass instead of re-reading every page.
dist_files = set()
for _p in DIST.rglob("*"):
    if _p.is_file() or _p.is_dir():
        dist_files.add(_p.relative_to(DIST).as_posix())
bad_segment = []
for page in sorted(DIST.rglob("index.html")):
    rel = page.relative_to(DIST).as_posix()
    base_dir = pathlib.PurePosixPath(rel).parent
    text = page.read_text(encoding="utf-8", errors="ignore")
    if "technologys/" in text:
        bad_segment.append(str(page.relative_to(DIST)))
    for href in href_re.findall(text):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
            continue
        target = href.split("#")[0].split("?")[0]
        if href.startswith(BASE):
            checked += 1
            rel_target = target[len(BASE):]
        elif href.startswith("/"):
            continue  # outside the site base path; not ours to verify
        elif target == "":
            continue  # same-page anchor/query
        else:
            checked += 1
            joined = (base_dir / target)
            parts = []
            for seg in joined.parts:
                if seg == "..":
                    if parts:
                        parts.pop()
                elif seg not in (".", ""):
                    parts.append(seg)
            rel_target = "/".join(parts)
        rt = rel_target.replace("\\", "/")
        if rt in ("", "."):
            ok = "index.html" in dist_files
        else:
            # Directory hrefs keep their trailing slash ("explore/"):
            # the set holds slash-free dir paths, so strip it for the
            # dir/index candidates; the ".html" candidate keeps the
            # original literal concatenation semantics.
            key1 = rt.rstrip("/")
            if key1 in ("", "."):
                ok = True  # DIST/./ style target: the directory itself exists
            else:
                ok = (key1 in dist_files
                      or (key1 + "/index.html") in dist_files
                      or (rt + ".html") in dist_files)
        if not ok:
            broken.append((rel, href))
if broken:
    errors.append(f"{len(broken)} broken static internal links")
    for b in broken[:20]:
        print("BROKEN", b)
print(f"static internal links checked: {checked}, broken: {len(broken)}")

# --- 2. Search route generation ----------------------------------------------
# Iteration 127 repair: RECORD_ROUTES moved from the search page template to
# Site/src/scripts/search.ts in I109; scan the script that now owns the map.
template = (ROOT / "Site/src/scripts/search.ts").read_text(encoding="utf-8")
if "t + 's/'" in template or 't + "s/"' in template:
    errors.append("search template still pluralises record types with type+'s'")
ROUTES = {
    "field": "fields/", "subfield": "subfields/", "topic": "topics/",
    "question": "questions/", "faculty": "faculty/", "publication": "publications/",
    "trend": "trends/", "claim": "claims/", "source": "sources/",
    "method": "methods/", "technology": "technologies/", "guide": "guides/",
}
for prefix in ROUTES.values():
    if prefix not in template:
        errors.append(f"search template route map is missing prefix {prefix!r}")

shard_dir = DIST / "search-index"
search_records = 0
search_broken = []
if shard_dir.is_dir():
    # Iteration 51: domains resolve to their own /domains/<id>/ pages and
    # applications to anchors on /applications/ (both added in I51).
    # Iteration 79: processes resolve to anchors on /processes/ (I78-F02).
    applications_html = ""
    apps_page = DIST / "applications" / "index.html"
    if apps_page.exists():
        applications_html = apps_page.read_text(encoding="utf-8", errors="ignore")
    processes_html = ""
    procs_page = DIST / "processes" / "index.html"
    if procs_page.exists():
        processes_html = procs_page.read_text(encoding="utf-8", errors="ignore")
    for shard in sorted(shard_dir.glob("*.json")):
        rtype = shard.stem
        rows = json.loads(shard.read_text(encoding="utf-8"))
        if rtype == "domain":
            for row in rows:
                search_records += 1
                if ("domains/%s/index.html" % row["id"]) not in dist_files:
                    search_broken.append((rtype, row["id"]))
            continue
        if rtype == "application":
            for row in rows:
                search_records += 1
                if f'id="{row["id"]}"' not in applications_html:
                    search_broken.append((rtype, row["id"]))
            continue
        if rtype == "process":
            for row in rows:
                search_records += 1
                if f'id="{row["id"]}"' not in processes_html:
                    search_broken.append((rtype, row["id"]))
            continue
        route = ROUTES.get(rtype)
        if route is None:
            errors.append(f"search shard {rtype!r} has no route-map entry")
            continue
        for row in rows:
            search_records += 1
            if ("%s%s/index.html" % (route, row["id"])) not in dist_files:
                search_broken.append((rtype, row["id"]))
if search_broken:
    errors.append(f"{len(search_broken)} search records do not resolve via the route map")
    for b in search_broken[:20]:
        print("SEARCH-BROKEN", b)
print(f"search records resolved: {search_records}, broken: {len(search_broken)}")

# --- 3. Known misspelled segment ----------------------------------------------
# Page hits were collected during the section-1 pass (same sorted order,
# same str(page.relative_to(DIST)) values); only JS bundles remain here.
for js in sorted(DIST.rglob("*.js")):
    if "technologys/" in js.read_text(encoding="utf-8", errors="ignore"):
        bad_segment.append(str(js.relative_to(DIST)))
if bad_segment:
    errors.append(f"'technologys/' segment present in {bad_segment[:10]}")
print(f"technologys segment files: {len(bad_segment)}")

if errors:
    print("FAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("OK: navigation integrity checks passed")
