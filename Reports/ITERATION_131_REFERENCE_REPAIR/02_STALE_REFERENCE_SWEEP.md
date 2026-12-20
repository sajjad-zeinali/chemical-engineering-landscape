# 02 — Stale Reference Sweep

Sweep: all tracked files (excluding `Reports/` history and the archived documents themselves)
searched for the four archived filenames, post-repair.

| Hit | Class | Disposition |
|---|---|---|
| `RESEARCH_METHODOLOGY.md:167` → new archived path | **Repaired (I131)** | NOWPATH ✓ resolves |
| `RESEARCH_METHODOLOGY.md:186` → new archived path | **Repaired (I131)** | NOWPATH ✓ resolves |
| `DATA_AND_WEBSITE_ARCHITECTURE.md:109` → new archived path | Repaired (I130) | NOWPATH ✓ resolves |
| `Scripts/archive/build_phase2_derived.py:4`, `build_phase2_mapping.py:3` — bare `FACULTY_DATA_INTEGRATION_PLAN.md` in docstrings | Historical | **Preserved verbatim** — archived scripts' contents are frozen records; not live pointers |
| CHANGELOG / transfer manifests / `Reports/**` | Historical | Preserved verbatim per I129/I130 (outside sweep scope, unchanged) |

**Result: zero dangling live references** to the four archived root documents remain in active
documentation, scripts, or CI. The two archived-script docstring mentions are provenance text
inside frozen historical tools, not navigational pointers.
