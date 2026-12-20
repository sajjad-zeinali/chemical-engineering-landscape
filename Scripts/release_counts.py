"""Current-release-derived expectations for validate_website (Iteration 101,
I100-F02/F06).

Single source for (a) expected built-page counts, derived from the release
named in Site/src/data/meta.json rather than the frozen Phase-3 lineage
copies under Data/, and (b) post-build re-verification of that release's
manifest (entry hashes, exact on-disk file set, self-hash, and agreement
with the website-data manifest's recorded release-manifest SHA).

Intentional category semantics preserved from the former inline code:
publication pages cover non-superseded records only (I71 AUTH-DEDUP-A);
method pages follow the release vocabulary (I88).
"""
import glob
import json
import os
import re

from _hashing import sha256_file


def _load_json(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return json.load(fh)


def current_release_id(root):
    return _load_json(root, os.path.join("Site", "src", "data", "meta.json")).get("release_id", "")


_RELEASE_ID_RE = re.compile(r"^CONTENT-RELEASE-[0-9][0-9A-Za-z._-]*$")


def resolve_active_release(root):
    """Resolve the active release ID from authoritative metadata, fail-closed.

    Authority (Iteration 107, Step 4): ``Site/src/data/meta.json`` -- the
    same source validators use via :func:`current_release_id` -- naming
    ``release_id``, its ``release_manifest_sha256`` and ``data_source``.
    Every cross-reference must agree: the ID shape, the recorded manifest
    SHA vs the actual ``Data/Releases/<id>/RELEASE_MANIFEST.json`` hash,
    ``data_source`` vs the ID, and the manifest's own ``release_id``.
    Any missing, malformed or conflicting value raises ``ValueError``;
    there is deliberately **no fallback release**. The builder resolves
    through here before reading or writing anything, so a stale or
    tampered ``meta.json`` aborts the build instead of silently building
    the wrong release. (Bumping to a future release therefore starts by
    updating ``meta.json``'s three fields to the new manifest's values;
    the builder then regenerates ``meta.json`` from the verified release.)
    """
    meta_rel = os.path.join("Site", "src", "data", "meta.json")
    try:
        meta = _load_json(root, meta_rel)
    except (OSError, ValueError) as exc:
        raise ValueError("active release metadata unreadable (%s): %r" % (meta_rel, exc))
    if not isinstance(meta, dict):
        raise ValueError("active release metadata is not a JSON object (%s)" % meta_rel)
    release_id = meta.get("release_id")
    if not isinstance(release_id, str) or not _RELEASE_ID_RE.match(release_id):
        raise ValueError("meta.json names no valid release_id: %r" % (release_id,))
    recorded_sha = meta.get("release_manifest_sha256")
    if not isinstance(recorded_sha, str) or not recorded_sha:
        raise ValueError("meta.json names no release_manifest_sha256 for %s" % release_id)
    expected_source = "Data/Releases/%s/" % release_id
    if meta.get("data_source") != expected_source:
        raise ValueError("conflicting data_source in meta.json: %r (expected %r)"
                         % (meta.get("data_source"), expected_source))
    rel_dir = _release_dir(root, release_id)
    manifest_path = os.path.join(rel_dir, "RELEASE_MANIFEST.json")
    if not os.path.exists(manifest_path):
        raise ValueError("release manifest missing for resolved release %s" % release_id)
    actual_sha = sha256_file(manifest_path)
    if actual_sha != recorded_sha:
        raise ValueError("conflicting release_manifest_sha256 in meta.json for %s "
                         "(recorded %s, actual %s)"
                         % (release_id, recorded_sha[:16], actual_sha[:16]))
    try:
        manifest = _load_json(rel_dir, "RELEASE_MANIFEST.json")
    except (OSError, ValueError) as exc:
        raise ValueError("release manifest unreadable for %s: %r" % (release_id, exc))
    if not isinstance(manifest, dict) or manifest.get("release_id") != release_id:
        raise ValueError("conflicting manifest release_id for %s: %r"
                         % (release_id, manifest.get("release_id") if isinstance(manifest, dict) else manifest))
    return release_id


def _release_dir(root, release_id):
    return os.path.join(root, "Data", "Releases", release_id)


def expected_page_counts(root):
    """label -> (dist glob pattern, expected count), all from the current release."""
    release_id = current_release_id(root)
    if not release_id:
        raise ValueError("Site/src/data/meta.json names no release_id")
    rel = _release_dir(root, release_id)

    def load(relpath):
        return _load_json(rel, relpath)

    fields = load(os.path.join("taxonomy", "fields.json"))
    faculty = load(os.path.join("faculty", "faculty.json"))
    trends = load(os.path.join("trends", "trend_signals.json"))
    topics = load(os.path.join("taxonomy", "topics.json"))
    pubs = load(os.path.join("publications", "publications.json"))
    methods = load(os.path.join("config", "vocabularies.json"))["methods"]
    n_pub_pages = sum(1 for p in pubs if not p.get("superseded_by"))
    return {
        "field pages": ("fields/FLD-*/index.html", len(fields)),
        "faculty pages": ("faculty/*/index.html", len(faculty)),
        "trend pages": ("trends/TRD-*/index.html", len(trends)),
        "topic pages": ("topics/TOP-*/index.html", len(topics)),
        "method pages": ("methods/MTH-*/index.html", len(methods)),
        "publication pages": ("publications/PUB-*/index.html", n_pub_pages),
    }


def count_mismatches(root, dist):
    """Compare expected counts against built pages; returns [(label, found, expected)]."""
    mismatches = []
    for label, (pattern, n) in expected_page_counts(root).items():
        found = len(glob.glob(os.path.join(dist, pattern)))
        if found != n:
            mismatches.append((label, found, n))
    return mismatches


def verify_release_manifest(root, release_id, website_manifest_sha=None):
    """Re-verify the current release copy against its own manifest.

    Returns a list of problem strings (empty == verified). Rules mirror the
    transfer postflight / builder gate: every manifest entry exists with a
    matching sha256; the manifest self-hash file (when present) matches; the
    on-disk file set is exactly the manifest entries plus the manifest files
    themselves (unexpected files are reported); and, when given, the
    website-data manifest's recorded release-manifest SHA matches the actual
    RELEASE_MANIFEST.json hash. Internal-only exclusions are not expected on
    disk in the public copy and are not demanded here.
    """
    problems = []
    rel_dir = _release_dir(root, release_id)
    manifest_path = os.path.join(rel_dir, "RELEASE_MANIFEST.json")
    if not os.path.exists(manifest_path):
        return ["RELEASE_MANIFEST.json missing for %s" % release_id]
    manifest = _load_json(rel_dir, "RELEASE_MANIFEST.json")
    entries = manifest.get("files", [])
    for entry in entries:
        p = os.path.join(rel_dir, entry["path"].replace("/", os.sep))
        if not os.path.exists(p):
            problems.append("missing release file: %s" % entry["path"])
        elif sha256_file(p) != entry["sha256"]:
            problems.append("release hash mismatch: %s" % entry["path"])
    self_path = os.path.join(rel_dir, "MANIFEST_SELF_SHA256.txt")
    extras = {"RELEASE_MANIFEST.json"}
    if os.path.exists(self_path):
        extras.add("MANIFEST_SELF_SHA256.txt")
        declared = open(self_path, encoding="utf-8").read().strip().split()
        if not declared or declared[0] != sha256_file(manifest_path):
            problems.append("manifest self-checksum mismatch")
    on_disk = set()
    for dp, _ds, fs in os.walk(rel_dir):
        for fn in fs:
            on_disk.add(os.path.relpath(os.path.join(dp, fn), rel_dir).replace(os.sep, "/"))
    expected = {e["path"] for e in entries} | extras
    for extra in sorted(on_disk - expected):
        problems.append("unexpected file in release copy: %s" % extra)
    if website_manifest_sha:
        actual = sha256_file(manifest_path)
        if actual != website_manifest_sha:
            problems.append(
                "website-data manifest records a different release manifest SHA "
                "(recorded %s, actual %s)" % (str(website_manifest_sha)[:16], actual[:16]))
    return problems
