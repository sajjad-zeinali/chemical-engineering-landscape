"""Repair Unicode punctuation mangled when Markdown was generated through a
Windows console pipe (em dash, en dash, ellipsis, arrow and section sign became
literal '?' characters). Run once; idempotent.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = [
    os.path.join(ROOT, "Reports", "PHASE1_COMPLETION_REPORT.md"),
    os.path.join(ROOT, "Global_Research_Taxonomy", "GLOBAL_CHE_TAXONOMY.md"),
]
REPLACEMENTS = [
    ("`UNVERIFIED`?`UNCERTAIN`", "`UNVERIFIED` → `UNCERTAIN`"),
    ("in ?8", "in §8"),
    ("A?I", "A–I"),
    ("5?10", "5–10"),
    ("01?16", "01…16"),
    (" ? ", " — "),
]

for path in FILES:
    text = open(path, encoding="utf-8").read()
    original = text
    for bad, good in REPLACEMENTS:
        text = text.replace(bad, good)
    if text != original:
        open(path, "w", encoding="utf-8").write(text)
        print("repaired", os.path.basename(path))
    else:
        print("unchanged", os.path.basename(path))
