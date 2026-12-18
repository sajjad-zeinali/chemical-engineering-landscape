"""Iteration 37: controlled transfer of CONTENT-RELEASE-1.11 to the public site.

Copies the approved allowlist from the internal release into
Data/Releases/CONTENT-RELEASE-1.11, verifying the internal manifest hash and
every source file hash before writing. Excluded (documented in the transfer
manifest): the release correction history and builder-unread derived
provenance/working files. One sanitisation: internal report paths in the
copied README.md are replaced with a generic transfer-record reference.

Fail-closed, deterministic, idempotent. The internal repository is read-only
for this script. Local transfer only: this script never commits or deploys.

Iteration 39 hardening: all source gates (release manifest, every source
hash, self-checksum, Educational Layer 1.2 hash, README sanitisation source
string) run before anything is written; a postflight re-verification
re-hashes every destination file against the new public manifest and checks
the exact file count and absence of excluded/stale files. `--verify-only`
runs the source and destination checks without writing anything. Remaining
failure mode: the copy itself is not atomic -- if a run is interrupted
mid-copy, simply re-run the script; the stale-destination check refuses to
overwrite unexpected files, and the copy is deterministic from the verified
source, so a completed rerun restores the exact contracted state.

Run:  python Scripts/transfer_release_1_11.py
Internal root override: env INTERNAL_ROOT, default ../Chemical_Engineering_Research_Landscape
"""
import hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTERNAL = os.environ.get("INTERNAL_ROOT") or os.path.normpath(
    os.path.join(ROOT, "..", "Chemical_Engineering_Research_Landscape"))
SRC_REL = os.path.join(INTERNAL, "Data", "Releases", "CONTENT-RELEASE-1.11")
DST_REL = os.path.join(ROOT, "Data", "Releases", "CONTENT-RELEASE-1.11")
EXPECTED_MANIFEST_SHA = "7c19042e31e353d1e7edfbb29850c1ed4259ec0977de6727aaf400a65703af9a"
EXCLUDED = {
    "CORRECTION_HISTORY.jsonl": "release correction history (internal provenance; not transferred)",
    "derived/research_profiles.json": "derived profile source texts incl. superseded SUT-030 narrative (builder-unread; not transferred)",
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


def verify_only():
    """Read-only verification (writes nothing): internal source hashes,
    public destination hashes/counts, excluded-file absence, and the
    transfer manifest's recorded hashes. Exits non-zero on any mismatch."""
    src_manifest_path = os.path.join(SRC_REL, "RELEASE_MANIFEST.json")
    if sha256(src_manifest_path) != EXPECTED_MANIFEST_SHA:
        raise SystemExit("FAIL: internal 1.11 manifest hash mismatch")
    man = json.load(open(src_manifest_path, encoding="utf-8-sig"))
    if man.get("release_id") != "CONTENT-RELEASE-1.11" or len(man.get("files", [])) != 133:
        raise SystemExit("FAIL: internal manifest is not CONTENT-RELEASE-1.11 (133 files)")
    for entry in man["files"]:
        p = os.path.join(SRC_REL, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"] or os.path.getsize(p) != entry["bytes"]:
            raise SystemExit("FAIL: source hash mismatch for %s" % entry["path"])
    edu_src = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_33",
                           "EDUCATIONAL_LAYER_1.2", "educational_layer_1_2.json")
    if sha256(edu_src) != "c5c9971915d6474f9889a979f66dbf46bcd123e53b0f979b7f1b451c320a6990":
        raise SystemExit("FAIL: Educational Layer 1.2 hash mismatch")
    pub_man_path = os.path.join(DST_REL, "RELEASE_MANIFEST.json")
    pub_man = json.load(open(pub_man_path, encoding="utf-8"))
    if len(pub_man.get("files", [])) != 125:
        raise SystemExit("FAIL: public manifest does not list 125 files")
    for entry in pub_man["files"]:
        p = os.path.join(DST_REL, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"]:
            raise SystemExit("FAIL: destination hash mismatch for %s" % entry["path"])
    for rel in EXCLUDED:
        if os.path.exists(os.path.join(DST_REL, rel.replace("/", os.sep))):
            raise SystemExit("FAIL: excluded file present in public copy: %s" % rel)
    on_disk = set()
    for dp, _ds, fs in os.walk(DST_REL):
        for fn in fs:
            on_disk.add(os.path.relpath(os.path.join(dp, fn), DST_REL).replace(os.sep, "/"))
    expected = {e["path"] for e in pub_man["files"]} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
    if on_disk != expected:
        raise SystemExit("FAIL: destination file set mismatch (missing=%s extra=%s)"
                         % (sorted(expected - on_disk)[:5], sorted(on_disk - expected)[:5]))
    tm = json.load(open(os.path.join(ROOT, "Data", "Transfer", "CONTENT-RELEASE-1.11_MANIFEST.json"),
                        encoding="utf-8"))
    if tm.get("source_manifest_sha256") != EXPECTED_MANIFEST_SHA or tm.get("public_manifest_sha256") != sha256(pub_man_path):
        raise SystemExit("FAIL: transfer manifest hashes do not match recomputed manifests")
    print("OK verify-only: source 133 files, public copy 125 files, exclusions absent, manifests consistent")


def main():
    if "--verify-only" in sys.argv:
        verify_only()
        return
    src_manifest_path = os.path.join(SRC_REL, "RELEASE_MANIFEST.json")
    if sha256(src_manifest_path) != EXPECTED_MANIFEST_SHA:
        raise SystemExit("FAIL CLOSED: internal 1.11 manifest hash mismatch")
    man = json.load(open(src_manifest_path, encoding="utf-8-sig"))
    if man.get("release_id") != "CONTENT-RELEASE-1.11" or len(man.get("files", [])) != 133:
        raise SystemExit("FAIL CLOSED: internal manifest is not CONTENT-RELEASE-1.11 (133 files)")
    # verify every source file before writing anything
    for entry in man["files"]:
        p = os.path.join(SRC_REL, entry["path"].replace("/", os.sep))
        if not os.path.exists(p) or sha256(p) != entry["sha256"] or os.path.getsize(p) != entry["bytes"]:
            raise SystemExit("FAIL CLOSED: source hash mismatch for %s" % entry["path"])
    self_txt = open(os.path.join(SRC_REL, "MANIFEST_SELF_SHA256.txt"), encoding="utf-8-sig").read().strip()
    if self_txt != EXPECTED_MANIFEST_SHA:
        raise SystemExit("FAIL CLOSED: internal self-checksum mismatch")
    # Educational Layer 1.2 gate runs in preflight, before any write, so a
    # mismatch can never leave a partially transferred release behind.
    edu_src = os.path.join(INTERNAL, "Reports", "PRODUCT_IMPROVEMENT_ITERATION_33",
                           "EDUCATIONAL_LAYER_1.2", "educational_layer_1_2.json")
    edu_sha = sha256(edu_src)
    if edu_sha != "c5c9971915d6474f9889a979f66dbf46bcd123e53b0f979b7f1b451c320a6990":
        raise SystemExit("FAIL CLOSED: Educational Layer 1.2 hash mismatch")
    # The README sanitisation source string must be present exactly once in
    # the pinned source; silently copying an unsanitised README would leak
    # the internal report path it exists to remove.
    _readme_src = open(os.path.join(SRC_REL, "README.md"), encoding="utf-8-sig").read()
    if _readme_src.count("(`Reports/PRODUCT_IMPROVEMENT_ITERATION_35/`)") != 1:
        raise SystemExit("FAIL CLOSED: README sanitisation source string not found exactly once")

    # stale destination detection (report, never silently delete unrelated files)
    if os.path.isdir(DST_REL):
        allow = {e["path"] for e in man["files"] if e["path"] not in EXCLUDED} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
        stale = []
        for dp, _ds, fs in os.walk(DST_REL):
            for fn in fs:
                rel = os.path.relpath(os.path.join(dp, fn), DST_REL).replace(os.sep, "/")
                if rel not in allow:
                    stale.append(rel)
        if stale:
            raise SystemExit("FAIL CLOSED: stale destination files present: %s" % stale[:10])

    mappings = []
    pub_files = []
    for entry in man["files"]:
        rel = entry["path"]
        if rel in EXCLUDED:
            mappings.append({"source": rel, "destination": None, "source_sha256": entry["sha256"],
                             "destination_sha256": None, "transformation": "excluded: " + EXCLUDED[rel]})
            continue
        src = os.path.join(SRC_REL, rel.replace("/", os.sep))
        dst = os.path.join(DST_REL, rel.replace("/", os.sep))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        transformation = "byte-identical copy"
        data = open(src, "rb").read()
        if rel == "README.md":
            text = data.decode("utf-8-sig")
            old = "(`Reports/PRODUCT_IMPROVEMENT_ITERATION_35/`)"
            if old in text:
                text = text.replace(old, "(Iteration 35 transfer record)")
                transformation = "sanitised: internal report path replaced with generic transfer-record reference"
                data = text.encode("utf-8")
        with open(dst, "wb") as f:
            f.write(data)
        dsha = sha256(dst)
        pub_files.append({"path": rel, "bytes": os.path.getsize(dst), "sha256": dsha})
        mappings.append({"source": rel, "destination": "Data/Releases/CONTENT-RELEASE-1.11/" + rel,
                         "source_sha256": entry["sha256"], "destination_sha256": dsha,
                         "transformation": transformation})
    pub_files.sort(key=lambda x: x["path"])

    pub_manifest = {
        "release_id": "CONTENT-RELEASE-1.11", "version": "1.11", "previous_release": "CONTENT-RELEASE-1.10",
        "baseline": man["baseline"],
        "source_audit": "Independent audit PASS_WITH_QUALIFICATIONS; transfer-stage qualifications applied at transfer",
        "integration_stage": "CONTROLLED_PUBLIC_TRANSFER",
        "generated_utc": "2026-12-18T00:00:00.000Z",
        "checksum_policy": man["checksum_policy"],
        "public_copy": {
            "internal_manifest_sha256": EXPECTED_MANIFEST_SHA,
            "excluded_files": sorted(EXCLUDED),
            "note": "Public copy of CONTENT-RELEASE-1.11 with documented exclusions (correction history and builder-unread derived provenance files) and one README path sanitisation. All other files byte-identical to the internal release.",
        },
        "file_count": len(pub_files), "files": pub_files,
        "validation": {"transfer_postflight": "PASS (script-verified): every destination file re-hashed "
                       "against this manifest; 125 copied files; source hashes verified before copying"},
    }
    mp = os.path.join(DST_REL, "RELEASE_MANIFEST.json")
    with open(mp, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(pub_manifest, ensure_ascii=False, indent=2) + "\n")
    pub_man_sha = sha256(mp)
    with open(os.path.join(DST_REL, "MANIFEST_SELF_SHA256.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(pub_man_sha + "\n")

    # Postflight: re-hash every destination file against the public manifest
    # just written, confirm the exact contracted count (125 copied files +
    # manifest + self-checksum on disk), and confirm no excluded or stale
    # file is present. A mismatch fails the run loudly; rerunning the
    # deterministic copy repairs the destination.
    _expected_on_disk = {e["path"] for e in pub_files} | {"RELEASE_MANIFEST.json", "MANIFEST_SELF_SHA256.txt"}
    _actual_on_disk = set()
    for _dp, _ds, _fs in os.walk(DST_REL):
        for _fn in _fs:
            _actual_on_disk.add(os.path.relpath(os.path.join(_dp, _fn), DST_REL).replace(os.sep, "/"))
    if _actual_on_disk != _expected_on_disk:
        raise SystemExit("FAIL CLOSED: postflight file-set mismatch (missing=%s extra=%s)"
                         % (sorted(_expected_on_disk - _actual_on_disk)[:5],
                            sorted(_actual_on_disk - _expected_on_disk)[:5]))
    for _e in pub_files:
        _p = os.path.join(DST_REL, _e["path"].replace("/", os.sep))
        if sha256(_p) != _e["sha256"] or os.path.getsize(_p) != _e["bytes"]:
            raise SystemExit("FAIL CLOSED: postflight hash mismatch for %s" % _e["path"])
    if len(pub_files) != 125:
        raise SystemExit("FAIL CLOSED: postflight expected 125 copied files, found %d" % len(pub_files))

    transfer_manifest = {
        "transfer_package_version": "1.11.0",
        "transfer_date": "2026-12-18",
        "source_release": "CONTENT-RELEASE-1.11",
        "source_manifest_sha256": EXPECTED_MANIFEST_SHA,
        "public_manifest_sha256": pub_man_sha,
        "educational_layer": {"layer_id": "EDUCATIONAL-LAYER-1.2", "source_sha256": edu_sha,
                              "public_package": "Site/src/data/educational-layer-1.2.json (separate educational transfer manifest in Data/EducationalLayer/)"},
        "source_to_destination": mappings,
        "qualifications": {
            "unverified_attribution": "PUB-0132/PUB-0133 retained as bibliographic records with UNVERIFIED_ATTRIBUTION; builder sanitises their research_topic_source display text; links excluded from active statistics by existing builder/template handling.",
            "unresolved_identity": "PUB-0097 retained with DOI_NOT_AVAILABLE active fields (internal release state preserved; no live DOI link rendered).",
            "guide_sanitisations": "Applied by Scripts/transfer_educational_layer_1_2.py (public-safe guide rules); logged in Data/EducationalLayer/TRANSFER_MANIFEST.json sanitisations.",
            "overlay_semantics": "Badge/depth explanations ride with the data (audit_semantics semantics carried into Site/src/data/audit_semantics.json by the builder).",
        },
        "validation": {
            "transfer_postflight": "PASS (script-verified): 125 files copied under the explicit allowlist; "
                                   "every destination re-hashed against the public manifest; counts verified",
            "builder_and_site_validation": "run after transfer by the site builder and validators; "
                                           "results recorded in Reports/WEBSITE_VALIDATION_REPORT.md",
        },
    }
    out_dir = os.path.join(ROOT, "Data", "Transfer")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "CONTENT-RELEASE-1.11_MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(transfer_manifest, ensure_ascii=False, indent=2) + "\n")
    print("OK copied=%d excluded=%d public_manifest_sha256=%s" % (len(pub_files), len(EXCLUDED), pub_man_sha))


if __name__ == "__main__":
    main()
