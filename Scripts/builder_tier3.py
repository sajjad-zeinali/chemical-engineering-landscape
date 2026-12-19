"""Tier-3 search contexts index (Iteration 58 AUD57-05; extracted Iteration 62).

Tiny scope/anchor index over the SAME governed inventory
(Site/src/data/tier3_contextual_explanations.json, untouched): term,
matching keys, scope field/domain and source anchor only -- never the
explanation text. Search uses it for a scoped pointer note ("contextual
explanation in FLD-... ...") so snippets never present a contextual
explanation as a universal definition. Question pages read the
inventory directly at build time (server-rendered panel).
"""
import json
import os


def build_tier3_contexts(out_dir, dump_compact, field_names, release_id):
    with open(os.path.join(out_dir, "tier3_contextual_explanations.json"), encoding="utf-8") as fh:
        pkg = json.load(fh)
    ctx = []
    for te in pkg.get("entries", []):
        if te.get("status") != "approved":
            continue
        tsrc = te.get("source") or {}
        tscope = te.get("scope") or {}
        tfields = tscope.get("fields") or []
        tdoms = tscope.get("domains") or []
        tsec = str(tsrc.get("section") or "").strip()
        ctx.append({
            "id": te.get("id"), "term": te.get("term"), "display": te.get("display"),
            "keys": te.get("keys") or [],
            "scopeField": tfields[0] if tfields else None,
            "scopeFields": tfields,
            "scopeDomain": tdoms[0] if tdoms else None,
            "doc": tsrc.get("document"), "anchor": tsrc.get("anchor"),
            "sectionLetter": tsec[0:1] or None,
            "fieldName": field_names.get(tsrc.get("document", ""), tsrc.get("document", "")),
        })
    dump_compact("Site/public/tier3-contexts.json", {"release": release_id, "entries": ctx})
