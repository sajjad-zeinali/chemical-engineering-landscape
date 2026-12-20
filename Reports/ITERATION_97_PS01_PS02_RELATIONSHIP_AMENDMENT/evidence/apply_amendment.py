"""Iteration 97 governed amendment: reciprocal FLD-PS-01 <-> FLD-PS-02
related_to relations in CONTENT-RELEASE-1.11 (I95-F03, outcome A).

Precedent: I88/I92 in-place governed amendments (append-only records,
manifest re-hash, STATUS_SEMANTICS stage append, backups taken first in
evidence/backups/). Run from repo root:

    python -X utf8 Reports/ITERATION_97_PS01_PS02_RELATIONSHIP_AMENDMENT/evidence/apply_amendment.py

Idempotence guard: refuses to run if either target relation already
exists or the manifest round-trip check fails. Release is NOT modified
outside registry/relations.jsonl, STATUS_SEMANTICS.md and the manifest
pair (RELEASE_MANIFEST.json + MANIFEST_SELF_SHA256.txt).
"""
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
REL = ROOT / "Data" / "Releases" / "CONTENT-RELEASE-1.11"
RELATIONS = REL / "registry" / "relations.jsonl"
SEMANTICS = REL / "STATUS_SEMANTICS.md"
MANIFEST = REL / "RELEASE_MANIFEST.json"
SELF_SHA = REL / "MANIFEST_SELF_SHA256.txt"

NEW_ROWS = [
    {
        "from_id": "FLD-PS-01",
        "relation": "related_to",
        "to_id": "FLD-PS-02",
        "evidence": [
            {
                "field_document": "fields/FLD-PS-01.md",
                "section": "cross-reference table",
                "release": "CONTENT-RELEASE-1.11",
                "claims_on_row": ["CLM-PS00005", "CLM-PS00013"],
            }
        ],
        "confidence": "DOCUMENTED",
        "notes": (
            "Iteration 97 amendment (I95-F03): reciprocal related_to edge from the "
            "FLD-PS-01 cross-reference table (flowsheet-simulation handoff: synthesis "
            "supplies structural decisions that FLD-PS-02 modelling/simulation analyses "
            "and refines). The document row states uses_method (flowsheet simulation); "
            "related_to is the narrowest valid register type for a field-to-field link "
            "(uses_method targets method records). See STATUS_SEMANTICS Stage 16."
        ),
    },
    {
        "from_id": "FLD-PS-02",
        "relation": "related_to",
        "to_id": "FLD-PS-01",
        "evidence": [
            {
                "field_document": "fields/FLD-PS-02.md",
                "section": "cross-reference table",
                "release": "CONTENT-RELEASE-1.11",
                "claims_on_row": ["CLM-PS00005", "CLM-PS00013"],
            }
        ],
        "confidence": "DOCUMENTED",
        "notes": (
            "Iteration 97 amendment (I95-F03): reciprocal related_to edge from the "
            "FLD-PS-02 cross-reference table (FLD-PS-01 provides verified flowsheets "
            "that this field models and simulates). See STATUS_SEMANTICS Stage 16."
        ),
    },
]

STAGE16 = """
## Stage 16 semantics (CONTENT-RELEASE-1.11 amendment, Iteration 97)

- Reciprocal `related_to` relations FLD-PS-01 <-> FLD-PS-02 registered (I95-F03): each field's cross-reference table already listed the other field (FLD-PS-01: "uses_method (flowsheet simulation)", basis CLM-PS00005/CLM-PS00013; FLD-PS-02: "related_to; provides verified flowsheets", same basis), and each Section A scope states the sequential handoff (synthesis decides flowsheet structure; modelling/simulation builds and solves its equations; cf. CLM-PS00003 on the unified modelling/simulation/synthesis/optimization treatment). `related_to` is the narrowest valid register type for this field-to-field workflow association; the fields remain distinct and are not presented as interchangeable (PS-01 deciding what to build vs PS-02 solving the model remains stated in both scopes).
- Scope limit: only this pair was amended. Other cross-reference rows in the PS-01/PS-02 documents without register edges (PS-01<->PS-06, PS-01<->PS-03, PS-02<->PS-03, reverse PS-02->PS-07/EM-01, and the FLD-PS-04 "uses_method" rows needing type adjudication) are unchanged and deferred to a future governed amendment with their own evidence assessment. No canonical ID changed; no claim or source record added or altered.
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    rel_text = RELATIONS.read_text(encoding="utf-8")
    existing = [json.loads(l) for l in rel_text.splitlines() if l.strip()]
    for row in NEW_ROWS:
        clash = [r for r in existing
                 if r["from_id"] == row["from_id"] and r["relation"] == row["relation"]
                 and r["to_id"] == row["to_id"]]
        if clash:
            print("ABORT: target relation already present:", row["from_id"], "->", row["to_id"])
            return 1

    # Manifest round-trip guard: our dump settings must reproduce the
    # current file byte-for-byte before any edit is applied.
    man_bytes = MANIFEST.read_bytes()
    manifest = json.loads(man_bytes.decode("utf-8"))
    redump = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").replace("\n", "\r\n").encode("utf-8")
    if redump != man_bytes:
        print("ABORT: manifest round-trip mismatch (formatting differs); refusing to edit.")
        return 1

    # 1) Append relation rows (LF lines, file already ends with LF).
    additions = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in NEW_ROWS)
    with open(RELATIONS, "a", encoding="utf-8", newline="") as fh:
        fh.write(additions)

    # 2) Append Stage 16 semantics.
    with open(SEMANTICS, "a", encoding="utf-8", newline="") as fh:
        fh.write(STAGE16)

    # 3) Re-hash the two changed files in the manifest; rewrite manifest
    #    (CRLF, indent 2 — byte-identical style per round-trip guard) and
    #    the self-hash pointer.
    by_path = {e["path"]: e for e in manifest["files"]}
    for rel_path, abs_path in (("registry/relations.jsonl", RELATIONS),
                               ("STATUS_SEMANTICS.md", SEMANTICS)):
        data = abs_path.read_bytes()
        by_path[rel_path]["bytes"] = len(data)
        by_path[rel_path]["sha256"] = sha256(data)
    out = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").replace("\n", "\r\n").encode("utf-8")
    MANIFEST.write_bytes(out)
    SELF_SHA.write_text(sha256(out) + "\n", encoding="utf-8")
    print("Amendment applied. New manifest SHA-256:", sha256(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
