"""Normalize inline claim markers in all field documents.

The site's evidence drawer resolves exactly `[CLM-XX#####]`. Earlier prose used
comma-separated groups, trailing words inside brackets, mixed CLM/SRC brackets,
and a few four-digit IDs. This script converts those into one canonical marker
per claim while preserving the surrounding meaning. Idempotent.
Run: python Scripts/normalize_claim_markers.py
"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLD = os.path.join(ROOT, "Global_Research_Taxonomy", "fields")

def pad_four_digit(m):
    return "[CLM-%s0%s" % (m.group(1), m.group(2))

def split_group(m):
    inner = m.group(1)
    claims = re.findall(r"CLM-[A-Z]{2}\d{5}", inner)
    sources = re.findall(r"SRC-[A-Z]{2}\d{4}", inner)
    remainder = inner
    for token in claims + sources:
        remainder = remainder.replace(token, " ")
    note = re.sub(r"[\s,;:]+", " ", remainder).strip(" .,;:-")
    out = "".join("[%s]" % c for c in claims)
    if sources:
        out += " (" + ", ".join(sources) + ")"
    if note:
        out += " (" + note + ")"
    return out

changed = 0
for path in sorted(glob.glob(os.path.join(FLD, "FLD-*.md"))):
    text = open(path, encoding="utf-8").read()
    original = text
    # 1. four-digit IDs inside a bracket
    text = re.sub(r"\[CLM-([A-Z]{2})(\d{4})\]", pad_four_digit, text)
    text = re.sub(r"\bCLM-([A-Z]{2})(\d{4})\b", lambda m: "CLM-%s0%s" % (m.group(1), m.group(2)), text)
    # 2. any bracket containing a claim ID that is not a single canonical marker
    text = re.sub(r"\[([^\]\n]*CLM-[^\]\n]*)\]", split_group, text)
    if text != original:
        open(path, "w", encoding="utf-8").write(text)
        changed += 1
        print("normalized", os.path.basename(path))
print("documents changed:", changed)
