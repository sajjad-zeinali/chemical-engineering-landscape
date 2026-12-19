"""Verify every authoritative file in the Phase 3 freeze manifest.

Run: python Scripts/verify_freeze_checksums.py [--strict]
Exit code 0 = all frozen files match (or are covered by a valid governance
amendment); 1 = at least one unamended discrepancy.

Iteration 62 governance: the freeze manifest intentionally mixes three
file categories. They are now reported separately, and only the two
non-canonical categories may be amended via the append-only log in
Scripts/freeze_amendments.json (the frozen manifest itself is never
edited):

  * canonical-data  -- Data/** and Global_Research_Taxonomy/**.
    NEVER amendable. Any mismatch or missing file is a hard failure.
  * frozen-report   -- Reports/** working registers captured by the
    freeze. Amendable by hash-refresh with a recorded reason.
  * build-tooling   -- validation.script_checksums (the Phase-3 build
    scripts). Amendable by hash-refresh or archival to Scripts/archive/.

An amendment is honoured only when its category matches the entry's
computed category, the action is legal for that category, and the
recorded current_sha256 matches the file's actual hash (hash-refreshed)
or the original path is absent while the archived copy exists at the
recorded new_location (archived). Anything else remains a problem and
is printed. Amendments covering canonical-data are reported as invalid.
"""
import os, json, hashlib, sys
import collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json")
AMD = os.path.join(ROOT, "Scripts", "freeze_amendments.json")
manifest = json.load(open(MAN, encoding="utf-8"))

amendments = []
if os.path.exists(AMD):
    amendments = json.load(open(AMD, encoding="utf-8")).get("amendments", [])
amd_by_path = {}
for a in amendments:
    amd_by_path.setdefault(a.get("path", ""), []).append(a)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()


def category_of(path, from_scripts=False):
    if from_scripts:
        return "build-tooling"
    if path.startswith("Data/") or path.startswith("Global_Research_Taxonomy/"):
        return "canonical-data"
    if path.startswith("Reports/"):
        return "frozen-report"
    return "canonical-data"  # strict default: unknown paths get full protection


def amendment_status(path, category, frozen_hash, orig_exists, orig_hash, is_script):
    """Return ('amended', entry) if a valid amendment covers this entry,
    ('invalid', entry) if an amendment exists but is illegal/mismatched,
    or (None, None)."""
    entries = amd_by_path.get(path) or []
    if not entries:
        return None, None
    entry = entries[-1]
    if category == "canonical-data":
        return "invalid", entry
    if entry.get("category") != category:
        return "invalid", entry
    action = entry.get("action")
    if action == "hash-refreshed":
        if category not in ("frozen-report", "build-tooling"):
            return "invalid", entry
        if orig_exists and orig_hash == entry.get("current_sha256"):
            return "amended", entry
        return "invalid", entry
    if action == "archived":
        if category != "build-tooling" or not is_script:
            return "invalid", entry
        new_loc = os.path.join(ROOT, entry.get("new_location", ""))
        if not orig_exists and os.path.exists(new_loc) and sha(new_loc) == entry.get("current_sha256"):
            return "amended", entry
        return "invalid", entry
    return "invalid", entry


ok = 0
problems = []
amended = []
cat_ok = collections.Counter()
cat_amended = collections.Counter()

for f in manifest.get("files", []):
    path = f["path"]
    cat = category_of(path)
    p = os.path.join(ROOT, path)
    exists = os.path.exists(p)
    actual = sha(p) if exists else None
    if exists and actual == f["sha256"]:
        ok += 1
        cat_ok[cat] += 1
        continue
    status, entry = amendment_status(path, cat, f["sha256"], exists, actual, False)
    if status == "amended":
        amended.append("%s (%s, %s)" % (path, cat, entry.get("action")))
        cat_amended[cat] += 1
    elif status == "invalid":
        problems.append("INVALID AMENDMENT %s (category=%s action=%s)" % (path, cat, entry.get("action")))
    elif not exists:
        problems.append("MISSING %s [%s]" % (path, cat))
    else:
        problems.append("MISMATCH %s expected=%s actual=%s [%s]" % (path, f["sha256"][:16], actual[:16], cat))

for s in manifest.get("validation", {}).get("script_checksums", []):
    path = s["path"]
    cat = "build-tooling"
    p = os.path.join(ROOT, path)
    exists = os.path.exists(p)
    actual = sha(p) if exists else None
    if exists and actual == s["sha256"]:
        ok += 1
        cat_ok[cat] += 1
        continue
    status, entry = amendment_status(path, cat, s["sha256"], exists, actual, True)
    if status == "amended":
        amended.append("%s (%s, %s)" % (path, cat, entry.get("action")))
        cat_amended[cat] += 1
    elif status == "invalid":
        problems.append("INVALID AMENDMENT %s (category=%s action=%s)" % (path, cat, entry.get("action")))
    elif not exists:
        problems.append("MISSING SCRIPT %s [%s]" % (path, cat))
    else:
        problems.append("SCRIPT MISMATCH %s [%s]" % (path, cat))

print("freeze_id:", manifest.get("freeze_id"))
print("verified:", ok, "amended:", len(amended), "problems:", len(problems))
for cat in sorted(set(cat_ok) | set(cat_amended)):
    print("  category %-15s verified=%d amended=%d" % (cat, cat_ok.get(cat, 0), cat_amended.get(cat, 0)))
for a in amended:
    print("  AMENDED", a)
for p in problems[:50]:
    print(" ", p)
if problems:
    print("STOP: authoritative input differs from frozen state. Do not proceed with data integration.")
    sys.exit(1)
print("PASS: all authoritative inputs match the frozen checksums or valid governance amendments.")
