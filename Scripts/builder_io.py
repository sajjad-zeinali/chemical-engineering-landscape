"""Builder IO: release verification and JSON load/dump (Iteration 62 extraction).

Behaviour-identical extraction from build_website_data.py: same paths,
same checksum gate, same JSON formatting (pretty `dump`, compact
`dump_compact`). The builder binds these names at module scope, so all
existing call sites are unchanged.
"""
import hashlib
import json
import os


class ReleaseIO:
    def __init__(self, root, release_dir):
        self.root = root
        self.release_dir = release_dir

    @staticmethod
    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()

    def verify_release(self, release_id):
        """Integrity gate: verify the immutable release before reading it."""
        with open(os.path.join(self.release_dir, "RELEASE_MANIFEST.json"), encoding="utf-8") as fh:
            manifest = json.load(fh)
        bad = []
        for entry in manifest.get("files", []):
            p = os.path.join(self.release_dir, entry["path"].replace("/", os.sep))
            if not os.path.exists(p) or self.sha256(p) != entry["sha256"]:
                bad.append(entry["path"])
        if bad:
            raise SystemExit("%s checksum mismatch; aborting: %s" % (release_id, ", ".join(bad[:10])))
        self_hash_file = os.path.join(self.release_dir, "MANIFEST_SELF_SHA256.txt")
        if os.path.exists(self_hash_file):
            with open(self_hash_file, encoding="utf-8") as fh:
                declared = fh.read().strip().split()[0]
            actual = self.sha256(os.path.join(self.release_dir, "RELEASE_MANIFEST.json"))
            if declared != actual:
                raise SystemExit("%s manifest self-checksum mismatch; aborting" % release_id)
        return manifest

    def load(self, p):
        with open(os.path.join(self.release_dir, p.replace("/", os.sep)), encoding="utf-8") as fh:
            return json.load(fh)

    def loadl(self, p):
        with open(os.path.join(self.release_dir, p.replace("/", os.sep)), encoding="utf-8") as fh:
            return [json.loads(line) for line in fh if line.strip()]

    def dump(self, path, obj):
        p = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
            f.write("\n")

    def dump_compact(self, path, obj):
        """Compact JSON for browser-fetched public payloads (Iteration 14).

        The pretty-printer above is kept for human-readable derived data
        files. Public indexes are machine-read only, so whitespace is pure
        overhead: compact separators cut the search payload by roughly a
        third before any other optimisation, with identical parsed content.
        """
        p = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
