# 03 — CI Workflow and Documentation

## Workflow verification

Parsed `.github/workflows/pages.yml` with PyYAML after edit — valid structure; build job steps
in order: checkout → setup-python → builder → setup-node → `npm ci` → **Build static site** →
Validate built site → Validate discovery relationships → **Validate question-researcher
relevance** → **Validate educational layer** → **Validate navigation integrity** →
regression_current → I15 → I96 → I99 → I101 → upload-pages-artifact. Each new validator appears
exactly once, after the build (all three require `Site/dist`), using the same
`python Scripts/…` invocation as neighboring steps. The two previously-wired validators were
not modified in any way.

## Line-ending note

`pages.yml` is CRLF throughout in HEAD (`.gitattributes` is `* -text`, autocrlf off).
`git diff --check` flags CR-at-EOL on *added* lines; the six inserted lines were therefore
written LF-only (all other lines untouched), giving a clean check with a 6-line diff and
identical YAML semantics (independently confirmed by the PyYAML parse above).

## CONTRIBUTING.md (new subsection under §2)

Added "Validators: automatic vs manual" (concise, no catalog duplication): lists the exact CI
set in execution order with the local-run instruction, then the manual-only faculty-register
validator with its purpose and the explicit warning — it currently detects known governance
drift (F05/FTM-0012 → PUB-0107 demoted in CONTENT-RELEASE-1.12) and **is not a passing release
gate** until the register is regenerated under governance; run it only when working on that
register. No other documentation changes.
