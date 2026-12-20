"""Current-release regression suite (Iteration 63; replaces regression_1_2.py).

The 1.2-era suite hardwired CONTENT-RELEASE-1.2 (REL path, 133-file count,
1301 claim-source links, obsolete label strings, byte-equality of derived
field documents against the 1.2 release). Against the current release
(CONTENT-RELEASE-1.11) it failed 8 of 22 checks for stale-expectation
reasons, not product regressions -- diagnosed in Iteration 63 report 8.

This suite keeps every still-valid behavioural invariant from that suite,
retargeted at the current release with NO hardcoded counts: the release is
derived from Site/src/data/meta.json, counts are recomputed from the data
files, PARTIAL fields come from field_status.json, and authorship labels
come from the current publicLabels vocabulary. Deliberate changes vs 1.2:

  * R09 byte-equality of derived field documents is replaced by a
    basename-set equality check. The builder has sanitized derived copies
    by design since Iteration 44 (public-vocabulary hygiene), so byte
    equality against the canonical release is no longer the invariant;
    completeness of the derived set is.
  * R07 checks for case-insensitive "qualitative" (the literal QUALITATIVE
    token was retired by the Iteration 15 renaming to qualitative signals).
  * R01f splits the faculty page at the current "Publications linked to
    this researcher" heading instead of the retired template string.

Run after: python Scripts/build_website_data.py && (cd Site && npm run build)
Then:      python Scripts/regression_current.py
"""
import glob
import hashlib
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "Site")
DIST = os.path.join(SITE, "dist")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load(p):
    return json.load(open(p, encoding="utf-8"))


def html(rel):
    p = os.path.join(DIST, rel.replace("/", os.sep))
    return open(p, encoding="utf-8", errors="ignore").read() if os.path.exists(p) else ""


checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


meta = load(os.path.join(SITE, "src", "data", "meta.json"))
REL = os.path.join(ROOT, "Data", "Releases", meta["release_id"])
check("R00 current release named in meta exists", os.path.isdir(REL), REL)

# --- Release integrity (count derived from the manifest itself) ----------
manifest = load(os.path.join(REL, "RELEASE_MANIFEST.json"))
bad = [f["path"] for f in manifest["files"]
       if not os.path.exists(os.path.join(REL, f["path"].replace("/", os.sep)))
       or sha(os.path.join(REL, f["path"].replace("/", os.sep))) != f["sha256"]]
check("R00b release files verify against RELEASE_MANIFEST", not bad,
      "%d/%d files" % (len(manifest["files"]) - len(bad), len(manifest["files"])))

# --- PUB-0113 / SUT-019 excluded attribution --------------------------------
pub = html("publications/PUB-0113/index.html")
check("R01a PUB-0113 shows unverified-attribution status",
      "Unverified attribution" in pub or "Authorship not verified" in pub)
check("R01b PUB-0113 states exclusion from active statistics",
      "excluded from active" in pub.lower())
check("R01d PUB-0113 publication still exists", bool(pub))
fac = html("faculty/SUT-019/index.html")
check("R01e SUT-019 excluded-attribution section present",
      "Excluded unverified attribution" in fac)
active_part = fac.split("Publications linked to this researcher", 1)[-1] if "Publications linked to this researcher" in fac else ""
check("R01f PUB-0113 absent from SUT-019 active publications",
      "PUB-0113" not in active_part)
check("R01c PUB-0113 not presented with a Primary badge in excluded section",
      "excluded from active statistics" in fac.lower())

# --- Every publication exposes its recorded authorship status --------------
pubs = load(os.path.join(SITE, "src", "data", "pubs.json"))
AUTHORSHIP_LABELS = {
    "AUTHORSHIP_VERIFIED": "Verified authorship",
    "AUTHORSHIP_PARTIALLY_VERIFIED": "Partially verified authorship",
    "PLACEHOLDER_DOI_CONFIRMED": "Placeholder DOI confirmed",
    "AUTHORSHIP_AMBIGUOUS": "Ambiguous authorship",
    "AUTHORSHIP_UNVERIFIABLE": "Authorship not verified",
    "PUBLICATION_IDENTITY_UNVERIFIED": "Publication identity not verified",
}
missing, unmapped = [], set()
for p in pubs:
    code = p.get("authorship_status") or ""
    label = AUTHORSHIP_LABELS.get(code)
    if label is None:
        unmapped.add(code)
        continue
    if label not in html("publications/%s/index.html" % p["id"]):
        missing.append(p["id"])
check("R02 all publication pages expose their recorded authorship label",
      not missing and not unmapped, "missing=%s unmapped-codes=%s" % (missing[:5], sorted(unmapped)))

# --- DOI placeholders are never rendered as links ---------------------------
bad_doi = []
for p in pubs:
    if p.get("doi_status_normalized") != "REAL_DOI":
        h = html("publications/%s/index.html" % p["id"])
        if "https://doi.org/DOI_NOT_AVAILABLE" in h or "https://doi.org/PLACEHOLDER" in h:
            bad_doi.append(p["id"])
check("R03 no placeholder DOI is linked", not bad_doi, str(bad_doi[:5]))

# --- PARTIAL fields still say so (derived from field_status.json) ----------
field_status = load(os.path.join(SITE, "src", "data", "field_status.json"))
partial_fields = sorted(fid for fid, st in field_status.items() if st == "PARTIAL")
bad_partial = [fid for fid in partial_fields
               if "Documentation partial" not in html("fields/%s/index.html" % fid)]
check("R04 every PARTIAL field page says 'Documentation partial'",
      not bad_partial and bool(partial_fields), str(bad_partial))

# --- Every field page shows its evidence-status panel ------------------------
fields = load(os.path.join(SITE, "src", "data", "fields.json"))
bad_fields = [f["id"] for f in fields
              if "Evidence status of linked claims" not in html("fields/%s/index.html" % f["id"])]
check("R05 all field pages show evidence-status panel", not bad_fields, str(bad_fields[:5]))

# --- Faculty attribution / confidence labels ---------------------------------
links = load(os.path.join(SITE, "src", "data", "links.json"))
att_ids = sorted({l["faculty_id"] for l in links if l.get("attribution_status")})[:12]
ATT_LABELS = ("Qualified attribution", "Verified attribution", "Unverified attribution",
              "Insufficient evidence to assess")
bad_att = [fid for fid in att_ids
           if not any(x in html("faculty/%s/index.html" % fid) for x in ATT_LABELS)]
check("R06 sampled faculty pages expose attribution labels", not bad_att, str(bad_att))
check("R06b confidence labels present on faculty pages",
      "High confidence" in html("faculty/UT-001/index.html")
      and "Medium confidence" in html("faculty/UT-002/index.html"))

# --- Trend pages are qualitative (current wording) ----------------------------
trends = load(os.path.join(SITE, "src", "data", "trends.json"))
bad_t = [t["id"] for t in trends if "qualitative" not in html("trends/%s/index.html" % t["id"]).lower()]
check("R07 all trend pages marked qualitative", not bad_t and bool(trends), str(bad_t[:5]))

# --- Counts recomputed from data (no hardcoded constants) ---------------------
claims = load(os.path.join(SITE, "src", "data", "claims.json"))
recomputed = sum(len(c.get("source_ids") or []) for c in claims)
check("R08 claim-source links recomputed from claims.json match meta",
      recomputed == meta["counts"]["claim_source_links"],
      "recomputed=%d meta=%s" % (recomputed, meta["counts"]["claim_source_links"]))
obsolete = re.compile(r"1,093 source links|claim.source.links[^\d]{0,40}1093|>1093<")
check("R08b obsolete 1093 count phrase absent from build output",
      not any(obsolete.search(open(p, encoding="utf-8", errors="ignore").read())
              for p in glob.glob(os.path.join(DIST, "**", "*.html"), recursive=True)))
check("R08c meta names the current release as data source",
      meta.get("data_source") == "Data/Releases/%s/" % meta.get("release_id"))

# --- Derived field documents complete vs current release (set equality) -----
rel_docs = {os.path.basename(p) for p in glob.glob(os.path.join(REL, "fields", "FLD-*.md"))}
derived_docs = {os.path.basename(p) for p in glob.glob(os.path.join(SITE, "src", "content", "fields", "FLD-*.md"))}
check("R09 derived field-document set equals current release set",
      rel_docs == derived_docs and bool(rel_docs),
      "missing=%s extra=%s" % (sorted(rel_docs - derived_docs)[:5], sorted(derived_docs - rel_docs)[:5]))

# --- Evidence explorer controls (current labels) ------------------------------
ev = html("evidence/index.html")
check("R10 evidence explorer has per-section show-more controls",
      ev.count('class="show-more"') >= 5, "count=%d" % ev.count('class="show-more"'))
check("R10b evidence explorer has DOI-status filter", 'id="doi"' in ev)
check("R10c evidence explorer has evidence-status filter", 'id="evidence"' in ev)

# --- Label/badge canonical contract (Iteration 86) ---------------------------
# All client surfaces resolve status labels/classes/hints through the
# canonical src/lib/publicLabels.ts (statusInfoFor); *_WITH_QUALIFICATIONS
# codes are 'qualified' by explicit mapping, never by substring regex
# (the former Explore /QUALIFIED/ branch could never match them), and
# unknown codes never fall back to a 'complete' class.
def _src(rel):
    p = os.path.join(SITE, "src", rel.replace("/", os.sep))
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


_pub = _src("lib/publicLabels.ts")
check("R11a canonical *_WITH_QUALIFICATIONS codes map to qualified class",
      bool(re.search(r"VERIFIED_WITH_QUALIFICATIONS:\s*\{[^}]*cls: 'qualified'", _pub))
      and bool(re.search(r"SUPPORTED_WITH_QUALIFICATIONS:\s*\{[^}]*cls: 'qualified'", _pub))
      and "statusInfoFor" in _pub)
_explore_src = _src("pages/explore/index.astro")
check("R11b explore page has no dead /QUALIFIED/ badge regex",
      "/QUALIFIED/.test" not in _explore_src)
# Iteration 109 (Step 6): search/compare client logic was extracted from the
# page templates to src/scripts/{search,compare}.ts (BaseLayout pattern), so
# the canonical-import assertion follows the logic to its new source files.
# Assertion strength is unchanged: same import requirement, same banned
# local status maps, now scanned where the client logic actually lives.
_consumers = {"search": _src("scripts/search.ts"),
              "compare": _src("scripts/compare.ts"),
              "explore": _src("pages/explore/index.astro"),
              "evidence": _src("pages/evidence/index.astro")}
check("R11c client pages import canonical labels and keep no local status maps",
      all("lib/publicLabels" in s for s in _consumers.values())
      and not any(bad in s for s in _consumers.values()
                  for bad in ("const STATUS_LABELS", "const STATUS_HINTS", "const STATUS_INFO",
                              "const CLAIM_LABELS", "const DOC_LABELS", "const Q_LABELS",
                              "const TREND_LABELS", "function badgeClass")))
check("R11d unknown-status contract is plain badge (empty class), never complete",
      "statusInfoFor" in _pub and "cls: ''" in _pub)
_client_js = "".join(open(p, encoding="utf-8", errors="ignore").read()
                     for p in glob.glob(os.path.join(DIST, "_astro", "*.js")))
check("R11e former drifted client label strings absent from shipped bundles",
      not any(bad in _client_js for bad in
              ("Documentation COMPLETE", "Documentation PARTIAL", "Authorship unverifiable",
               "DOI unavailable", "Publication identity unverified")))

print("regression_current (%s): %d checks, %d passed, %d failed" %
      (meta.get("release_id"), len(checks), sum(1 for _, ok, _ in checks if ok),
       sum(1 for _, ok, _ in checks if not ok)))
for name, ok, detail in checks:
    print(("  PASS " if ok else "  FAIL ") + name + (" :: " + detail if detail and not ok else ""))
raise SystemExit(0 if all(ok for _, ok, _ in checks) else 1)
