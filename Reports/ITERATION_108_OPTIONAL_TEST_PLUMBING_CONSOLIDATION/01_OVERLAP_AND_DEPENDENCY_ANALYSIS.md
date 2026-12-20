# 01 — Overlap and dependency analysis

Candidates examined are exactly those named in roadmap Step 5
(Iteration 103 `07_…md`): (a) website §8 ↔ regression-15 cross-references,
(b) optional hash-helper migration in `regression_current` /
`regression_iteration_15`, (c) `load()`-helper extraction (roadmap
negative recommendation, re-examined).

## 1. Website §8 vs regression-15 — assertion-level mapping

`validate_website.py` §8 (lines 230–292, “Iteration 15 spot checks run”)
runs inside the website gate on **derived data + built HTML**
(`field_guides.json`, `links.json`, rendered pages via the cached
`_dist_raw/_dist_text`). `regression_iteration_15.py` (301 lines, 25
checks) runs standalone and **recomputes expectations from the canonical
release** (`Data/Releases/CONTENT-RELEASE-1.12`, its hard-coded `REL`),
explicitly “without trusting the builder’s own outputs” (its docstring).
The assertion sets intersect by topic, not by derivation:

| Fact domain | §8 (website gate) | Regression-15 | Independent? |
|---|---|---|---|
| Guide claim arithmetic | Internal consistency: `linked == direct + subfield` per guide (derived#s only) | Recomputed from `claims.jsonl` for **all 67 fields** (direct/sub/linked claims + sources) | **Yes** — §8 catches inconsistent derived numbers; R15 catches *wrong-but-consistent* numbers |
| EM-01 breakdown | Displays `9/3/12` values; errors only on missing HTML needles | Asserts exact `(9,3,12)` + sources `(4,6)` from release | **Yes** — absolute expectation exists only in R15 |
| TF-01 researcher links | `faculty_count` (guide) == count in derived `links.json` | `faculty_count == len(canonical links) == 10` (absolute) | **Yes** — §8: cross-artifact agreement; R15: canonical truth |
| EM-01 HTML (Start-here panel, §A section, “5 of 25” disclosure, doc-derived label) | **HTML assertions — unique to §8** | none (R15 never reads HTML) | **Yes — §8-only failure class** |
| TF-01 pathway (no dangling citation remnants; `xref-id` linkification) | HTML assertions — unique | none | **Yes — §8-only** |
| Trends unsupported hidden by default; PUB-0003 online-first text; MTH-010 section kind; TEC-001 completeness note; evidence verification-depth legend | HTML assertions — unique | R15 checks the underlying *data* (trend classifications, DOI states) but not these renderings | **Yes — §8-only rendering class** |
| Registered method/tech counts, DOI-status counts, summaries, coverage classification, zero-method fields (majority of R15’s 25) | not in §8 | canonical recomputation | **Yes — R15-only failure class** |

**Conclusion:** this is *overlapping test coverage of the same facts
through independent derivations*, i.e. defence-in-depth — not duplicated
implementation. There is no shared code to extract: §8 reads derived
JSON/HTML with string needles; R15 recomputes sets from release records.
A merge would either (i) delete §8’s rendered-HTML class from the gate
that runs on every CI build, or (ii) import release-recomputation
fixtures into the validator, coupling the gate to suite-era expectations
(R15 is pinned to the 1.12 release by design, with an explicit guard).
Either direction *weakens* independent detection. **Preserve both,
unchanged** (I103 C-05 disposition stands, now re-derived from source).

## 2. Execution paths, costs, CI coverage

| Path | Runs where | Cost (measured I107/I108) | Failure propagation |
|---|---|---:|---|
| §8 inside `validate_website.py` | Manual + CI build job (before regressions) | part of 4.1–6.2 s total validator | Errors appended → report verdict FAIL (see §5 note on exit code) |
| `regression_iteration_15.py` | Manual + CI (I104 step, after validator) | 0.30–0.52 s | `sys.exit(1)` on any failed check — hard CI failure |
| `regression_current.py` | Manual + CI (I104 step) | 1.3–3.2 s | exit 1 on failure |

Consolidating would save at most the duplicated *topic* assertions
(~0.3 s of R15) while re-coupling two deliberately separate surfaces.
No measurable execution benefit exists.

## 3. Hash-helper candidates

| Candidate | Current form | Call sites | Benefit if migrated | Disposition |
|---|---|---|---|---|
| `regression_iteration_15.sha256` (lines 45–50) | verbatim 1 MiB-chunk helper | 1 (current-release guard, line 61) | −6 lines; 0.00 s runtime | **Decline** — historical regression guard (I39 repoint; docstring warns historical variants must not reuse this file’s guard); this iteration’s preservation rule forbids modifying historical regression scripts |
| `regression_current.sha` (lines 39–44) | identical algorithm | 1 (R00b manifest verify, line 71) | −6 lines; 0.00 s; couples a stdlib-only CI suite to untracked `_hashing` | **Decline** — fails the measurable-benefit bar; equivalence is not in doubt (proven I101/I106 pattern), value is |

## 4. `load()` plumbing

15+ distinct `load`/`loadj`/`load_json` helpers across active scripts
(grep inventory in evidence), binding different bases (release dir,
repo root, `Site/src/data`, per-suite data dir) and differing edge
behaviour (defaults, BOM, JSONL). They are similar-looking, not
identical. Extraction was already a roadmap negative recommendation;
re-examination confirms it: a shared helper would need base parameters
that recreate the same call shapes. **Decline.**

## 5. Observation recorded (not a Step-5 candidate, no change made)

`validate_website.py` never exits non-zero on its own accumulated
errors: it writes the report, prints `errors N`, and ends (no
`sys.exit` in the file; subprocess exit codes are recorded as checks).
Its FAIL verdict is therefore visible in the report/log but does not by
itself fail a CI step — the I104 regression steps (which do exit 1) are
currently the hard gate behind it. Changing exit semantics is a
behaviour/CI-contract change outside Step 5’s candidate list; it is
recorded here for a future explicitly scoped decision and was **not**
modified in this iteration.
