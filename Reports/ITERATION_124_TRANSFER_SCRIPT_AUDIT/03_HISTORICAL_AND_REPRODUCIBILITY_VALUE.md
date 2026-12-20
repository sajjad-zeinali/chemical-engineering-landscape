# 03 — Historical and Reproducibility Value

## What only these scripts record

1. **The exact allowlist/exclusion discipline** for 1.11/1.12 (which internal files were withheld —
   correction history, derived provenance — and why, per file). `Data/Transfer/*_MANIFEST.json`
   records outcomes; the scripts encode the rules and the fail-closed gates (exact file-set checks,
   stale-destination refusal, count contracts 133→125).
2. **README/guide sanitisation rules** — 1_11's internal-path replacement and, most importantly,
   the edu script's I37 guide-body sanitisation specification (`sanitise_guide_body`: public-safe
   rewrite rules). `Data/EducationalLayer/TRANSFER_MANIFEST.json` logs *applied* sanitisations;
   the script is the only executable statement of the *rules*. Deleting it makes the sanitisation
   policy unrecoverable except by reverse-engineering outputs.
3. **Pinned source-of-truth hashes** binding each public release to its internal counterpart
   (manifest + self-checksum + edu-layer hash) — the provenance chain `CONTRIBUTING.md` §1
   describes ("controlled, checksum-verified transfer"). Git history retains the scripts' text
   even after deletion, but discoverability for a future auditor/maintainer drops sharply;
   archival keeps the chain legible in-tree.
4. **Template lineage:** 1_12's docstring cites 1_11 as precedent; a future 1.13 transfer would
   cite 1_12. The archive (I62) already exists precisely to preserve such lineage without implying
   active-pipeline status.

## Maintenance burden of keeping them (all options)

Runtime burden is **zero** in every option: nothing imports, executes, or tests them in CI.
The only real-world costs of the status quo are (a) discoverability confusion — a new maintainer
may read a pinned, single-release script in `Scripts/` as a current entry point (mitigated by
archiving + README notes, exactly as I62 did for 15 phase scripts), and (b) 73,341 B of tree
space (0.07% of the tracked tree; immaterial).

## Reproducibility if removed

Outputs themselves remain fully reproducible **without** the scripts (releases are in-tree; the
builder regenerates the site from them) — so deletion would not endanger recovery of the *site*.
What deletion would lose is recovery of the *transfer process*: how a future release should be
assembled, excluded, sanitized, and pinned. That is process provenance, valued by this project's
governance model (frozen baselines, transfer manifests, correction history all exist to preserve it).

## The untracked sibling

`Scripts/transfer_educational_layer_1_1.py` (untracked, pre-existing) is the 1.1 predecessor
instrument. `transfer_educational_layer_1_2.py` depends only on the 1.1 **data file's hash**, not
on that script. The 1_1 script is outside this audit's three-file scope and remains untouched
under preservation rules; if the owner later commits it, `Scripts/archive/` is its natural home too.
