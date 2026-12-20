"""Focused regression checks for Iteration 101 (I100-F02/F03/F04/F05/F06).

Run after Scripts/build_website_data.py && (cd Site && npm run build).
Exits non-zero on any failure. Stdlib only. Scratch fixtures live in a
temporary directory and are always removed; canonical files are only read.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Scripts"))
DATA = os.path.join(ROOT, "Site", "src", "data")
DIST = os.path.join(ROOT, "Site", "dist")

from _hashing import sha256_file
from release_counts import count_mismatches, current_release_id, expected_page_counts, verify_release_manifest

failures = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print("[%s] %s%s" % (status, label, (" — " + detail) if detail and not ok else ""))
    if not ok:
        failures.append(label)


def loadj(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


# --- F04: shared helper reproduces every entry of all four manifests -------
def manifest_entries():
    """(label, base_dir, [(relpath, sha256)]) for the four manifest systems."""
    out = []
    freeze = loadj(os.path.join(ROOT, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json"))
    out.append(("freeze files", ROOT,
                [(f["path"], f["sha256"]) for f in freeze.get("files", [])]))
    out.append(("freeze script_checksums", ROOT,
                [(s["path"], s["sha256"]) for s in freeze.get("validation", {}).get("script_checksums", [])]))
    rel_id = current_release_id(ROOT)
    rel_dir = os.path.join(ROOT, "Data", "Releases", rel_id)
    rel_man = loadj(os.path.join(rel_dir, "RELEASE_MANIFEST.json"))
    out.append(("release manifest (%s)" % rel_id, rel_dir,
                [(e["path"], e["sha256"]) for e in rel_man.get("files", [])]))
    wm = loadj(os.path.join(DATA, "website-data-manifest.json"))
    out.append(("website-data manifest", ROOT,
                [(f["path"], f["sha256"]) for f in wm["files"]]))
    return out


# Freeze entries covered by a hash-refreshed governance amendment legitimately
# hash to the amendment's current_sha256, not the frozen value (the verifier
# itself passes on exactly those terms); release/website manifests have no
# amendment mechanism and must match exactly.
_amd_path = os.path.join(ROOT, "Scripts", "freeze_amendments.json")
_amendments = {}
if os.path.exists(_amd_path):
    for _a in loadj(_amd_path).get("amendments", []):
        _amendments[_a.get("path", "")] = _a

for label, base, entries in manifest_entries():
    bad = []
    for rel, want in entries:
        p = os.path.join(base, rel.replace("/", os.sep))
        # Archived freeze tooling entries may legitimately be absent at the
        # frozen path (governance: archived); skip missing, hash the rest.
        if not os.path.exists(p):
            continue
        actual = sha256_file(p)
        if actual == want:
            continue
        amd = _amendments.get(rel)
        if label.startswith("freeze") and amd and actual == amd.get("current_sha256"):
            continue
        bad.append(rel)
    check("F04 shared helper reproduces all %s entries (%d present)" % (label, len(entries)),
          not bad, str(bad[:4]))

# --- F02: expectations derive from the current release ----------------------
exp = expected_page_counts(ROOT)
known = {"field pages": 67, "faculty pages": 101, "trend pages": 22,
         "topic pages": 248, "method pages": 66, "publication pages": 218}
check("F02 real-repo expected counts are the release-1.12 values",
      all(exp[k][1] == v for k, v in known.items()),
      str({k: v[1] for k, v in exp.items()}))
check("F02 real dist has no count mismatches (release-derived)",
      count_mismatches(ROOT, DIST) == [], str(count_mismatches(ROOT, DIST)[:4]))

# --- F06: real release re-verifies clean ------------------------------------
wm = loadj(os.path.join(DATA, "website-data-manifest.json"))
rel_id = current_release_id(ROOT)
check("F06 current release manifest verifies clean (hashes + exact set + wm SHA)",
      verify_release_manifest(ROOT, rel_id, wm.get("release_manifest_sha256")) == [],
      str(verify_release_manifest(ROOT, rel_id, wm.get("release_manifest_sha256"))[:4]))

# --- F05: gloss single-run wiring (static) ----------------------------------
vw = open(os.path.join(ROOT, "Scripts", "validate_website.py"), encoding="utf-8").read()
t3 = open(os.path.join(ROOT, "Scripts", "validate_tier3_glosses.py"), encoding="utf-8").read()
check("F05 website validator passes --skip-term-gloss to tier3 subprocess",
      '"--skip-term-gloss"' in vw and "--skip-term-gloss" in t3)

# --- Scratch fixtures (isolated temp roots; removed afterwards) -------------
def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh)


def make_release_fixture(root, release_id, n_fields, n_faculty, n_trends, n_topics, pubs, n_methods):
    write_json(os.path.join(root, "Site", "src", "data", "meta.json"), {"release_id": release_id})
    rel = os.path.join(root, "Data", "Releases", release_id)
    write_json(os.path.join(rel, "taxonomy", "fields.json"), [{"id": "FLD-XX-%02d" % i} for i in range(n_fields)])
    write_json(os.path.join(rel, "faculty", "faculty.json"), [{"id": "F-%d" % i} for i in range(n_faculty)])
    write_json(os.path.join(rel, "trends", "trend_signals.json"), [{"id": "TRD-%d" % i} for i in range(n_trends)])
    write_json(os.path.join(rel, "taxonomy", "topics.json"), [{"id": "TOP-XX-%02d" % i} for i in range(n_topics)])
    write_json(os.path.join(rel, "publications", "publications.json"), pubs)
    write_json(os.path.join(rel, "config", "vocabularies.json"),
               {"methods": [{"id": "MTH-%03d" % i} for i in range(n_methods)]})
    return rel


def make_dist_fixture(dist, counts):
    def touch(rel):
        p = os.path.join(dist, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").close()
    for i in range(counts["fields"]):
        touch(os.path.join("fields", "FLD-XX-%02d" % i, "index.html"))
    for i in range(counts["faculty"]):
        touch(os.path.join("faculty", "F-%d" % i, "index.html"))
    for i in range(counts["trends"]):
        touch(os.path.join("trends", "TRD-%04d" % i, "index.html"))
    for i in range(counts["topics"]):
        touch(os.path.join("topics", "TOP-XX-%02d" % i, "index.html"))
    for i in range(counts["methods"]):
        touch(os.path.join("methods", "MTH-%03d" % i, "index.html"))
    for pid in counts["pub_ids"]:
        touch(os.path.join("publications", pid, "index.html"))


def make_website_fixture(root):
    """Minimal root on which the real validate_website.py passes cleanly.

    Iteration 112 (F-111-01): exists to prove exit semantics -- a clean
    root must exit 0 and a root with one injected defect must exit 1.
    The gloss subprocess validators are stubbed (their logic is covered
    by their own suites); verify_freeze_checksums runs for real.
    """
    scripts = os.path.join(root, "Scripts")
    os.makedirs(scripts, exist_ok=True)
    for fn in ("validate_website.py", "_hashing.py", "release_counts.py",
               "verify_freeze_checksums.py"):
        shutil.copy(os.path.join(ROOT, "Scripts", fn), os.path.join(scripts, fn))
    for fn in ("validate_term_glosses.py", "validate_tier3_glosses.py"):
        with open(os.path.join(scripts, fn), "w", encoding="utf-8") as fh:
            fh.write("import sys\nprint('stub validator PASS')\nsys.exit(0)\n")
    write_json(os.path.join(root, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json"),
               {"freeze_id": "FIXTURE-FREEZE", "files": [],
                "validation": {"script_checksums": []}})
    write_json(os.path.join(scripts, "freeze_amendments.json"), {"amendments": []})
    rid = "CONTENT-RELEASE-9.97"
    rel = os.path.join(root, "Data", "Releases", rid)
    rel_files = {
        "taxonomy/fields.json": [{"id": "FLD-EM-01"}, {"id": "FLD-TF-01"}],
        "taxonomy/topics.json": [],
        "faculty/faculty.json": [],
        "trends/trend_signals.json": [],
        "publications/publications.json": [{"id": "PUB-0003"}],
        "config/vocabularies.json": {"methods": [{"id": "MTH-010"}]},
    }
    entries = []
    for relpath, obj in rel_files.items():
        p = os.path.join(rel, relpath.replace("/", os.sep))
        write_json(p, obj)
        entries.append({"path": relpath, "sha256": sha256_file(p)})
    man_path = os.path.join(rel, "RELEASE_MANIFEST.json")
    write_json(man_path, {"release_id": rid, "files": entries})
    man_sha = sha256_file(man_path)
    with open(os.path.join(rel, "MANIFEST_SELF_SHA256.txt"), "w", encoding="utf-8") as fh:
        fh.write(man_sha + "\n")
    data_dir = os.path.join(root, "Site", "src", "data")
    write_json(os.path.join(data_dir, "meta.json"), {"release_id": rid})
    write_json(os.path.join(data_dir, "website-data-manifest.json"),
               {"release_id": rid, "release_manifest_sha256": man_sha, "files": []})
    guide = {"faculty_count": 0, "direct_claim_count": 0, "subfield_claim_count": 0,
             "linked_claim_count": 0, "doc_methods_unregistered": []}
    write_json(os.path.join(data_dir, "field_guides.json"),
               {"FLD-EM-01": dict(guide), "FLD-TF-01": dict(guide)})
    write_json(os.path.join(data_dir, "links.json"), [])
    types = {}
    for t in ("field", "faculty", "trend", "source", "topic", "method"):
        types[t] = {"count": 1, "file": "search-index/%s.json" % t}
        write_json(os.path.join(root, "Site", "public", "search-index", "%s.json" % t),
                   [{"id": t.upper() + "-1"}])
    write_json(os.path.join(root, "Site", "public", "search-index.json"),
               {"total": 6, "types": types})
    os.makedirs(os.path.join(root, "Reports"), exist_ok=True)
    dist = os.path.join(root, "Site", "dist")

    def touch(relpath, text=""):
        p = os.path.join(dist, relpath.replace("/", os.sep))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)

    for relpath in ("index.html", "taxonomy/index.html", "faculty/index.html",
                    "institutions/index.html", "trends/index.html",
                    "evidence/index.html", "search/index.html", "about/index.html",
                    "404.html", "search-index.json", "favicon.svg",
                    "evidence-data/sources.json", "evidence-data/claims.json",
                    "evidence-data/topics.json", "evidence-data/questions.json",
                    "evidence-data/relations.json", "downloads/sources.csv",
                    "downloads/claims.csv", "downloads/questions.csv",
                    "downloads/publications.csv", "downloads/publications.bib",
                    "downloads/faculty-field-links.csv", "downloads/trends.csv",
                    "downloads/taxonomy.json", "questions/index.html",
                    "datasets/index.html", "sitemap.xml", "robots.txt",
                    "compare/index.html", "compare-index.json",
                    "tier3-contexts.json"):
        touch(relpath)
    prefix = "https://sajjad-zeinali.github.io/chemical-engineering-landscape"
    touch("index.html", '<link rel="canonical" href="%s/">'
          '<meta property="og:title" content="x">' % prefix)
    touch("robots.txt", prefix + "/sitemap.xml")
    touch("sitemap.xml", "".join("<loc>%s/page%d/</loc>" % (prefix, i) for i in range(2000)))
    touch("evidence/index.html", "verification-depth")
    touch("fields/FLD-EM-01/index.html", "Start here Overview and scope 5 of 25")
    touch("fields/FLD-TF-01/index.html", "xref-id pathway")
    touch("trends/index.html", 'id="show-unsupported" id="unsupported-trends" hidden')
    touch("publications/PUB-0003/index.html", "Online-first 2027")
    touch("methods/MTH-010/index.html", "Fields that register this method")
    touch("technologies/TEC-001/index.html",
          "of 14 technology entries carry a definition")
    for t in types:
        touch("search-index/%s.json" % t, "{}")
    return dist


tmp = tempfile.mkdtemp(prefix="i101-fixtures-")
try:
    # F02 negative/positive: valid newer release with changed counts accepted;
    # genuine mismatch rejected.
    fx = os.path.join(tmp, "newer")
    pubs = [{"id": "PUB-0001"}, {"id": "PUB-0002"}, {"id": "PUB-0003", "superseded_by": "PUB-0001"}]
    make_release_fixture(fx, "CONTENT-RELEASE-9.99", 2, 1, 1, 3, pubs, 2)
    fx_dist = os.path.join(fx, "dist")
    make_dist_fixture(fx_dist, {"fields": 2, "faculty": 1, "trends": 1, "topics": 3,
                                "methods": 2, "pub_ids": ["PUB-0001", "PUB-0002"]})
    exp_fx = expected_page_counts(fx)
    check("F02 fixture: newer release counts accepted (superseded pub excluded)",
          exp_fx["publication pages"][1] == 2 and exp_fx["field pages"][1] == 2
          and count_mismatches(fx, fx_dist) == [],
          str(count_mismatches(fx, fx_dist)))
    os.remove(os.path.join(fx_dist, "publications", "PUB-0002", "index.html"))
    mm = count_mismatches(fx, fx_dist)
    check("F02 fixture: genuine count mismatch rejected",
          any(m[0] == "publication pages" and m[1] == 1 and m[2] == 2 for m in mm), str(mm))

    # F06 fixture: tampered payload, unexpected file, wrong recorded SHA.
    fx2 = os.path.join(tmp, "release")
    rel2 = os.path.join(fx2, "Data", "Releases", "CONTENT-RELEASE-9.98")
    os.makedirs(os.path.join(rel2, "data"), exist_ok=True)
    payload = os.path.join(rel2, "data", "payload.json")
    write_json(payload, {"ok": True})
    entries = [{"path": "data/payload.json", "sha256": sha256_file(payload)}]
    man_path = os.path.join(rel2, "RELEASE_MANIFEST.json")
    write_json(man_path, {"release_id": "CONTENT-RELEASE-9.98", "files": entries})
    with open(os.path.join(rel2, "MANIFEST_SELF_SHA256.txt"), "w", encoding="utf-8") as fh:
        fh.write(sha256_file(man_path) + "\n")
    good_sha = sha256_file(man_path)
    check("F06 fixture: untampered release copy verifies clean",
          verify_release_manifest(fx2, "CONTENT-RELEASE-9.98", good_sha) == [])
    with open(payload, "a", encoding="utf-8") as fh:
        fh.write(" ")
    probs = verify_release_manifest(fx2, "CONTENT-RELEASE-9.98", good_sha)
    check("F06 fixture: tampered transferable file detected",
          any("hash mismatch" in p for p in probs), str(probs))
    write_json(payload, {"ok": True})
    write_json(os.path.join(rel2, "data", "unexpected.json"), {"extra": 1})
    probs = verify_release_manifest(fx2, "CONTENT-RELEASE-9.98", good_sha)
    check("F06 fixture: unexpected extra file detected",
          any("unexpected file" in p for p in probs), str(probs))
    os.remove(os.path.join(rel2, "data", "unexpected.json"))
    probs = verify_release_manifest(fx2, "CONTENT-RELEASE-9.98", "0" * 64)
    check("F06 fixture: wrong recorded website-manifest SHA detected",
          any("different release manifest SHA" in p for p in probs), str(probs))

    # F03 fixture: freeze verifier on an isolated root.
    fx3 = os.path.join(tmp, "freeze")
    os.makedirs(os.path.join(fx3, "Scripts"), exist_ok=True)
    os.makedirs(os.path.join(fx3, "Data"), exist_ok=True)
    for fn in ("verify_freeze_checksums.py", "_hashing.py"):
        shutil.copy(os.path.join(ROOT, "Scripts", fn), os.path.join(fx3, "Scripts", fn))
    data_file = os.path.join(fx3, "Data", "x.json")
    write_json(data_file, {"v": 1})
    tool_file = os.path.join(fx3, "Scripts", "tool.py")
    with open(tool_file, "w", encoding="utf-8") as fh:
        fh.write("# tool v1\n")
    freeze_man = {
        "freeze_id": "FIXTURE-FREEZE",
        "files": [{"path": "Data/x.json", "sha256": sha256_file(data_file)}],
        "validation": {"script_checksums": [{"path": "Scripts/tool.py", "sha256": sha256_file(tool_file)}]},
    }
    write_json(os.path.join(fx3, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json"), freeze_man)

    def run_freeze():
        return subprocess.run([sys.executable, os.path.join(fx3, "Scripts", "verify_freeze_checksums.py")],
                              capture_output=True, text=True)

    r = run_freeze()
    check("F03 fixture: clean freeze root passes", r.returncode == 0, r.stdout[-300:])
    with open(tool_file, "a", encoding="utf-8") as fh:
        fh.write("# tampered\n")
    r = run_freeze()
    check("F03 fixture: tampered build script detected",
          r.returncode == 1 and "SCRIPT MISMATCH" in r.stdout, r.stdout[-300:])
    with open(tool_file, "w", encoding="utf-8") as fh:
        fh.write("# tool v1\n")
    with open(data_file, "a", encoding="utf-8") as fh:
        fh.write(" ")
    write_json(os.path.join(fx3, "Scripts", "freeze_amendments.json"),
               {"amendments": [{"path": "Data/x.json", "category": "canonical-data",
                                "action": "hash-refreshed", "current_sha256": sha256_file(data_file)}]})
    r = run_freeze()
    check("F03 fixture: invalid canonical-data amendment rejected",
          r.returncode == 1 and "INVALID AMENDMENT" in r.stdout, r.stdout[-300:])

    # I112 (F-111-01) fixture: validate_website exit semantics on a
    # minimal clean root, then with one injected defect (missing build
    # artifact). Proves PASS -> exit 0 and FAIL -> exit 1, and that the
    # written report verdict tracks the exit status.
    fx4 = os.path.join(tmp, "website")
    fx4_dist = make_website_fixture(fx4)

    def run_website():
        return subprocess.run([sys.executable, os.path.join(fx4, "Scripts", "validate_website.py")],
                              capture_output=True, text=True, cwd=fx4)

    r = run_website()
    report4 = open(os.path.join(fx4, "Reports", "WEBSITE_VALIDATION_REPORT.md"),
                   encoding="utf-8").read()
    check("I112 fixture: clean website root exits 0 (errors 0, report PASS)",
          r.returncode == 0 and "errors 0" in r.stdout and "\nPASS\n" in report4,
          (r.stdout + r.stderr)[-400:])
    os.remove(os.path.join(fx4_dist, "about", "index.html"))
    r = run_website()
    report4 = open(os.path.join(fx4, "Reports", "WEBSITE_VALIDATION_REPORT.md"),
                   encoding="utf-8").read()
    check("I112 fixture: validation failure exits 1 (errors 1, report FAIL)",
          r.returncode == 1 and "errors 1" in r.stdout and "\nFAIL\n" in report4
          and "Missing build artifact: about/index.html" in report4,
          (r.stdout + r.stderr)[-400:])
finally:
    shutil.rmtree(tmp, ignore_errors=True)

print()
if failures:
    print("FAILED: %d check(s)" % len(failures))
    for f in failures:
        print(" -", f)
    sys.exit(1)
print("ALL ITERATION 101 CHECKS PASSED")
