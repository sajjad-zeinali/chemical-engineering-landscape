"""Phase 4 build-time validation: freeze, derived data, routes and internal links.

Run: python Scripts/validate_website.py
Writes Reports/WEBSITE_VALIDATION_REPORT.md. Read-only except the report.
"""
import os, sys, json, re, glob, datetime, posixpath

from _hashing import sha256_file as sha  # Iteration 101 (I100-F04): shared helper
from release_counts import count_mismatches, current_release_id, verify_release_manifest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
DIST = os.path.join(SITE, "dist")
REP = os.path.join(ROOT, "Reports")

def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))

# Iteration 101 (I100-F05): in-run cache for the small sampled pages re-read
# by sections 7/8 (the section-4 link pass streams pages uncached).
_page_cache = {}
def _read_page_text(p):
    if p not in _page_cache:
        with open(p, encoding="utf-8", errors="ignore") as fh:
            _page_cache[p] = fh.read()
    return _page_cache[p]

errors, warnings, checks = [], [], []
freeze = load("Data/PHASE3_DATA_FREEZE_MANIFEST.json")
checks.append(("Freeze ID recorded", freeze["freeze_id"]))

# 1. frozen inputs -- single governance authority (Iteration 101, I100-F03):
# delegate to Scripts/verify_freeze_checksums.py, the sole implementation of
# freeze categories/amendment legality (including script_checksums, which
# the former subset reimplementation here never checked). Its problem lines
# are surfaced verbatim so failures stay actionable.
try:
    import subprocess as _sp0
    _fz = _sp0.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify_freeze_checksums.py")],
                   capture_output=True, text=True)
    _fz_verified = ""
    for _line in _fz.stdout.splitlines():
        if _line.startswith("verified:"):
            _fz_verified = _line
    checks.append(("Frozen authoritative files + governance amendments (verify_freeze_checksums.py)",
                   "%sexit %d" % ((_fz_verified + "; ") if _fz_verified else "", _fz.returncode)))
    if _fz.returncode != 0:
        _probs = [ln.strip() for ln in _fz.stdout.splitlines()
                  if any(tok in ln for tok in ("MISMATCH", "MISSING", "INVALID AMENDMENT"))]
        errors.append("Freeze governance failed (verify_freeze_checksums.py): "
                      + ("; ".join(_probs[:10]) if _probs else (_fz.stdout.strip().splitlines() or ["no detail"])[0][:300]))
except Exception as exc:
    errors.append("Freeze governance could not run: %r" % (exc,))

# 2. derived website data checksums
wm = load("Site/src/data/website-data-manifest.json")
badw = [f["path"] for f in wm["files"] if not os.path.exists(os.path.join(ROOT, f["path"])) or sha(os.path.join(ROOT,f["path"])) != f["sha256"]]
if badw: errors.append("Derived website files changed: " + ", ".join(badw[:10]))
checks.append(("Derived website files verified", "%d / %d" % (len(wm["files"]) - len(badw), len(wm["files"]))))

# 2b. current-release integrity (Iteration 101, I100-F06): re-verify the
# exact release files the build consumed -- entry hashes, manifest
# self-hash, exact on-disk file set -- and that the website-data manifest
# records this manifest's hash. Detects post-build edits to the release
# copy (cf. the historical 1.11 divergence, I100-F01) inside the routine gate.
try:
    _rel_id = current_release_id(ROOT)
    _rel_problems = verify_release_manifest(ROOT, _rel_id, wm.get("release_manifest_sha256")) if _rel_id else ["meta.json names no release_id"]
except Exception as exc:
    _rel_id = ""
    _rel_problems = ["release verification could not run: %r" % (exc,)]
checks.append(("Current release manifest re-verified (%s)" % (_rel_id or "unknown"), "%d problem(s)" % len(_rel_problems)))
for _rp in _rel_problems[:10]:
    errors.append("Release manifest: " + _rp)

# 3. build output existence and route completeness
if not os.path.isdir(DIST):
    errors.append("Site/dist does not exist — run npm run build")
    pages = []
else:
    pages = [p for p in glob.glob(os.path.join(DIST, "**", "*.html"), recursive=True)]
# Iteration 101 (I100-F02): ALL route expectations derive from the current
# authoritative release (the builder's source, named by meta.json) via
# Scripts/release_counts.py -- formerly fields/faculty/trends/topics were
# loaded from the frozen Phase-3 lineage under Data/, which had already
# required emergency offsets for publications (I71 superseded records) and
# methods (I88 vocabulary growth). Category semantics are preserved inside
# expected_page_counts (publications exclude superseded_by records).
try:
    from release_counts import expected_page_counts
    expected = expected_page_counts(ROOT)
except Exception as exc:
    expected = {}
    errors.append("Current-release page expectations unavailable: %r" % (exc,))
for label, (pattern, n) in expected.items():
    found = len(glob.glob(os.path.join(DIST, pattern)))
    checks.append((label, "%d / %d" % (found, n)))
    if found != n: errors.append("%s: %d built, %d expected" % (label, found, n))
for p in ["index.html","taxonomy/index.html","faculty/index.html","institutions/index.html",
          "trends/index.html","evidence/index.html","search/index.html","about/index.html","404.html",
          "search-index.json","favicon.svg",
          "evidence-data/sources.json","evidence-data/claims.json","evidence-data/topics.json",
          "evidence-data/questions.json","evidence-data/relations.json",
          "downloads/sources.csv","downloads/claims.csv","downloads/questions.csv",
          "downloads/publications.csv","downloads/publications.bib",
          "downloads/faculty-field-links.csv","downloads/trends.csv","downloads/taxonomy.json",
          "questions/index.html","datasets/index.html","sitemap.xml","robots.txt",
          "compare/index.html","compare-index.json","tier3-contexts.json"]:
    if not os.path.exists(os.path.join(DIST,p)): errors.append("Missing build artifact: " + p)

# 4. internal link integrity (HTML only; skip external and anchors)
base = "/chemical-engineering-landscape"
broken, checked = [], 0
# Iteration 84: build the dist existence set once and resolve link
# targets by set lookup instead of two filesystem stats per href
# (~164k hrefs). Paths that escape DIST after normalisation fall back
# to the original filesystem checks, preserving semantics exactly.
_dist_rel = set()
for _root, _dirs, _files in os.walk(DIST):
    for _name in _dirs + _files:
        _dist_rel.add(os.path.relpath(os.path.join(_root, _name), DIST).replace("\\", "/"))

def _dist_exists(rel):
    n = posixpath.normpath(rel) if rel else "."
    if n == ".." or n.startswith("../") or n.startswith("/"):
        t = os.path.join(DIST, rel)
        return os.path.exists(t) or os.path.exists(os.path.join(DIST, rel, "index.html"))
    if n == ".":
        return True  # DIST itself exists (its pages are being iterated)
    return n in _dist_rel or (n + "/index.html") in _dist_rel

for p in pages:
    text = open(p, encoding="utf-8").read()
    for m in re.finditer(r'href="([^"]+)"', text):
        href = m.group(1)
        if href.startswith(("http:","https:","mailto:","#","data:")) or not href or "${" in href: continue
        if href.startswith(base + "/"): rel = href[len(base)+1:]
        elif href.startswith("/"): rel = href[1:]
        else:
            # relative to current page directory
            rel = os.path.relpath(os.path.normpath(os.path.join(os.path.dirname(p), href)), DIST).replace("\\","/")
        rel = rel.split("#")[0].split("?")[0]
        checked += 1
        if not _dist_exists(rel):
            if len(broken) < 40: broken.append((os.path.relpath(p,DIST), href))
if broken:
    errors.append("Broken internal links: %d (first: %s)" % (len(broken), broken[:5]))
checks.append(("Internal links checked", str(checked)))

# 5. search index (Iteration 14: manifest + per-type shards)
idx = load("Site/public/search-index.json")
if not isinstance(idx, dict) or "types" not in idx:
    errors.append("search-index.json is not the Iteration-14 manifest (types/total/facets)")
    idx = {"total": 0, "types": {}}
checks.append(("Search index entries (manifest total)", str(idx.get("total"))))
if idx.get("total", 0) < 1000: warnings.append("Search index unexpectedly small: %s" % idx.get("total"))
types = {t: v.get("count", 0) for t, v in idx.get("types", {}).items()}
checks.append(("Search record types", str(types)))
for required in ("field","faculty","trend","source","topic","method"):
    if not types.get(required): errors.append("Search index missing type " + required)
shard_total = 0
for t, meta in idx.get("types", {}).items():
    shard = os.path.join(DIST, meta.get("file", ""))
    if not os.path.exists(shard):
        errors.append("Missing search shard: " + meta.get("file", t))
    else:
        rows = load(os.path.join("Site/public", meta["file"]))
        shard_total += len(rows)
        if len(rows) != meta.get("count"): errors.append("Search shard count mismatch: " + t)
checks.append(("Search shard records verified", str(shard_total)))
if shard_total != idx.get("total"): errors.append("Search shards do not sum to manifest total")

# 5b. performance budgets (Iteration 14; measured 2026-12-17, see iteration report)
evidence_html = os.path.join(DIST, "evidence/index.html")
if os.path.exists(evidence_html):
    size = os.path.getsize(evidence_html)
    checks.append(("Evidence Explorer HTML bytes", str(size)))
    if size > 400_000: errors.append("Evidence HTML exceeds 400 KB budget: %d" % size)
manifest_bytes = os.path.getsize(os.path.join(DIST, "search-index.json")) if os.path.exists(os.path.join(DIST, "search-index.json")) else 0
checks.append(("Search manifest bytes", str(manifest_bytes)))
if manifest_bytes > 50_000: errors.append("Search manifest exceeds 50 KB budget: %d" % manifest_bytes)

# 5c. SEO surface (Iteration 14): sitemap domain, robots pointer, canonical
SITE_PREFIX = "https://sajjad-zeinali.github.io/chemical-engineering-landscape"
if os.path.exists(os.path.join(DIST, "sitemap.xml")):
    sm = open(os.path.join(DIST, "sitemap.xml"), encoding="utf-8").read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    checks.append(("Sitemap URLs", str(len(locs))))
    if len(locs) < 2000: errors.append("Sitemap unexpectedly small: %d URLs" % len(locs))
    offdomain = [u for u in locs if not u.startswith(SITE_PREFIX)]
    if offdomain: errors.append("Sitemap URLs off the deployed domain: %s" % offdomain[:3])
    if len(set(locs)) != len(locs): errors.append("Sitemap contains duplicate URLs")
if os.path.exists(os.path.join(DIST, "robots.txt")):
    rb = open(os.path.join(DIST, "robots.txt"), encoding="utf-8").read()
    if (SITE_PREFIX + "/sitemap.xml") not in rb: errors.append("robots.txt does not point at the deployed sitemap")
home_html = os.path.join(DIST, "index.html")
if os.path.exists(home_html):
    ht = open(home_html, encoding="utf-8").read()
    if 'rel="canonical" href="%s/"' % SITE_PREFIX not in ht: errors.append("Homepage canonical URL is not the deployed root URL")
    if 'property="og:title"' not in ht: errors.append("Homepage missing Open Graph title")

# 6. no runtime external API dependency in client scripts
client = ""
for p in glob.glob(os.path.join(DIST, "**", "*.js"), recursive=True):
    client += open(p, encoding="utf-8", errors="ignore").read()
external = re.findall(r'https?://[^\s"\']+', client)
if external:
    warnings.append("Client bundles contain URL literals (check if runtime fetches): " + ", ".join(external[:5]))
checks.append(("Client-side external URLs found", str(len(external))))

# 7. scientific disclosures present in rendered HTML
text_all = " ".join(_read_page_text(p) for p in pages[:8])
for term in ["DOI_NOT_AVAILABLE","NO_CITABLE_DATA_FOUND","INDUSTRY_CLAIMED","qualitative","release"]:
    if term.lower() not in text_all.lower(): warnings.append("Disclosure term not found on landing pages: " + term)

# 8. Iteration 15: count consistency, method/technology presentation, trend
# separation, publication-date labelling, learning-pathway linkification.
def _dist_text(rel):
    p = os.path.join(DIST, rel)
    if not os.path.exists(p): return ""
    h = _read_page_text(p)
    h = re.sub(r"<script.*?</script>", " ", h, flags=re.S)
    h = re.sub(r"<style.*?</style>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h))

def _dist_raw(rel):
    p = os.path.join(DIST, rel)
    return _read_page_text(p) if os.path.exists(p) else ""

try:
    guides = load("Site/src/data/field_guides.json")
    glinks = load("Site/src/data/links.json")
    for fid, g in guides.items():
        if g.get("linked_claim_count") != (g.get("direct_claim_count") or 0) + (g.get("subfield_claim_count") or 0):
            errors.append("Guide claim breakdown inconsistent for %s" % fid)
    tf_people = sum(1 for l in glinks if l.get("field_id") == "FLD-TF-01")
    checks.append(("TF-01 researcher links (guide vs link table)",
                   "%s / %s" % (guides.get("FLD-TF-01", {}).get("faculty_count"), tf_people)))
    if guides.get("FLD-TF-01", {}).get("faculty_count") != tf_people:
        errors.append("TF-01 faculty_count disagrees with canonical link table")
    em = guides.get("FLD-EM-01", {})
    checks.append(("EM-01 claims direct/subfield/linked",
                   "%s/%s/%s" % (em.get("direct_claim_count"), em.get("subfield_claim_count"), em.get("linked_claim_count"))))
    em_html = _dist_raw("fields/FLD-EM-01/index.html")
    # Iteration 52: the §A excerpt panel and Quick Orientation prose lists
    # were removed by design (I49 standard: §A once, links map only).
    # Equivalent-strength assertions for the same underlying facts:
    # the Start-here entry point and the in-document §A overview exist,
    # and the 5-of-25 researcher truncation is still disclosed.
    for needle, label in [("Start here", "EM-01 start-here panel"),
                          ("Overview and scope", "EM-01 document section A"),
                          ("5 of 25", "EM-01 truncation label")]:
        if needle not in em_html: errors.append("%s missing on EM-01 page: %s" % (label, needle))
    # Iteration 37: in CONTENT-RELEASE-1.11 every EM-01 document-named method is
    # registered, so the document-derived (unregistered) label legitimately does
    # not render; assert it only when unregistered doc methods exist in the data.
    _em_unreg = em.get("doc_methods_unregistered") or []
    if _em_unreg and "document text" not in em_html:
        errors.append("EM-01 document-derived methods label missing on EM-01 page: document text")
    tf_raw = _dist_raw("fields/FLD-TF-01/index.html")
    tf_text = _dist_text("fields/FLD-TF-01/index.html")
    if " in /" in tf_text or " in ," in tf_text:
        errors.append("TF-01 learning pathway still contains dangling citation remnants")
    if "xref-id" not in tf_raw:
        errors.append("TF-01 page has no linkified cross-references")
    checks.append(("TF-01 pathway xref links present", str("xref-id" in tf_raw)))
    tr_raw = _dist_raw("trends/index.html")
    if 'id="show-unsupported"' not in tr_raw or 'id="unsupported-trends" hidden' not in tr_raw:
        errors.append("Trends page: unsupported signals are not separated/hidden by default")
    checks.append(("Unsupported trends separated and hidden by default",
                   str('id="unsupported-trends" hidden' in tr_raw)))
    if "Online-first" not in _dist_text("publications/PUB-0003/index.html"):
        errors.append("PUB-0003 page does not show its recorded online-first status")
    # Iteration 37: doc-derived (unregistered) sections render only when such
    # mentions exist in the transferred data; with 1.11 relations MTH-010 is
    # registered by every field that names it, so the registered section is expected.
    def _unreg_has(g, mid):
        return any((x == mid) or (isinstance(x, dict) and x.get("id") == mid)
                   for x in (g.get("doc_methods_unregistered") or []))
    if any(_unreg_has(g, "MTH-010") for g in guides.values()):
        if "Also named in field documents" not in _dist_text("methods/MTH-010/index.html"):
            errors.append("MTH-010 page lacks document-derived field section")
    elif "Fields that register this method" not in _dist_text("methods/MTH-010/index.html"):
        errors.append("MTH-010 page lacks registered-field section")
    if "of 14 technology entries" not in _dist_text("technologies/TEC-001/index.html") \
            or "carry a definition" not in _dist_text("technologies/TEC-001/index.html"):
        errors.append("TEC-001 page lacks vocabulary completeness note")
    if "verification-depth" not in _dist_raw("evidence/index.html"):
        errors.append("Evidence page lacks verification-depth legend")
    checks.append(("Iteration 15 spot checks run", "EM-01, TF-01, trends, PUB-0003, MTH-010, TEC-001, evidence"))
except Exception as exc:  # keep the report writable; surface as an error
    errors.append("Iteration 15 checks could not run: %r" % (exc,))

# Iteration 54: approved gloss inventory guard (standalone script,
# same failure surface: nonzero exit becomes a validation error).
try:
    import subprocess as _sp
    _gr = _sp.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "validate_term_glosses.py")],
                  capture_output=True, text=True)
    checks.append(("Term gloss inventory (validate_term_glosses.py)", "exit %d" % _gr.returncode))
    if _gr.returncode != 0:
        _first = (_gr.stdout.strip().splitlines() or [""])[0]
        errors.append("Term gloss inventory failed: %s" % _first[:200])
except Exception as exc:
    errors.append("Term gloss validator could not run: %r" % (exc,))

# Iteration 55: Tier-3 contextual-explanation guard (separate inventory).
# Iteration 101 (I100-F05): pass --skip-term-gloss so the canonical inventory
# validator (run immediately above) is not executed a second time inside it;
# standalone tier3 runs keep the previous behaviour by default.
try:
    import subprocess as _sp2
    _gr2 = _sp2.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "validate_tier3_glosses.py"), "--skip-term-gloss"],
                    capture_output=True, text=True)
    checks.append(("Tier-3 contextual inventory (validate_tier3_glosses.py)", "exit %d" % _gr2.returncode))
    if _gr2.returncode != 0:
        _first2 = (_gr2.stdout.strip().splitlines() or [""])[0]
        errors.append("Tier-3 gloss inventory failed: %s" % _first2[:200])
except Exception as exc:
    errors.append("Tier-3 gloss validator could not run: %r" % (exc,))

lines = ["# Phase 4 Website Validation Report", "",
  "**Generated:** %s" % datetime.date.today().isoformat(), "",
  "## Checks", ""]
lines += ["- **%s:** %s" % (a,b) for a,b in checks]
lines += ["", "## Errors (%d)" % len(errors), ""]
lines += ["- "+e for e in errors[:100]] or ["- None"]
lines += ["", "## Warnings (%d)" % len(warnings), ""]
lines += ["- "+w for w in warnings[:100]] or ["- None"]
lines += ["", "## Verdict", "", "PASS" if not errors else "FAIL", "",
  "This checks build integrity, route coverage and internal links. It does not substitute for browser-based visual or interaction testing.", ""]
open(os.path.join(REP,"WEBSITE_VALIDATION_REPORT.md"),"w",encoding="utf-8").write("\n".join(lines))
print("errors",len(errors),"warnings",len(warnings),"pages",len(pages),"links",checked)
for e in errors[:20]: print(" ERR",e)
for w in warnings[:10]: print(" WARN",w)
# Iteration 112 (F-111-01): propagate the verdict to callers/CI -- any
# validation error must exit non-zero (this script formerly always
# exited 0, so a FAIL report could not fail the CI gate).
raise SystemExit(1 if errors else 0)
