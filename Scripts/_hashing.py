"""Shared SHA-256 file hashing for the validation pipeline (Iteration 101,
I100-F04).

Single implementation of the chunked file hash that was previously copied
verbatim into builder_io, validate_website, verify_freeze_checksums, both
release-transfer scripts and other tools. Semantics are unchanged from every
former copy: binary read in 1 MiB chunks, hex digest. Scripts in this
directory import it as `from _hashing import sha256_file` (Scripts/ is
sys.path[0] when run as `python Scripts/<name>.py`).
"""
import hashlib


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data):
    """SHA-256 hex digest of an in-memory bytes object (Iteration 119, B-01).

    Byte-input counterpart of sha256_file, for canonical-JSON fingerprints
    (validate_term_glosses). Identical digest format: lowercase hex.
    Added additively; sha256_file semantics are unchanged.
    """
    return hashlib.sha256(data).hexdigest()
