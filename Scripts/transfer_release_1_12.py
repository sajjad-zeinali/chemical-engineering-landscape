"""Controlled transfer of CONTENT-RELEASE-1.12 to the public site.

Follows the CONTENT-RELEASE-1.11 precedent (Scripts/transfer_release_1_11.py):
copies the allowlist from the internal release into
Data/Releases/CONTENT-RELEASE-1.12, verifying the pinned internal manifest
hash and every source file hash before writing. Excluded (documented in the
transfer manifest): the release correction history and builder-unread derived
provenance/working files. No README sanitisation is required for 1.12 (the
internal README is authored public-clean); the script fails closed if internal
absolute paths are found in it.

Fail-closed, deterministic, idempotent. The internal repository is read-only
for this script. Local transfer only: this script never commits or deploys.

Env overrides (scratch testing): INTERNAL_ROOT, PUBLIC_ROOT.
Run:  python Scripts/transfer_release_1_12.py [--verify-only]
"""
import hashlib, json, os, sys, datetime

ROOT = os.environ.get("PUBLIC_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTERNAL = os.environ.get("INTERNAL_ROOT") or os.path.normpath(
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 "..", "Chemical_Engineering_Research_Landscape"))
SRC_REL = os.path.join(INTERNAL, "Data", "Releases", "CONTENT-RELEASE-1.12")
DST_REL = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.12")
EXPECTED_MANIFEST_SHA = "409fd521dce5f111e57fb05f8308b8cdb8369ecd2b042f54a0e534f641cad9a6"
EXPECTED_EDU_SHA = "92e805e575c2f5b9ddd51115fc736078ffe5cabe9a4b41d4b4c1de24e8899680"
EXCLUDED = {
    "CORRECTION_HISTORY.jsonl": "release correction history (internal provenance; not transferred)",
    "derived/research_profiles.json": "derived profile source texts (builder-unread; not transferred)",
    "derived/profile_metadata.json": "builder-unread derived provenance (not transferred)",
    "derived/profile_source_register.json": "builder-unread derived provenance (not transferred)",
    "derived/evidence_links.json": "builder-unread derived provenance (not transferred)",
    "derived/evidence_sources_parent.json": "builder-unread derived provenance (not transferred)",
    "derived/faculty_identity.json": "builder-unread derived provenance (not transferred)",
    "derived/run_manifest.json": "build-run provenance (not transferred)",
}
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
def fail(msg):
    raise SystemExit("FAIL CLOSED: " + msg)
def verify_source():
    mp = os.path.join(SRC_REL, "RELEASE_MANIFEST.json")
    if not os.path.exists(mp): fail("internal 1.12 manifest missing")
    if sha256(mp) != EXPECTED_MANIFEST_SHA: fail("internal 1.12 manifest hash mismatch (pin %s)" % EXPECTED_MANIFEST_SHA[:12])
    man = json.load(open(mp, encoding="utf-8"))
    if man.get("release_id") != "CONTENT-RELEASE-1.12" or len(man.get("files", [])) != 133:
        fail("internal manifest is not CONTENT-RELEASE-1.12 (133 files)")
    if man.get("previous_release") != "CONTENT-RELEASE-1.11":
        fail("internal manifest previous_release is not CONTENT-RELEASE-1.11")
    for entry in man["files"]:
        p = os.path.join(SRC_REL, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"] or os.path.getsize(p) != entry["bytes"]:
            fail("source hash mismatch for %s" % entry["path"])
    self_txt = open(os.path.join(SRC_REL, "MANIFEST_SELF_SHA256.txt"), encoding="utf-8").read().strip()
    if self_txt != EXPECTED_MANIFEST_SHA: fail("internal self-checksum mismatch")
    # exact source file set (reject unexpected files)
    on_disk = set()
    for dp, _ds, fs in os.walk(SRC_REL):
        for fn in fs: on_disk.add(os.path.relpath(os.path.join(dp, fn), SRC_REL).replace(os.sep, "/"))
    expected = {e["path"] for e in man["files"]} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
    if on_disk != expected:
        fail("source file-set mismatch (missing=%s extra=%s)" % (sorted(expected - on_disk)[:5], sorted(on_disk - expected)[:5]))
    readme = open(os.path.join(SRC_REL, "README.md"), encoding="utf-8").read()
    if "Chemical_Engineering_Research_Landscape" in readme or "D:\\" in readme:
        fail("internal README contains internal absolute paths (sanitisation required before transfer)")
    return man
def verify_edu():
    edu_pub = os.path.join(ROOT, "Site", "src", "data", "educational-layer-1.2.json")
    if not os.path.exists(edu_pub) or sha256(edu_pub) != EXPECTED_EDU_SHA:
        fail("public Educational Layer 1.2 package hash mismatch (transfer requires the existing 1.2 package unchanged)")
def verify_destination():
    mp = os.path.join(DST_REL, "RELEASE_MANIFEST.json")
    if not os.path.exists(mp): fail("destination public manifest missing (transfer not yet run)")
    pub_man = json.load(open(mp, encoding="utf-8"))
    if len(pub_man.get("files", [])) != 125: fail("destination public manifest does not list 125 files")
    for entry in pub_man["files"]:
        p = os.path.join(DST_REL, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"]:
            fail("destination hash mismatch for %s" % entry["path"])
    for rel in EXCLUDED:
        if os.path.exists(os.path.join(DST_REL, rel.replace("/", os.sep))):
            fail("excluded file present in public copy: %s" % rel)
    on_disk = set()
    for dp, _ds, fs in os.walk(DST_REL):
        for fn in fs: on_disk.add(os.path.relpath(os.path.join(dp, fn), DST_REL).replace(os.sep, "/"))
    expected = {e["path"] for e in pub_man["files"]} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
    if on_disk != expected:
        fail("destination file-set mismatch (missing=%s extra=%s)" % (sorted(expected - on_disk)[:5], sorted(on_disk - expected)[:5]))
    print("OK verify-only: destination 125 files verified, exclusions absent")
def main():
    if "--verify-only" in sys.argv:
        verify_source(); verify_edu(); verify_destination()
        print("OK verify-only: source 133 files, public copy 125 files, exclusions absent, manifests consistent")
        return
    man = verify_source(); verify_edu()
    if os.path.isdir(DST_REL):
        fail("destination already exists (refusing to overwrite): %s" % DST_REL)
    mappings = []; pub_files = []
    for entry in man["files"]:
        rel = entry["path"]
        if rel in EXCLUDED:
            mappings.append({"source": rel, "destination": None, "source_sha256": entry["sha256"],
                             "destination_sha256": None, "transformation": "excluded: " + EXCLUDED[rel]})
            continue
        src = os.path.join(SRC_REL, rel.replace("/", os.sep))
        dst = os.path.join(DST_REL, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        data = open(src, "rb").read()
        with open(dst, "wb") as f: f.write(data)
        pub_files.append({"path": rel, "bytes": os.path.getsize(dst), "sha256": sha256(dst)})
        mappings.append({"source": rel, "destination": "Data/Releases/CONTENT-RELEASE-1.12/" + rel,
                         "source_sha256": entry["sha256"], "destination_sha256": sha256(dst),
                         "transformation": "byte-identical copy"})
    pub_files.sort(key=lambda x: x["path"])
    pub_manifest = {
        "release_id": "CONTENT-RELEASE-1.12", "version": "1.12", "previous_release": "CONTENT-RELEASE-1.11",
        "baseline": man.get("baseline", "PHASE3-FREEZE-2026-12-12"),
        "source_audit": man.get("source_audit", ""),
        "integration_stage": "CONTROLLED_PUBLIC_TRANSFER",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "checksum_policy": man["checksum_policy"],
        "public_copy": {
            "internal_manifest_sha256": EXPECTED_MANIFEST_SHA,
            "excluded_files": sorted(EXCLUDED),
            "note": "Public copy of CONTENT-RELEASE-1.12 with documented exclusions (correction history and builder-unread derived provenance files). All other files byte-identical to the internal release.",
        },
        "file_count": len(pub_files), "files": pub_files,
        "validation": {"transfer_postflight": "PASS (script-verified): every destination file re-hashed "
                       "against this manifest; 125 copied files; source hashes verified before copying"},
    }
    mp = os.path.join(DST_REL, "RELEASE_MANIFEST.json")
    with open(mp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(pub_manifest, f, ensure_ascii=False, indent=2); f.write("\n")
    pub_man_sha = sha256(mp)
    with open(os.path.join(DST_REL, "MANIFEST_SELF_SHA256.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(pub_man_sha + "\n")
    # postflight
    _expected = {e["path"] for e in pub_files} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
    _actual = set()
    for _dp, _ds, _fs in os.walk(DST_REL):
        for _fn in _fs: _actual.add(os.path.relpath(os.path.join(_dp, _fn), DST_REL).replace(os.sep, "/"))
    if _actual != _expected:
        fail("postflight file-set mismatch (missing=%s extra=%s)" % (sorted(_expected - _actual)[:5], sorted(_actual - _expected)[:5]))
    for _e in pub_files:
        _p = os.path.join(DST_REL, _e["path"].replace("/", os.sep))
        if sha256(_p) != _e["sha256"] or os.path.getsize(_p) != _e["bytes"]:
            fail("postflight hash mismatch for %s" % _e["path"])
    if len(pub_files) != 125:
        fail("postflight expected 125 copied files, found %d" % len(pub_files))
    transfer_manifest = {
        "transfer_package_version": "1.12.0",
        "transfer_date": datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
        "source_release": "CONTENT-RELEASE-1.12",
        "source_manifest_sha256": EXPECTED_MANIFEST_SHA,
        "public_manifest_sha256": pub_man_sha,
        "educational_layer": {"layer_id": "EDUCATIONAL-LAYER-1.2", "public_package_sha256": EXPECTED_EDU_SHA},
        "source_to_destination": mappings,
        "validation": {"transfer_postflight": "PASS (script-verified): 125 files copied under the explicit allowlist; every destination re-hashed against the public manifest; counts verified"},
    }
    out_dir = os.path.join(ROOT, "Data", "Transfer"); os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "CONTENT-RELEASE-1.12_MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(transfer_manifest, f, ensure_ascii=False, indent=2); f.write("\n")
    print("OK copied=%d excluded=%d public_manifest_sha256=%s" % (len(pub_files), len(EXCLUDED), pub_man_sha))
if __name__ == "__main__":
    main()
