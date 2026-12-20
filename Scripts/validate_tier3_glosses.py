#!/usr/bin/env python3
"""Iteration 55: Tier-3 contextual-explanation governance guard.

Validates Site/src/data/tier3_contextual_explanations.json separately
from the canonical 51-entry inventory (which validate_term_glosses.py
guards and which this script re-checks by subprocess, unchanged):

- stable unique TG- ids; allowed statuses only
  (approved / rejected / candidate);
- exactly the audited I55 set published: TG-001..TG-006 approved,
  TG-007..TG-010 rejected with null explanations;
- every approved entry: non-empty concise explanation (<=45 words),
  explicit field scope, source document + section that exist in the
  derived field document, anchor present in the built source page;
- normalized keys unique among approved entries;
- no leaked internal paths/working IDs in public-facing text;
- publication check on built HTML: tg3- popovers appear only in
  their scoped field pages, and rejected/candidate ids never appear.

Run: python Scripts/validate_tier3_glosses.py (after astro build)
Exit 0 = PASS; 1 = defect. Invoked from validate_website.py.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "Site", "dist")
FIELDS_DIST = os.path.join(DIST, "fields")

EXPECTED_APPROVED = {f"TG-{i:03d}" for i in range(1, 7)}
EXPECTED_REJECTED = {f"TG-{i:03d}" for i in range(7, 11)}
ALLOWED_STATUS = {"approved", "rejected", "candidate"}
LEAK_PATTERNS = ["MTH-BI-NEW", "MTH-PS-", "Data/", "Scripts/", "CORR-", ".json"]


def main():
    errors = []
    path = os.path.join(ROOT, "Site", "src", "data", "tier3_contextual_explanations.json")
    try:
        pkg = json.load(open(path, encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: tier3 inventory unreadable: {exc!r}")
        return 1
    entries = pkg.get("entries") or []
    ids = [e.get("id") for e in entries]
    if len(ids) != len(set(ids)):
        errors.append("duplicate TG ids")
    for eid in ids:
        if not re.match(r"^TG-\d{3}$", str(eid or "")):
            errors.append(f"malformed id {eid!r}")
    by_id = {e.get("id"): e for e in entries}
    approved = {i for i, e in by_id.items() if e.get("status") == "approved"}
    rejected = {i for i, e in by_id.items() if e.get("status") == "rejected"}
    if approved != EXPECTED_APPROVED:
        errors.append(f"approved set mismatch: got {sorted(approved)}")
    if rejected != EXPECTED_REJECTED:
        errors.append(f"rejected set mismatch: got {sorted(rejected)}")

    seen_keys = {}
    for e in entries:
        eid = e.get("id", "?")
        status = e.get("status")
        if status not in ALLOWED_STATUS:
            errors.append(f"{eid}: disallowed status {status!r}")
            continue
        for field in ("term", "display", "scope", "source", "limitations", "provenance", "review"):
            if field not in e:
                errors.append(f"{eid}: missing field {field}")
        expl = e.get("explanation")
        if status == "approved":
            if not expl or not str(expl).strip():
                errors.append(f"{eid}: approved but empty explanation")
            elif len(str(expl).split()) > 45:
                errors.append(f"{eid}: explanation >45 words ({len(str(expl).split())})")
            scope_fields = ((e.get("scope") or {}).get("fields") or [])
            if not scope_fields:
                errors.append(f"{eid}: approved but empty scope.fields")
            src = e.get("source") or {}
            doc = src.get("document", "")
            if not re.match(r"^FLD-[A-Z]{2}-\d{2}$", doc or ""):
                errors.append(f"{eid}: source document malformed {doc!r}")
            else:
                md = os.path.join(ROOT, "Site", "src", "content", "fields", doc + ".md")
                if not os.path.exists(md):
                    errors.append(f"{eid}: source document missing {doc}.md")
                else:
                    text = open(md, encoding="utf-8").read()
                    section = str(src.get("section") or "")
                    if section and ("## " + section) not in text and section not in text:
                        errors.append(f"{eid}: section {section!r} not found in {doc}.md")
                dist_page = os.path.join(FIELDS_DIST, doc, "index.html")
                anchor = src.get("anchor", "")
                if anchor:
                    if not os.path.exists(dist_page):
                        errors.append(f"{eid}: built source page missing for {doc}")
                    elif f'id="{anchor}"' not in open(dist_page, encoding="utf-8").read():
                        errors.append(f"{eid}: anchor #{anchor} not in built {doc} page")
            for k in e.get("keys") or []:
                nk = re.sub(r"\s+", " ", str(k).strip().lower())
                if nk in seen_keys:
                    errors.append(f"approved key {k!r} claimed by {seen_keys[nk]} and {eid}")
                seen_keys[nk] = eid
        else:
            if expl:
                errors.append(f"{eid}: status={status} but explanation present (must be null)")
        blob = " ".join([str(e.get("term", "")), str(e.get("display", "")), str(expl or "")])
        for pat in LEAK_PATTERNS:
            if pat in blob:
                errors.append(f"{eid}: leaked token {pat!r}")
                break

    # Publication check on built HTML: tg3 popovers only from approved
    # entries, only inside their scoped field pages; rejected/candidate
    # ids absent everywhere under fields/ and guides/.
    if os.path.isdir(FIELDS_DIST):
        for root, _dirs, files in os.walk(DIST):
            for fn in files:
                if not fn.endswith(".html"):
                    continue
                fpath = os.path.join(root, fn)
                rel = os.path.relpath(fpath, DIST).replace("\\", "/")
                if not (rel.startswith("fields/") or rel.startswith("guides/")):
                    continue
                html = open(fpath, encoding="utf-8", errors="ignore").read()
                for m in re.finditer(r'id="tg3-(tg-\d+)"', html):
                    tg = m.group(1).upper()
                    ent = by_id.get(tg)
                    if not ent or ent.get("status") != "approved":
                        errors.append(f"{rel}: unpublished tier3 id rendered: {tg}")
                        continue
                    page_field = rel.split("/")[1] if rel.startswith("fields/") else None
                    if page_field not in ((ent.get("scope") or {}).get("fields") or []):
                        errors.append(f"{rel}: {tg} rendered outside its scope {ent.get('scope')}")
    else:
        errors.append("dist/fields missing (astro build required)")

    # Canonical 51-entry inventory must remain intact (unchanged meaning).
    # Iteration 101 (I100-F05): --skip-term-gloss lets the website validator
    # run the canonical validator exactly once itself (it calls this script
    # via subprocess); standalone runs keep the previous behaviour.
    skip_term_gloss = "--skip-term-gloss" in sys.argv
    if not skip_term_gloss:
        canon = subprocess.run(
            [sys.executable, os.path.join(ROOT, "Scripts", "validate_term_glosses.py")],
            capture_output=True, text=True)
        if canon.returncode != 0:
            errors.append("canonical gloss validator failed: " + (canon.stdout.strip().splitlines() or [""])[0][:160])

    if errors:
        print(f"FAIL: {len(errors)} tier3 defect(s)")
        for err in errors[:20]:
            print(" -", err)
        return 1
    print(f"PASS: tier3 inventory intact ({len(approved)} approved scoped, "
          f"{len(rejected)} rejected unpublished); "
          + ("canonical 51-gloss validator skipped (caller runs it)" if skip_term_gloss
             else "canonical 51-gloss validator green"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
