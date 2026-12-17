"""Phase 4 build-time validation: freeze, derived data, routes and internal links.

Run: python Scripts/validate_website.py
Writes Reports/WEBSITE_VALIDATION_REPORT.md. Read-only except the report.
"""
import os, json, re, glob, hashlib, datetime, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
DIST = os.path.join(SITE, "dist")
REP = os.path.join(ROOT, "Reports")

def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1<<20), b""): h.update(c)
    return h.hexdigest()

errors, warnings, checks = [], [], []
freeze = load("Data/PHASE3_DATA_FREEZE_MANIFEST.json")
checks.append(("Freeze ID recorded", freeze["freeze_id"]))

# 1. frozen inputs
bad = []
for f in freeze.get("files", []):
    p = os.path.join(ROOT, f["path"])
    if not os.path.exists(p) or sha(p) != f["sha256"]: bad.append(f["path"])
if bad: errors.append("Frozen files changed/missing: " + ", ".join(bad[:10]))
checks.append(("Frozen authoritative files verified", "%d / %d" % (len(freeze["files"]) - len(bad), len(freeze["files"]))))

# 2. derived website data checksums
wm = load("Site/src/data/website-data-manifest.json")
badw = [f["path"] for f in wm["files"] if not os.path.exists(os.path.join(ROOT, f["path"])) or sha(os.path.join(ROOT,f["path"])) != f["sha256"]]
if badw: errors.append("Derived website files changed: " + ", ".join(badw[:10]))
checks.append(("Derived website files verified", "%d / %d" % (len(wm["files"]) - len(badw), len(wm["files"]))))

# 3. build output existence and route completeness
if not os.path.isdir(DIST):
    errors.append("Site/dist does not exist — run npm run build")
    pages = []
else:
    pages = [p for p in glob.glob(os.path.join(DIST, "**", "*.html"), recursive=True)]
fields = load("Data/taxonomy/fields.json"); faculty = load("Data/faculty/faculty.json")
trends = load("Data/trends/trend_signals.json"); topics = load("Data/taxonomy/topics.json")
pubs = load("Data/publications/publications.json"); methods = load("Data/config/vocabularies.json")["methods"]
expected = {
  "field pages": ("fields/FLD-*.md".replace("*.md","*/index.html"), len(fields)),
  "faculty pages": ("faculty/*/index.html", len(faculty)),
  "trend pages": ("trends/TRD-*/index.html", len(trends)),
  "topic pages": ("topics/TOP-*/index.html", len(topics)),
  "method pages": ("methods/MTH-*/index.html", len(methods)),
  "publication pages": ("publications/PUB-*/index.html", len(pubs)),
}
for label, (pattern, n) in expected.items():
    found = len(glob.glob(os.path.join(DIST, pattern)))
    checks.append((label, "%d / %d" % (found, n)))
    if found != n: errors.append("%s: %d built, %d expected" % (label, found, n))
for p in ["index.html","taxonomy/index.html","faculty/index.html","institutions/index.html",
          "trends/index.html","evidence/index.html","search/index.html","about/index.html","404.html",
          "search-index.json","favicon.svg"]:
    if not os.path.exists(os.path.join(DIST,p)): errors.append("Missing build artifact: " + p)

# 4. internal link integrity (HTML only; skip external and anchors)
base = "/chemical-engineering-landscape"
broken, checked = [], 0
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
        target = os.path.join(DIST, rel)
        if not (os.path.exists(target) or os.path.exists(os.path.join(DIST, rel, "index.html"))):
            if len(broken) < 40: broken.append((os.path.relpath(p,DIST), href))
if broken:
    errors.append("Broken internal links: %d (first: %s)" % (len(broken), broken[:5]))
checks.append(("Internal links checked", str(checked)))

# 5. search index
idx = load("Site/public/search-index.json")
checks.append(("Search index entries", str(len(idx))))
if len(idx) < 1000: warnings.append("Search index unexpectedly small: %d" % len(idx))
types = collections.Counter(x.get("type") for x in idx)
checks.append(("Search record types", str(dict(types))))
for required in ("field","faculty","trend","source","topic","method"):
    if not types.get(required): errors.append("Search index missing type " + required)

# 6. no runtime external API dependency in client scripts
client = ""
for p in glob.glob(os.path.join(DIST, "**", "*.js"), recursive=True):
    client += open(p, encoding="utf-8", errors="ignore").read()
external = re.findall(r'https?://[^\s"\']+', client)
if external:
    warnings.append("Client bundles contain URL literals (check if runtime fetches): " + ", ".join(external[:5]))
checks.append(("Client-side external URLs found", str(len(external))))

# 7. scientific disclosures present in rendered HTML
text_all = " ".join(open(p, encoding="utf-8", errors="ignore").read() for p in pages[:8])
for term in ["DOI_NOT_AVAILABLE","NO_CITABLE_DATA_FOUND","INDUSTRY_CLAIMED","qualitative","release"]:
    if term.lower() not in text_all.lower(): warnings.append("Disclosure term not found on landing pages: " + term)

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
