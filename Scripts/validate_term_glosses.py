#!/usr/bin/env python3
"""Iteration 54: approved gloss inventory guard.

Verifies the builder-derived Site/src/data/term_glosses.json against
the Iteration 53 audited approved set:

- exactly the approved entries (51 from Iteration 53, extended to 70
  in Iteration 74 when the 19 formerly excluded records received
  complete definitions from field-document evidence, and to 74 in
  Iteration 88 when MTH-057..060 were registered from existing claim
  evidence under the DIF-C2 hybrid remediation);
- none of the excluded records (currently none) is published;
- SHA-256 fingerprint over the canonical entries JSON — any wording
  or key change fails here and requires an intentional re-audit,
  after which EXPECTED_FINGERPRINT is regenerated (see below) and
  the change is recorded in the iteration report;
- unique normalized keys across entries; non-empty, well-formed
  glosses (10-60 words, sentence-final period, no citation markers);
- no leaked internal working IDs, file paths or audit codes;
- every href resolves to a generated vocabulary record page in
  Site/dist.

Updating the expected set (intentional review only):
1. Re-run the I53 classification/audit on the new release evidence.
2. Regenerate term_glosses.json via Scripts/build_website_data.py.
3. Recompute the fingerprint:
     hashlib.sha256(json.dumps(entries, sort_keys=True,
       separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()
4. Update EXPECTED_IDS / EXCLUDED_IDS / EXPECTED_FINGERPRINT here
   and record the change in the iteration report.

Run: python Scripts/validate_term_glosses.py
Exit 0 = PASS; 1 = inventory defect (printed). Read-only.
Also invoked from Scripts/validate_website.py.
"""
import json
import os
import re
import sys

from _hashing import sha256_bytes  # Iteration 119 (B-01): shared helper

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "Site", "dist")

EXPECTED_IDS = {
    *(f"MTH-{i:03d}" for i in range(1, 67)),
    *(f"TEC-{i:03d}" for i in range(1, 15)),
}
# Iteration 74: the 19 formerly excluded records (MTH-035..MTH-051, MTH-053,
# MTH-055) received complete definitions (>=15 words) from field-document
# evidence; all 70 vocabulary records now publish a gloss. Excluded set empty.
# Iteration 88: MTH-057..060 registered from existing claim evidence
# (DIF-C2 hybrid); all 74 vocabulary records publish a gloss.
EXCLUDED_IDS = set()
# SHA-256 of json.dumps(entries, sort_keys=True, separators=(",", ":"),
# ensure_ascii=False) over the 80 entries (I53 51 + I74 19 + I88 4 + 1.12/R-23 6).
# Regenerated for CONTENT-RELEASE-1.12 by the procedure in the module docstring
# (TEC-002 definition harmonised; MTH-061..066 registered).
EXPECTED_FINGERPRINT = "6afda9e39ff5b61139832632e73b67ad24e9360dc6187a7cb7c22a9ab195ed30"

LEAK_PATTERNS = ["MTH-BI-NEW", "MTH-PS-", "MTH-EM-", "Data/", "Scripts/",
                 "CORR-", "AUD", ".json", "taxonomy/"]


def main():
    errors = []
    path = os.path.join(ROOT, "Site", "src", "data", "term_glosses.json")
    try:
        pkg = json.load(open(path, encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: term_glosses.json unreadable: {exc!r}")
        return 1
    entries = pkg.get("entries")
    if not isinstance(entries, list):
        print("FAIL: term_glosses.json has no entries list")
        return 1

    ids = [e.get("id") for e in entries]
    if len(ids) != len(set(ids)):
        errors.append("duplicate entry ids")
    if set(ids) != EXPECTED_IDS:
        missing = sorted(EXPECTED_IDS - set(ids))
        unexpected = sorted(set(ids) - EXPECTED_IDS)
        if missing:
            errors.append(f"missing approved entries: {missing}")
        if unexpected:
            errors.append(f"unexpected entries: {unexpected}")
    leaked_excluded = sorted(set(ids) & EXCLUDED_IDS)
    if leaked_excluded:
        errors.append(f"excluded records published: {leaked_excluded}")

    canon = json.dumps(entries, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    fingerprint = sha256_bytes(canon.encode("utf-8"))
    if fingerprint != EXPECTED_FINGERPRINT:
        errors.append(
            "entries fingerprint mismatch (wording/keys changed; "
            "intentional re-audit required before updating "
            "EXPECTED_FINGERPRINT): %s" % fingerprint)

    if not str(pkg.get("release_id", "")).startswith("CONTENT-RELEASE-"):
        errors.append(f"release_id missing/unexpected: {pkg.get('release_id')!r}")

    seen_keys = {}
    for e in entries:
        eid = e.get("id", "?")
        term, gloss, href = e.get("term", ""), e.get("gloss", ""), e.get("href", "")
        if not term or not isinstance(gloss, str) or not gloss.strip():
            errors.append(f"{eid}: empty term/gloss")
            continue
        words = gloss.split()
        if not (10 <= len(words) <= 60):
            errors.append(f"{eid}: gloss word count {len(words)} outside 10..60")
        if not gloss.rstrip().endswith("."):
            errors.append(f"{eid}: gloss does not end with a period")
        if "[" in gloss or "]" in gloss:
            errors.append(f"{eid}: gloss contains citation-marker brackets")
        blob = gloss + " " + " ".join(e.get("keys") or [])
        for pat in LEAK_PATTERNS:
            if pat in blob:
                errors.append(f"{eid}: leaked internal token {pat!r} in gloss/keys")
                break
        exp_href = ("methods/" if eid.startswith("MTH-") else "technologies/") + eid + "/"
        if href != exp_href:
            errors.append(f"{eid}: href {href!r} != expected {exp_href!r}")
        elif not os.path.exists(os.path.join(DIST, href, "index.html")):
            errors.append(f"{eid}: destination page missing in dist: {href}")
        keys = e.get("keys") or []
        if not keys:
            errors.append(f"{eid}: no keys")
        for k in keys:
            nk = re.sub(r"\s+", " ", str(k).strip().lower())
            if len(nk) < 3:
                errors.append(f"{eid}: key too short {k!r}")
            if nk in seen_keys:
                errors.append(f"key {k!r} claimed by both {seen_keys[nk]} and {eid}")
            seen_keys[nk] = eid

    if errors:
        print(f"FAIL: {len(errors)} term-gloss defect(s); fingerprint={fingerprint}")
        for err in errors[:20]:
            print(" -", err)
        return 1
    print(f"PASS: {len(entries)} approved glosses intact; "
          f"fingerprint={fingerprint[:16]}…; destinations resolve in dist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
