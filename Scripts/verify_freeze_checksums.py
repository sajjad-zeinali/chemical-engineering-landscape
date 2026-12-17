"""Verify every authoritative file in the Phase 3 freeze manifest.

Run: python Scripts/verify_freeze_checksums.py [--strict]
Exit code 0 = all frozen files match; 1 = at least one discrepancy.
"""
import os, json, hashlib, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = os.path.join(ROOT, "Data", "PHASE3_DATA_FREEZE_MANIFEST.json")
manifest = json.load(open(MAN, encoding="utf-8"))

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()

ok, problems = 0, []
for f in manifest.get("files", []):
    p = os.path.join(ROOT, f["path"])
    if not os.path.exists(p):
        problems.append("MISSING " + f["path"]); continue
    actual = sha(p)
    if actual != f["sha256"]:
        problems.append("MISMATCH %s expected=%s actual=%s" % (f["path"], f["sha256"][:16], actual[:16]))
    else:
        ok += 1
for s in manifest.get("validation", {}).get("script_checksums", []):
    p = os.path.join(ROOT, s["path"])
    if not os.path.exists(p):
        problems.append("MISSING SCRIPT " + s["path"]); continue
    if sha(p) != s["sha256"]:
        problems.append("SCRIPT MISMATCH " + s["path"])
    else:
        ok += 1
print("freeze_id:", manifest.get("freeze_id"))
print("verified:", ok, "problems:", len(problems))
for p in problems[:50]: print(" ", p)
if problems:
    print("STOP: authoritative input differs from frozen state. Do not proceed with data integration.")
    sys.exit(1)
print("PASS: all authoritative inputs match the frozen checksums.")
