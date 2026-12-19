"""Builder derived-view passes: superseded-publication exclusion and
display-confidence derivation.

Behaviour-identical extraction (Iteration 81 prototype) from
build_website_data.py. The release records themselves are never modified;
both passes operate only on the builder's in-memory derived view.
"""
import re


def exclude_superseded_publications(files):
    """Iteration 71 (AUTH-DEDUP-A): release publications carrying
    superseded_by are confirmed duplicates retained in the release for
    provenance; the derived website view (counts, search index, pages,
    downloads) uses only non-superseded records. Their links are excluded
    from active statistics via exclude_from_active_statistics in the
    release link register. Derived faculty evidence lists must not cite
    superseded records (their pages no longer exist); the survivor record
    remains cited on its own."""
    superseded_pub_ids = {p["id"] for p in files["pubs"] if p.get("superseded_by")}
    files["pubs"] = [p for p in files["pubs"] if not p.get("superseded_by")]

    def _keep(e):
        if not (isinstance(e, str) and re.search(r"PUB-\d+", e)):
            return True
        return re.search(r"PUB-\d+", e).group(0) not in superseded_pub_ids

    for _l in files["links"]:
        if isinstance(_l.get("evidence"), list):
            _l["evidence"] = [e for e in _l["evidence"] if _keep(e)]
    for _f in files["faculty"]:
        for _k in ("primary_fields", "secondary_fields", "occasional_fields", "unverified_claims"):
            for _a in _f.get(_k) or []:
                if isinstance(_a.get("evidence"), list):
                    _a["evidence"] = [e for e in _a["evidence"] if _keep(e)]
    return superseded_pub_ids


def display_confidence(_link):
    """Iteration 73 (FAC-C1): derived display confidence for one
    faculty-field link. Canonical confidence/evidence_strength/rationale/
    signals in the release are unchanged and remain in the payloads and
    downloads. The derived website view caps DISPLAYED High confidence for
    PRIMARY links whose recorded derivation is publication-title matching
    with thin signals: displayed High requires >=2 title hits with at
    least one corroboration flag (core-area or declared-area), or exactly
    1 title hit with both flags. Thin title-match primaries display at
    most Medium; the recorded signals remain rendered alongside, so no
    evidence is hidden or upgraded."""
    _conf = _link.get("confidence")
    if _link.get("tier") != "PRIMARY" or str(_link.get("rationale") or "").strip().lower() != "publication-title match":
        return _conf
    _s = _link.get("signals") or {}
    _hits = _s.get("publication_title_hits") or 0
    _core = bool(_s.get("core_area_hit"))
    _decl = bool(_s.get("declared_area_hit"))
    if _conf == "High" and not ((_hits >= 2 and (_core or _decl))
                                or (_hits == 1 and _core and _decl)):
        return "Medium"
    return _conf


def apply_display_confidence(files):
    """Apply display_confidence to link-table and embedded faculty records.
    Link-table records carry no signals; join them from the embedded
    faculty arrays (same release records) so both derived views apply the
    identical rule."""
    _signals_by_link = {}
    for _f in files["faculty"]:
        for _k in ("primary_fields", "secondary_fields", "occasional_fields"):
            for _a in _f.get(_k) or []:
                _signals_by_link[(_f.get("id"), _a.get("field_id"))] = _a.get("signals")
    for _l in files["links"]:
        _src = _l
        if not _src.get("signals"):
            _sig = _signals_by_link.get((_src.get("faculty_id"), _src.get("field_id")))
            if _sig:
                _src = dict(_src, signals=_sig)
        _l["display_confidence"] = display_confidence(_src)
    for _f in files["faculty"]:
        for _k in ("primary_fields", "secondary_fields", "occasional_fields"):
            for _a in _f.get(_k) or []:
                _a["display_confidence"] = display_confidence(_a)
