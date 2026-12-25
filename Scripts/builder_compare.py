"""Shortlist comparison index builder (Iteration 56; extracted Iteration 62).

See the section comment inside build_compare_index for the full contract:
one compact entry per shortlistable record, built ONLY from the derived
public data (Site/src/data/*.json) -- the same values the record pages
render -- so the comparison view can never drift from the pages it links
to. No record is scored, ranked or recommended, and no text is authored
here: every excerpt is the record's own recorded wording with citation
brackets removed, capped, with the full text on the record page.
"""
import collections
import json
import os
import re

from builder_text import _md_section, _prose_from_markdown


def build_compare_index(out_dir, dump_compact, release_id, fields_md_dir):
    # --- Iteration 56: shortlist comparison index (Site/public/compare-index.json) ---
    # One compact entry per shortlistable record (field, subfield, method,
    # technology, topic, question), built ONLY from the derived public data
    # dumped above (Site/src/data/*.json) -- the same values the record pages
    # render -- so the comparison view can never drift from the pages it links
    # to. Direct definition/scope text, registered relations, document-named
    # (unregistered) mentions, parent-field context and recorded counts are
    # kept in separate fields; the client renders them with those labels and
    # plain status words. No record is scored, ranked or recommended, and no
    # text is authored here: every excerpt is the record's own recorded wording
    # with citation brackets removed, capped, with the full text on the record
    # page. Statuses travel as codes; plain labels are a presentation-layer
    # mapping in the compare page (same pattern as Search).
    def _cmp_load(name):
        with open(os.path.join(out_dir, name), encoding="utf-8") as fh:
            return json.load(fh)


    def _cmp_text(t, limit=360):
        s = re.sub(r"\[(?:CLM|SRC|QST)-[^\]]+\]", " ", str(t or ""))
        # Same presentation-vocabulary layer as _public_body (Iteration 50):
        # machine tokens embedded in prose read in plain words here.
        s = s.replace("NO_CITABLE_DATA_FOUND", "no citable data in the consulted sources")
        s = re.sub(r"\bPARTLY_ADDRESSED\b", "partly addressed", s)
        s = " ".join(s.split())
        if len(s) > limit:
            s = s[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"
        return s


    def _cmp_first_sentences(t, count=2, limit=360):
        s = re.sub(r"\[(?:CLM|SRC|QST)-[^\]]+\]", " ", str(t or ""))
        s = s.replace("NO_CITABLE_DATA_FOUND", "no citable data in the consulted sources")
        s = re.sub(r"\bPARTLY_ADDRESSED\b", "partly addressed", s)
        s = " ".join(s.split())
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"])", s)
        out = " ".join(parts[:count]).strip()
        if len(out) > limit:
            out = out[:limit].rsplit(" ", 1)[0].rstrip(" ,;:") + "\u2026"
        return out


    def _cmp_item(rid, title, href):
        return {"id": rid, "title": title, "href": href}


    _cf = _cmp_load("fields.json")
    _cdom = {d["id"]: d.get("name", d["id"]) for d in _cmp_load("domains.json")}
    _cfield = {f["id"]: f for f in _cf}
    _cstatus = _cmp_load("field_status.json")
    _cguides = _cmp_load("field_guides.json")
    _cscopes = _cmp_load("subfield_scopes.json")
    # Iteration 154 (F-09 Stage 3B): migrated subfields (consolidated +
    # retired, builder registry in subfield_migration.json) are no longer
    # independent comparison records. Absent registry = pre-migration
    # behaviour; present-but-corrupt must fail loudly (as _cedu above).
    try:
        _cmig = _cmp_load("subfield_migration.json")
    except FileNotFoundError:
        _cmig = {}
    _cmigrated = set(_cmig.get("migrated") or ((_cmig.get("consolidated") or []) + (_cmig.get("retired") or [])))
    _ctopics = _cmp_load("topics.json")
    _ctopic = {t["id"]: t for t in _ctopics}
    _cquestions = _cmp_load("questions.json")
    _cclaims = _cmp_load("claims.json")
    _caudit = _cmp_load("audit_semantics.json")
    _cclaim_status = _caudit.get("claim_audit_status") or {}
    _csources = {s["id"]: s for s in _cmp_load("sources.json")}
    _cvocab = _cmp_load("vocab.json")
    _cmethods = _cvocab.get("methods", [])
    _ctechs = _cvocab.get("technologies", [])
    _cmethod = {m["id"]: m for m in _cmethods}
    _ctech = {m["id"]: m for m in _ctechs}
    _capps = {a["id"]: a.get("name", a["id"]) for a in _cvocab.get("applications", [])}
    _cfaculty = {f["id"]: f for f in _cmp_load("faculty.json")}
    _clinks_by_field = collections.defaultdict(list)
    for _l in _cmp_load("links.json"):
        _clinks_by_field[_l["field_id"]].append(_l)
    _crels = _cmp_load("relations.json")
    _cedu = {}
    try:
        _cedu = {e["id"]: e for e in _cmp_load("educational-layer-1.2.json").get("entries", [])}
    except FileNotFoundError:
        # Absent package = no educational enrichment (documented builder
        # behaviour). A present-but-corrupt file must fail loudly instead
        # of silently degrading the compare index (Iteration 84).
        _cedu = {}
    _cclaims_by_target = collections.defaultdict(list)
    for _c in _cclaims:
        _cclaims_by_target[_c.get("target_id", "")].append(_c)
    _cquestions_by_topic = collections.defaultdict(list)
    for _q in _cquestions:
        _cquestions_by_topic[_q.get("topic_id", "")].append(_q)
    _ctopics_by_field = collections.defaultdict(list)
    for _t in _ctopics:
        _ctopics_by_field[_t.get("field_id", "")].append(_t)


    def _cmp_src_items(ids, cap=4):
        out, seen = [], set()
        for sid in ids:
            if sid in seen or sid not in _csources:
                continue
            seen.add(sid)
            out.append(_cmp_item(sid, _csources[sid].get("title", sid), "sources/" + sid + "/"))
            if len(out) >= cap:
                break
        return out


    def _cmp_claim_rows(claim_list, cap=3):
        out = []
        for c in claim_list[:cap]:
            out.append({"id": c["id"], "title": _cmp_text(c.get("statement", ""), 150),
                        "statusCode": _cclaim_status.get(c["id"], "") or None,
                        "href": "claims/" + c["id"] + "/"})
        return out


    def _cmp_status_counts(claim_list):
        counts = {}
        for c in claim_list:
            code = _cclaim_status.get(c["id"])
            if code:
                counts[code] = counts.get(code, 0) + 1
        return counts


    def _cmp_field_questions(fid):
        tids = {t["id"] for t in _ctopics_by_field.get(fid, [])}
        return [q for q in _cquestions if q.get("topic_id") in tids]


    def _cmp_q_items(qs, cap=6):
        return [{"id": q["id"], "title": q.get("statement", ""),
                 "statusCode": q.get("status") or None,
                 "href": "questions/" + q["id"] + "/"} for q in qs[:cap]]


    def _cmp_guide_items(rows, kind, cap=8):
        # Iteration 61 (AUD60-05): carry the guide row's own recorded detail
        # (definition gloss) as the item note, so comparison method/technique
        # names are not bare labels. Text is the record's own wording only.
        route = "methods/" if kind == "method" else "technologies/"
        out = []
        for r in (rows or [])[:cap]:
            it = _cmp_item(r["id"], r.get("name", r["id"]), route + r["id"] + "/")
            note = _cmp_first_sentences(r.get("detail") or "", 1, 150)
            if note:
                it["note"] = note
            out.append(it)
        return out


    def _cmp_id_items(ids, lookup, route, cap=8):
        out = []
        for i in (ids or [])[:cap]:
            rec = lookup.get(i, {})
            it = _cmp_item(i, rec.get("name", i), route + i + "/")
            note = _cmp_first_sentences(rec.get("definition") or rec.get("description") or "", 1, 150)
            if note:
                it["note"] = note
            out.append(it)
        return out


    # Iteration 84: _cmp_apps_for is a pure function of _crels/_capps but
    # was re-scanning all relations on every call (855 calls for 67 field
    # ids, incl. twice per field record). Cache per frozenset of fids;
    # callers only slice/len() the result, and a list copy is returned.
    _cmp_apps_cache = {}

    def _cmp_apps_for(fids):
        key = frozenset(fids)
        hit = _cmp_apps_cache.get(key)
        if hit is not None:
            return list(hit)
        out, seen = [], set()
        for r in _crels:
            if r.get("relation") == "serves_application" and r.get("from_id") in fids:
                aid = r.get("to_id", "")
                if aid and aid not in seen:
                    seen.add(aid)
                    out.append(_cmp_item(aid, _capps.get(aid, aid), "applications/#" + aid))
        _cmp_apps_cache[key] = out
        return list(out)


    def _cmp_researchers_direct(fid, cap=8):
        rows = _clinks_by_field.get(fid, [])
        by_tier = {}
        for l in rows:
            by_tier[l.get("tier", "")] = by_tier.get(l.get("tier", ""), 0) + 1
        named = []
        for l in rows:
            p = _cfaculty.get(l["faculty_id"])
            if p:
                named.append({"id": p["id"], "title": p.get("name", p["id"]),
                              "href": "faculty/" + p["id"] + "/", "tierCode": l.get("tier") or None})
        named.sort(key=lambda x: x["title"].lower())
        return {"mode": "direct", "total": len(rows), "byTier": by_tier, "items": named[:cap]}


    def _cmp_researchers_parent(fid):
        rows = _clinks_by_field.get(fid, [])
        return {"mode": "parent", "total": len(rows), "byTier": {}, "items": []}


    def _cmp_empty_rel():
        return {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0,
                "parent": [], "parentTotal": 0}


    # Iteration 84: same pure-per-field result was rebuilt for every
    # topic/question record (721 calls for 67 fields). Cache per fid;
    # records already share one such dict across sibling subfields, and
    # no caller mutates the returned dict.
    _cmp_parent_rel_cache = {}

    def _cmp_parent_rel(fid):
        hit = _cmp_parent_rel_cache.get(fid)
        if hit is not None:
            return hit
        g = _cguides.get(fid) or {}
        rel = _cmp_empty_rel()
        rel["parent"] = _cmp_guide_items(g.get("methods"), "method", 6)
        rel["parentTotal"] = int(g.get("registered_method_count") or len(g.get("methods") or []))
        _cmp_parent_rel_cache[fid] = rel
        return rel


    _cmp_records = {}

    for _f in _cf:
        _fid = _f["id"]
        _g = _cguides.get(_fid) or {}
        _dom_id = _f.get("domain_id", "")
        _subs = _f.get("indicative_subfields") or []
        _sub_ids = [s["id"] for s in _subs]
        _direct = list(_cclaims_by_target.get(_fid, []))
        _subclaims = [c for sid in _sub_ids for c in _cclaims_by_target.get(sid, [])]
        _linked = _direct + _subclaims
        _src_ids = []
        for _c in _linked:
            for _s in _c.get("source_ids") or []:
                if _s not in _src_ids:
                    _src_ids.append(_s)
        _beginner = ((_g.get("beginner_summary") or {}).get("text") or "")
        _covers_text = _cmp_first_sentences(_beginner, 2, 360)
        _covers_kind = "sectionA" if _covers_text else "scopeDesign"
        if not _covers_text:
            _covers_text = _cmp_text(_f.get("scope_design", ""), 360)
        _rels_m = _cmp_empty_rel()
        _rels_m["registered"] = _cmp_guide_items(_g.get("methods"), "method", 8)
        _rels_m["registeredTotal"] = int(_g.get("registered_method_count") or len(_g.get("methods") or []))
        _rels_m["docOnly"] = _cmp_id_items(_g.get("doc_methods_unregistered"), _cmethod, "methods/", 8)
        _rels_m["docOnlyTotal"] = len(_g.get("doc_methods_unregistered") or [])
        _rels_t = _cmp_empty_rel()
        _rels_t["registered"] = _cmp_guide_items(_g.get("technologies"), "technology", 8)
        _rels_t["registeredTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
        _rels_t["docOnly"] = _cmp_id_items(_g.get("doc_technologies_unregistered"), _ctech, "technologies/", 8)
        _rels_t["docOnlyTotal"] = len(_g.get("doc_technologies_unregistered") or [])
        _fqs = _cmp_field_questions(_fid)
        _ftopics = _ctopics_by_field.get(_fid, [])
        _trends = []
        for _tr in (_g.get("trends") or [])[:5]:
            _trends.append({"id": _tr["id"], "title": _tr.get("title", _tr["id"]),
                            "statusCode": ((_g.get("trend_classifications") or {}).get(_tr["id"])) or None,
                            "href": "trends/" + _tr["id"] + "/"})
        _rel_fields, _seen_rf = [], set()
        for _r in _crels:
            if _r.get("relation") == "related_to" and _r.get("from_id") == _fid and str(_r.get("to_id", "")).startswith("FLD-"):
                _o = _r["to_id"]
                if _o not in _seen_rf and _o in _cfield:
                    _seen_rf.add(_o)
                    _rel_fields.append(_cmp_item(_o, _cfield[_o].get("name", _o), "fields/" + _o + "/"))
        # Iteration 61 (AUD60-02/AUD60-06): headline §F applications and §G
        # limitations excerpts, taken verbatim (prose-cleaned) from the field's
        # own release document -- the same helpers that build the beginner
        # summary. No text is authored here; excerpts are capped and the full
        # sections remain on the record page. Fields whose document lacks a
        # usable section keep None and the client shows its honest no-data text.
        _cmp_doc_text = ""
        _cmp_doc_path = os.path.join(fields_md_dir, _fid + ".md")
        if os.path.exists(_cmp_doc_path):
            with open(_cmp_doc_path, encoding="utf-8") as _fh:
                _cmp_doc_text = _fh.read()
        _cmp_app_text = _cmp_first_sentences(_prose_from_markdown(_md_section(_cmp_doc_text, "F")), 2, 360) or None
        _cmp_lim_text = _cmp_first_sentences(_prose_from_markdown(_md_section(_cmp_doc_text, "G")), 2, 360) or None
        _cmp_records[_fid] = {
            "id": _fid, "type": "field", "title": _f.get("name", _fid), "href": "fields/" + _fid + "/",
            "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
            "parentField": None, "parentTopic": None, "kindCode": None,
            "docStatusCode": _cstatus.get(_fid) or None, "questionStatusCode": None,
            "covers": {"kind": _covers_kind, "text": _covers_text, "note": _cmp_text(_f.get("scope_design", ""), 200) or None},
            "purpose": None, "limitationsText": _cmp_lim_text, "explanationKind": None, "applicationsText": _cmp_app_text,
            "evidence": {"directClaims": len(_direct), "subfieldClaims": len(_subclaims),
                         "linkedClaims": len(_linked), "linkedSources": len(_src_ids),
                         "statusCounts": _cmp_status_counts(_linked)},
            "researchers": _cmp_researchers_direct(_fid),
            "methods": _rels_m, "technologies": _rels_t,
            "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
            "topics": {"items": [_cmp_item(t["id"], t.get("name") or t["id"], "topics/" + t["id"] + "/") for t in _ftopics[:6]],
                       "mode": "direct", "total": len(_ftopics)},
            "questions": {"items": _cmp_q_items(_fqs, 6), "mode": "direct", "total": len(_fqs)},
            "applications": {"items": _cmp_apps_for({_fid})[:8], "mode": "direct",
                             "total": len(_cmp_apps_for({_fid}))},
            "trends": {"items": _trends, "total": int(_g.get("trend_count") or len(_trends))},
            "relatedFields": {"items": _rel_fields[:6], "total": len(_rel_fields)},
            "claimsSample": _cmp_claim_rows(_linked, 3),
            "sources": {"items": _cmp_src_items(_src_ids, 4), "total": len(_src_ids)},
        }

    for _f in _cf:
        _fid = _f["id"]
        _g = _cguides.get(_fid) or {}
        _dom_id = _f.get("domain_id", "")
        _parent = {"id": _fid, "title": _f.get("name", _fid), "href": "fields/" + _fid + "/"}
        _parent_methods = _cmp_parent_rel(_fid)
        _parent_techs = _cmp_empty_rel()
        _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
        _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
        _parent_questions = _cmp_field_questions(_fid)
        _parent_topics = _ctopics_by_field.get(_fid, [])
        _parent_apps = _cmp_apps_for({_fid})
        for _s in (_f.get("indicative_subfields") or []):
            _sid = _s["id"]
            if _sid in _cmigrated:
                continue
            _direct = list(_cclaims_by_target.get(_sid, []))
            _src_ids = []
            for _c in _direct:
                for _x in _c.get("source_ids") or []:
                    if _x not in _src_ids:
                        _src_ids.append(_x)
            _siblings = [o for o in (_f.get("indicative_subfields") or []) if o["id"] != _sid and o["id"] not in _cmigrated]
            _scope = _cmp_text(_cscopes.get(_sid, ""), 360)
            _cmp_records[_sid] = {
                "id": _sid, "type": "subfield", "title": _s.get("name", _sid), "href": "subfields/" + _sid + "/",
                "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
                "parentField": _parent, "parentTopic": None, "kindCode": None,
                "docStatusCode": None, "questionStatusCode": None,
                "covers": {"kind": "sectionC" if _scope else "none", "text": _scope, "note": None},
                "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
                "evidence": {"directClaims": len(_direct), "directSources": len(_src_ids),
                             "statusCounts": _cmp_status_counts(_direct)},
                "researchers": _cmp_researchers_parent(_fid),
                "methods": _parent_methods, "technologies": _parent_techs,
                "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
                "topics": {"items": [_cmp_item(t["id"], t.get("name") or t["id"], "topics/" + t["id"] + "/") for t in _parent_topics[:6]],
                           "mode": "parent", "total": len(_parent_topics)},
                "questions": {"items": _cmp_q_items(_parent_questions, 4), "mode": "parent",
                              "total": len(_parent_questions)},
                "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
                "trends": {"items": [], "total": 0},
                "relatedFields": {"items": [], "total": 0},
                "claimsSample": _cmp_claim_rows(_direct, 4),
                "sources": {"items": _cmp_src_items(_src_ids, 4), "total": len(_src_ids)},
                "siblings": {"items": [_cmp_item(o["id"], o.get("name", o["id"]), "subfields/" + o["id"] + "/") for o in _siblings[:6]],
                             "total": len(_siblings)},
            }

    _CMP_FRAGMENT_LEDE = {"MTH-051", "MTH-052", "MTH-053", "MTH-055"}


    def _cmp_vocab_record(_rec, _kind):
        _route = "methods/" if _kind == "method" else "technologies/"
        _edu = _cedu.get(_rec["id"])
        _vocab_edu = _rec.get("educational") if not _edu else None
        _purpose_src = (_edu or {}).get("engineering_purpose") if _edu else ((_vocab_edu or {}).get("engineering_purpose"))
        _purpose_kind = None
        if _edu:
            _purpose_kind = "fragment" if _edu.get("education_status") == "fragment_draft" else "educational"
        elif _vocab_edu:
            _purpose_kind = "vocabulary"
        _expl = None
        if _edu:
            _expl = "fragment" if _edu.get("education_status") == "fragment_draft" else "promoted"
        elif _vocab_edu:
            _expl = "vocabulary"
        _def = _cmp_text(_rec.get("definition", ""), 600)
        _def_words = len(_def.split())
        if _kind == "method" and _rec["id"] in _CMP_FRAGMENT_LEDE and _edu:
            _covers = {"kind": "fragmentScope", "text": _cmp_first_sentences(_edu.get("educational_explanation", ""), 1, 360), "note": None}
        elif _def_words >= 10:
            _covers = {"kind": "definition", "text": _def, "note": None}
        elif _def:
            _covers = {"kind": "scopePhrase", "text": _def, "note": None}
        else:
            _covers = {"kind": "none", "text": "", "note": None}
        _lim_src = (_edu or {}).get("limitations") if _edu else ((_vocab_edu or {}).get("limitations"))
        _app_src = (_edu or {}).get("applications_display") if _edu else ((_vocab_edu or {}).get("applications"))
        # Iteration 96 (I95-F06): registering fields are typed relations
        # only (uses_method / employs_technology), matching the field-page
        # registered lists; related_to edges to this record are not usage.
        _exp_rel = "uses_method" if _kind == "method" else "employs_technology"
        _reg_fields = sorted({r["from_id"] for r in _crels
                              if r.get("relation") == _exp_rel and r.get("to_id") == _rec["id"] and str(r.get("from_id", "")).startswith("FLD-")})
        _reg_items = []
        for _fid2 in _reg_fields:
            _ff = _cfield.get(_fid2)
            if _ff:
                _reg_items.append({"id": _fid2, "title": _ff.get("name", _fid2),
                                   "href": "fields/" + _fid2 + "/",
                                   "note": _cdom.get(_ff.get("domain_id", ""), "") or None})
        _reg_items.sort(key=lambda x: x["title"].lower())
        _guide_key = "doc_methods" if _kind == "method" else "doc_technologies"
        _doc_fields = []
        for _fid3, _gg in _cguides.items():
            if any(m.get("id") == _rec["id"] for m in (_gg.get(_guide_key) or [])) and _fid3 not in _reg_fields:
                _ff = _cfield.get(_fid3)
                if _ff:
                    _doc_fields.append({"id": _fid3, "title": _ff.get("name", _fid3),
                                        "href": "fields/" + _fid3 + "/",
                                        "note": _cdom.get(_ff.get("domain_id", ""), "") or None})
        _doc_fields.sort(key=lambda x: x["title"].lower())
        _purpose_text = _cmp_text(_purpose_src, 360) if _purpose_src else ""
        return {
            "id": _rec["id"], "type": _kind, "title": _rec.get("name", _rec["id"]),
            "href": _route + _rec["id"] + "/",
            "domain": None, "parentField": None, "parentTopic": None,
            "kindCode": _rec.get("kind") or None,
            "docStatusCode": None, "questionStatusCode": None,
            "covers": _covers,
            "purpose": {"kind": _purpose_kind, "text": _purpose_text} if _purpose_text else None,
            "limitationsText": _cmp_text(_lim_src, 360) or None,
            "explanationKind": _expl,
            "applicationsText": _cmp_text(_app_src, 360) or None,
            "evidence": {"vocabSources": len(_rec.get("source_ids") or []),
                         "registeringFields": len(_reg_items), "docOnlyFields": len(_doc_fields)},
            "researchers": {"mode": "viaFields", "total": None, "byTier": {}, "items": []},
            "methods": _cmp_empty_rel(), "technologies": _cmp_empty_rel(),
            "registeringFields": {"registered": _reg_items[:8], "registeredTotal": len(_reg_items),
                                  "docOnly": _doc_fields[:8], "docOnlyTotal": len(_doc_fields)},
            "topics": {"items": [], "mode": None, "total": 0},
            "questions": {"items": [], "mode": None, "total": 0},
            "applications": {"items": [], "mode": None, "total": 0},
            "trends": {"items": [], "total": 0},
            "relatedFields": {"items": [], "total": 0},
            "claimsSample": [],
            "sources": {"items": _cmp_src_items(_rec.get("source_ids") or [], 4),
                        "total": len(_rec.get("source_ids") or [])},
        }


    for _m in _cmethods:
        _cmp_records[_m["id"]] = _cmp_vocab_record(_m, "method")
    for _m in _ctechs:
        _cmp_records[_m["id"]] = _cmp_vocab_record(_m, "technology")

    for _t in _ctopics:
        _tid = _t["id"]
        _fid = _t.get("field_id", "")
        _ff = _cfield.get(_fid) or {}
        _dom_id = _ff.get("domain_id", "")
        _g = _cguides.get(_fid) or {}
        _tclaims = list(_cclaims_by_target.get(_tid, []))
        _tqs = _cquestions_by_topic.get(_tid, [])
        _siblings = [o for o in _ctopics_by_field.get(_fid, []) if o["id"] != _tid]
        _parent_methods = _cmp_parent_rel(_fid)
        _parent_techs = _cmp_empty_rel()
        _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
        _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
        _parent_apps = _cmp_apps_for({_fid}) if _fid else []
        _desc_text = _cmp_text(_t.get("description", ""), 600)
        _cmp_records[_tid] = {
            "id": _tid, "type": "topic", "title": _t.get("name") or _tid, "href": "topics/" + _tid + "/",
            "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
            "parentField": {"id": _fid, "title": _ff.get("name", _fid), "href": "fields/" + _fid + "/"} if _fid in _cfield else None,
            "parentTopic": None, "kindCode": None,
            "docStatusCode": None, "questionStatusCode": None,
            "covers": {"kind": "description" if _desc_text else "none",
                       "text": _desc_text, "note": None},
            "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
            "evidence": {"questions": len(_tqs), "directClaims": len(_tclaims),
                         "sources": len(_t.get("source_ids") or []),
                         "statusCounts": _cmp_status_counts(_tclaims)},
            "researchers": _cmp_researchers_parent(_fid) if _fid else {"mode": "parent", "total": 0, "byTier": {}, "items": []},
            "methods": _parent_methods, "technologies": _parent_techs,
            "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
            "topics": {"items": [_cmp_item(o["id"], o.get("name") or o["id"], "topics/" + o["id"] + "/") for o in _siblings[:6]],
                       "mode": "siblings", "total": len(_siblings)},
            "questions": {"items": _cmp_q_items(_tqs, 6), "mode": "direct", "total": len(_tqs)},
            "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
            "trends": {"items": [], "total": 0},
            "relatedFields": {"items": [], "total": 0},
            "claimsSample": _cmp_claim_rows(_tclaims, 3),
            "sources": {"items": _cmp_src_items(_t.get("source_ids") or [], 4),
                        "total": len(_t.get("source_ids") or [])},
        }

    for _q in _cquestions:
        _qid = _q["id"]
        _topic = _ctopic.get(_q.get("topic_id", "")) or {}
        _fid = _topic.get("field_id", "")
        _ff = _cfield.get(_fid) or {}
        _dom_id = _ff.get("domain_id", "")
        _g = _cguides.get(_fid) or {}
        _topic_claims = list(_cclaims_by_target.get(_q.get("topic_id", ""), []))
        _siblings = [o for o in _cquestions_by_topic.get(_q.get("topic_id", ""), []) if o["id"] != _qid]
        _parent_methods = _cmp_parent_rel(_fid) if _fid else _cmp_empty_rel()
        _parent_techs = _cmp_empty_rel()
        _parent_techs["parent"] = _cmp_guide_items(_g.get("technologies"), "technology", 6)
        _parent_techs["parentTotal"] = int(_g.get("registered_technology_count") or len(_g.get("technologies") or []))
        _parent_apps = _cmp_apps_for({_fid}) if _fid else []
        _stmt_text = _cmp_text(_q.get("statement", ""), 600)
        _cmp_records[_qid] = {
            "id": _qid, "type": "question", "title": _q.get("statement", _qid), "href": "questions/" + _qid + "/",
            "domain": {"id": _dom_id, "name": _cdom.get(_dom_id, _dom_id)} if _dom_id else None,
            "parentField": {"id": _fid, "title": _ff.get("name", _fid), "href": "fields/" + _fid + "/"} if _fid in _cfield else None,
            "parentTopic": {"id": _topic.get("id", ""), "title": _topic.get("name") or _topic.get("id", ""),
                            "href": "topics/" + _topic.get("id", "") + "/"} if _topic.get("id") else None,
            "kindCode": None,
            "docStatusCode": None, "questionStatusCode": _q.get("status") or None,
            "covers": {"kind": "statement", "text": _stmt_text, "note": None},
            "purpose": None, "limitationsText": None, "explanationKind": None, "applicationsText": None,
            "evidence": {"sources": len(_q.get("source_ids") or []), "topicClaims": len(_topic_claims)},
            "researchers": _cmp_researchers_parent(_fid) if _fid else {"mode": "parent", "total": 0, "byTier": {}, "items": []},
            "methods": _parent_methods, "technologies": _parent_techs,
            "registeringFields": {"registered": [], "registeredTotal": 0, "docOnly": [], "docOnlyTotal": 0},
            "topics": {"items": [], "mode": None, "total": 0},
            "questions": {"items": _cmp_q_items(_siblings, 5), "mode": "siblings", "total": len(_siblings)},
            "applications": {"items": _parent_apps[:8], "mode": "parent", "total": len(_parent_apps)},
            "trends": {"items": [], "total": 0},
            "relatedFields": {"items": [], "total": 0},
            "claimsSample": _cmp_claim_rows(_topic_claims, 3),
            "sources": {"items": _cmp_src_items(_q.get("source_ids") or [], 4),
                        "total": len(_q.get("source_ids") or [])},
        }

    # Iteration 62: per-type shards + slim manifest (Phase 5 optimisation).
    # Record payloads are byte-identical to the former single-file index
    # (same records, same order within type); compare-index.json is now a
    # manifest {release, max, types{type:count}, idTypes{id:type},
    # shards{type:file}} and each record lives in exactly one shard.
    # The client fetches only the shards its viewed records belong to
    # (measured: field shard ~0.5 MB vs 4.38 MB single file).
    _cmp_by_type = {}
    _cmp_id_types = {}
    for _rid, _rec in _cmp_records.items():
        _cmp_by_type.setdefault(_rec["type"], {})[_rid] = _rec
        _cmp_id_types[_rid] = _rec["type"]
    _cmp_types = {}
    _cmp_shards = {}
    for _t in sorted(_cmp_by_type):
        _cmp_types[_t] = len(_cmp_by_type[_t])
        _rel = "compare-index/%s.json" % _t
        _cmp_shards[_t] = _rel
        dump_compact("Site/public/" + _rel, {
            "release": release_id,
            "type": _t,
            "records": _cmp_by_type[_t],
        })
    dump_compact("Site/public/compare-index.json", {
        "release": release_id,
        "max": 6,
        "types": _cmp_types,
        "idTypes": _cmp_id_types,
        "shards": _cmp_shards,
    })
