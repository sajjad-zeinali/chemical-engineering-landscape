"""Validate the deterministic Guided Discovery graph.

Reads the generated discovery-index.json plus the authoritative release data,
checks every edge endpoint and relationship label, verifies that qualifications
are retained, confirms that canonical route files exist in the built site, and
prints a JSON summary. No file in the authoritative release is modified.
"""
import json, os, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "Site", "src", "data")
DISCOVERY = os.path.join(ROOT, "Site", "public", "discovery-index.json")
DIST = os.path.join(ROOT, "Site", "dist")


def load(path):
    return json.load(open(path, encoding="utf-8"))


def route_exists(href):
    if href.startswith("taxonomy/#"):
        return os.path.exists(os.path.join(DIST, "taxonomy", "index.html"))
    clean = href.split("#")[0].strip("/")
    if not clean:
        return os.path.exists(os.path.join(DIST, "index.html"))
    return os.path.exists(os.path.join(DIST, clean, "index.html"))


def main():
    graph = load(DISCOVERY)
    nodes = graph["nodes"]
    errors, warnings, checks = [], [], []
    # Iteration 110 (Step 7): edges are sharded by source-node type and the
    # main index carries edge_shards instead of edges. Merge here and
    # assert shard completeness: no source in two shards, every source in
    # the shard named for its node type, and the merged total matching the
    # index's declared edge_count.
    edges = graph.get("edges")
    if edges is None:
        edges = {}
        _seen_src = set()
        for _type, _file in sorted((graph.get("edge_shards") or {}).items()):
            _shard = load(os.path.join(ROOT, "Site", "public", _file.replace("/", os.sep)))
            for _src, _bucket in _shard.get("edges", {}).items():
                if _src in _seen_src:
                    errors.append("Duplicate edge source across shards: " + _src)
                _seen_src.add(_src)
                if nodes.get(_src, {}).get("type") != _type:
                    errors.append("Edge source %s in shard %s but node type is %s"
                                  % (_src, _type, nodes.get(_src, {}).get("type")))
                edges[_src] = _bucket
        _merged = sum(len(b) for b in edges.values())
        if _merged != graph["edge_count"]:
            errors.append("Sharded edge total %d != declared edge_count %d" % (_merged, graph["edge_count"]))
        checks.append(("Edge shards merged (graph is sharded)", len(_seen_src)))

    registered_labels = set()
    for bucket in edges.values():
        for e in bucket:
            registered_labels.add(e["rel"])
    checks.append(("Registered relationship labels", len(registered_labels)))

    missing = []
    for src, bucket in edges.items():
        if src not in nodes:
            errors.append("Edge source is not a node: " + src)
        for e in bucket:
            if e["id"] not in nodes:
                missing.append((src, e["id"]))
    if missing:
        errors.append("Edges with missing target nodes: %d" % len(missing))
    checks.append(("Edges checked", graph["edge_count"]))

    bad_href = [i for i, n in nodes.items() if not n.get("href") or not route_exists(n["href"])]
    if bad_href:
        errors.append("Nodes without a built canonical route: %d (e.g. %s)" % (len(bad_href), bad_href[:5]))
    checks.append(("Canonical routes checked", len(nodes)))

    claims = load(os.path.join(DATA, "claims.json"))
    sources = load(os.path.join(DATA, "sources.json"))
    links = load(os.path.join(DATA, "links.json"))
    publinks = load(os.path.join(DATA, "publinks.json"))
    claim_by_id = {c["id"]: c for c in claims}
    source_by_id = {s["id"]: s for s in sources}

    fabricated = []
    for src, bucket in edges.items():
        for e in bucket:
            if src.startswith("CLM-") and e["rel"] == "Sources supporting this claim":
                if e["id"] not in claim_by_id.get(src, {}).get("source_ids", []):
                    fabricated.append((src, e["id"]))
    if fabricated:
        errors.append("Claim→source edges absent from authoritative source_ids: %d" % len(fabricated))
    checks.append(("Claim→source edges validated against claims.json",
                   sum(1 for b in edges.values() for e in b if e["rel"] == "Sources supporting this claim")))

    unqualified = []
    for src, bucket in edges.items():
        for e in bucket:
            if e["rel"] == "Faculty working in this field" and "Tier " not in e.get("note", ""):
                unqualified.append(src)
            if e["rel"] in ("Claims registered for this field", "Claims registered for this subfield",
                            "Claims registered for this topic", "Claims supported by this source") \
                    and "Evidence status:" not in e.get("note", ""):
                unqualified.append(src)
    if unqualified:
        errors.append("Edges missing a required qualification note: %d" % len(set(unqualified)))

    excluded_edges = [(src, e["id"]) for src, bucket in edges.items() for e in bucket
                      if src == "SUT-019" and e["id"] == "PUB-0113"]
    if excluded_edges:
        errors.append("Excluded PUB-0113 attribution entered the discovery graph")
    checks.append(("Excluded unverified attribution present", 0))

    type_counts = collections.Counter(n["type"] for n in nodes.values())
    # Iteration 62: expected canonical counts are DERIVED from the
    # authoritative release named by the graph itself
    # (Data/Releases/<release>/), not hardcoded. The previous constants
    # (301 subfields / 1000 claims) described the PHASE3 freeze baseline;
    # CONTENT-RELEASE-1.11 canonically contains 1001 claims (the freeze
    # baseline's 1000 plus the controlled overlay), so the stale constant
    # failed against correct data. Deriving from the release keeps this
    # check exact for every future release without editing the validator.
    _rel_id = str(graph.get("release") or "")
    _rel_dir = os.path.join(ROOT, "Data", "Releases", _rel_id)
    _claims_file = os.path.join(_rel_dir, "registry", "claims.jsonl")
    _fields_file = os.path.join(_rel_dir, "taxonomy", "fields.json")
    if not _rel_id or not os.path.exists(_claims_file) or not os.path.exists(_fields_file):
        errors.append("Cannot derive canonical counts: release files missing for %r" % _rel_id)
    else:
        _expected_claims = sum(1 for _line in open(_claims_file, encoding="utf-8") if _line.strip())
        _rel_fields = load(_fields_file)
        _expected_subfields = sum(len(_f.get("indicative_subfields") or []) for _f in _rel_fields)
        # Iteration 158 (F-09 Stage 3B release): migrated subfields (builder
        # registry in subfield_migration.json) are intentionally not discovery
        # nodes; expect canonical total minus migrated count, still exact.
        try:
            _mig = load(os.path.join(DATA, "subfield_migration.json"))
            _expected_subfields -= len(_mig.get("migrated") or [])
        except Exception:
            pass
        if type_counts.get("subfield") != _expected_subfields or type_counts.get("claim") != _expected_claims:
            errors.append("Canonical node counts wrong: %d subfields (expected %d), %d claims (expected %d)" %
                          (type_counts.get("subfield", 0), _expected_subfields,
                           type_counts.get("claim", 0), _expected_claims))
    checks.append(("Subfield / claim canonical nodes", "%d / %d" %
                   (type_counts.get("subfield", 0), type_counts.get("claim", 0))))

    if graph["skipped_edges"]:
        warnings.append("Edges skipped because an endpoint has no canonical node: %d" % graph["skipped_edges"])

    summary = {
        "release": graph["release"],
        "nodes": len(nodes), "edges": graph["edge_count"],
        "skipped_edges": graph["skipped_edges"],
        "skipped_examples": graph["skipped_examples"],
        "relationship_labels": sorted(registered_labels),
        "edge_count_by_label": dict(collections.Counter(
            e["rel"] for bucket in edges.values() for e in bucket)),
        "checks": [{"name": n, "value": v} for n, v in checks],
        "errors": errors, "warnings": warnings,
        "verdict": "PASS" if not errors else "FAIL",
    }
    text = json.dumps(summary, ensure_ascii=True, indent=2)
    if len(sys.argv) > 2 and sys.argv[1] == "--output":
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(summary["verdict"], "nodes", summary["nodes"], "edges", summary["edges"],
          "errors", len(errors), "warnings", len(warnings))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
