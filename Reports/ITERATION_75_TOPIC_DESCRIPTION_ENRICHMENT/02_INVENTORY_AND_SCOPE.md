# 02 — Reconciled inventory and scope

- Release topics (`Data/Releases/.../taxonomy/topics.json`): **248**, IDs identical to root `Data/taxonomy/topics.json` (verified set-equal). No creations/deletions since Iteration 72; `topics.json` union duplicates domain files content-identically (I73 ED-04 remains a build-hygiene note).
- Domains: BI 40 · MA 39 · PI 37 · SE 30 · EN 25 · PS 24 · EM 19 · TF 18 · RE 16. Topics/field 2–7. Every topic has 1–3 linked questions (406 total).
- Pre-edit lengths: min 98 / median 151 / max 348 chars; <120: 31 · 120–180: 151 · 180–260: 58 · ≥260: 8. "Objects of study:" prefix: 40.
- Sources per topic: 1×0 (TOP-BI-33), 25×1, 95×2, 83×3, 25×4, 11×5, 7×6, 1×7.
- Scope decision per topic: **enrich** (all <260 except where noted), **light-enrich** (EM appends preserving strong existing texts; PI-37 tail fix), **verify-keep** (TOP-PI-35 only). Even ≥260-char texts were reviewed: PI-35 kept (boundary statement load-bearing); EN-01/EM-01/EM-03/EM-19/PS-24/MA-33 received problem-clause additions; MA-33 also de-leaked.
