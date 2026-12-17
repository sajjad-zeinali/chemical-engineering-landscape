"""Stage 6 / D1–D8 regression tests for the CONTENT-RELEASE-1.2 website.

Fails (non-zero exit) if any corrected display behaviour regresses to the old
pre-correction presentation, or if the immutable release no longer verifies.

Run after: python Scripts/build_website_data.py && (cd Site && npm run build)
"""
import os, re, json, glob, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
DIST = os.path.join(SITE, "dist")
REL = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.2")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def load(p):
    return json.load(open(p, encoding="utf-8"))


def html(rel):
    p = os.path.join(DIST, rel.replace("/", os.sep))
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


# --- Release integrity -------------------------------------------------------
manifest = load(os.path.join(REL, "RELEASE_MANIFEST.json"))
bad = [f["path"] for f in manifest["files"]
       if not os.path.exists(os.path.join(REL, f["path"].replace("/", os.sep)))
       or sha(os.path.join(REL, f["path"].replace("/", os.sep))) != f["sha256"]]
check("R00 release 133/133 checksums", not bad and len(manifest["files"]) == 133, str(bad[:3]))

# --- D1 PUB-0113 / SUT-019 ---------------------------------------------------
pub = html("publications/PUB-0113/index.html")
check("R01a PUB-0113 shows UNVERIFIED_ATTRIBUTION", "Unverified attribution" in pub)
check("R01b PUB-0113 states exclusion from active statistics",
      "excluded from active" in pub.lower() or "Excluded from active" in pub)
check("R01c PUB-0113 not shown as Primary association", not re.search(r">Primary<", pub))
check("R01d PUB-0113 publication still exists", bool(pub))
fac = html("faculty/SUT-019/index.html")
active_part = fac.split("Active publications in the evidence set", 1)[-1] if "Active publications in the evidence set" in fac else ""
check("R01e SUT-019 excluded-attribution section present", "Excluded unverified attribution" in fac)
check("R01f PUB-0113 absent from SUT-019 active publications", "PUB-0113" not in active_part)

# --- D2 every publication exposes authorship status --------------------------
pubs = load(os.path.join(SITE, "src", "data", "pubs.json"))
labels = ["Verified authorship", "Partially verified authorship", "Placeholder DOI confirmed",
          "Ambiguous authorship", "Authorship unverifiable", "Publication identity unverified"]
missing = [p["id"] for p in pubs
           if not any(x in html("publications/%s/index.html" % p["id"]) for x in labels)]
check("R02 all 219 publication pages expose authorship status", not missing, str(missing[:5]))

# --- D5 DOI placeholders never rendered as links -----------------------------
bad_doi = []
for p in pubs:
    if p.get("doi_status_normalized") != "REAL_DOI":
        h = html("publications/%s/index.html" % p["id"])
        if re.search(r'href="https://doi\.org/[^"]*(DOI_NOT_AVAILABLE|PLACEHOLDER)', h) or "https://doi.org/DOI_NOT_AVAILABLE" in h:
            bad_doi.append(p["id"])
check("R03 no placeholder DOI is linked", not bad_doi, str(bad_doi[:5]))

# --- D6 partial fields -------------------------------------------------------
for fid in ("FLD-RE-05", "FLD-SE-07"):
    h = html("fields/%s/index.html" % fid)
    check("R04 %s remains PARTIAL" % fid,
          "PARTIAL" in h and ("marked PARTIAL" in h or "This field is PARTIAL" in h))

# --- D7 claim evidence status on every field page ----------------------------
fields = load(os.path.join(SITE, "src", "data", "fields.json"))
bad_fields = [f["id"] for f in fields
              if "Evidence status of linked claims" not in html("fields/%s/index.html" % f["id"])]
check("R05 all 67 field pages show evidence-status panel", not bad_fields, str(bad_fields[:5]))

# --- D3 mapping confidence / attribution labels ------------------------------
links = load(os.path.join(SITE, "src", "data", "links.json"))
att_ids = {l["faculty_id"] for l in links if l.get("attribution_status")}
sample = sorted(att_ids)[:12]
bad_att = [fid for fid in sample if "Qualified attribution" not in html("faculty/%s/index.html" % fid)
           and "Verified attribution" not in html("faculty/%s/index.html" % fid)
           and "Unverified attribution" not in html("faculty/%s/index.html" % fid)
           and "Insufficient evidence to assess" not in html("faculty/%s/index.html" % fid)]
check("R06 sampled faculty pages expose attribution labels", not bad_att, str(bad_att))
check("R06b confidence labels present on faculty pages", "High confidence" in html("faculty/UT-001/index.html")
      and "Medium confidence" in html("faculty/UT-002/index.html"))

# --- D8 qualitative trends ---------------------------------------------------
trends = load(os.path.join(SITE, "src", "data", "trends.json"))
bad_t = [t["id"] for t in trends if "QUALITATIVE" not in html("trends/%s/index.html" % t["id"])]
check("R07 all 22 trend pages marked QUALITATIVE", not bad_t and len(trends) == 22, str(bad_t[:5]))

# --- counts and stale data ---------------------------------------------------
meta = load(os.path.join(SITE, "src", "data", "meta.json"))
check("R08 claim-source pairs recomputed to 1301", meta["counts"]["claim_source_links"] == 1301)
# "1093" also occurs legitimately as a source ID (PSRC-1093). Match the
# obsolete *count phrase* only, so the test fails on the real regression.
obsolete = re.compile(r"1,093 source links|claim.source.links[^\d]{0,40}1093|>1093<")
check("R08b obsolete 1093 count absent from build output",
      not any(obsolete.search(open(p, encoding="utf-8", errors="ignore").read())
              for p in glob.glob(os.path.join(DIST, "**", "*.html"), recursive=True)))
check("R08c release named as data source in meta", meta.get("release_id") == "CONTENT-RELEASE-1.2"
      and meta.get("data_source") == "Data/Releases/CONTENT-RELEASE-1.2/")

# --- field documents come from the release -----------------------------------
allow = {"FLD-EN-01.md", "FLD-RE-06.md"}  # documented front-matter scalar quoting only
bad_md = []
for p in glob.glob(os.path.join(REL, "fields", "FLD-*.md")):
    b = os.path.basename(p)
    q = os.path.join(SITE, "src", "content", "fields", b)
    if b not in allow and (not os.path.exists(q) or open(p, "rb").read() != open(q, "rb").read()):
        bad_md.append(b)
check("R09 derived field documents match corrected release", not bad_md and len(allow) == 2, str(bad_md[:5]))

# --- evidence explorer truncation is disclosed and reversible ----------------
ev = html("evidence/index.html")
check("R10 evidence explorer has working show-all controls", ev.count("Show all remaining") >= 5)
check("R10b evidence explorer has DOI-status filter", 'id="doi"' in ev)
check("R10c evidence explorer has evidence-status filter", 'id="evidence"' in ev)

print("regression_1_2: %d checks, %d passed, %d failed" %
      (len(checks), sum(1 for _, ok, _ in checks if ok), sum(1 for _, ok, _ in checks if not ok)))
for name, ok, detail in checks:
    print(("  PASS " if ok else "  FAIL ") + name + (" :: " + detail if detail and not ok else ""))
raise SystemExit(0 if all(ok for _, ok, _ in checks) else 1)
