# 04 — Alternatives and Trade-offs

| Alternative | Repo working-tree effect | Clone-size effect | Build/deploy reliability | UX / review impact |
|---|---|---|---|---|
| **A. Keep tracked (status quo)** | 18.05 MB derived files stay; every release churns ~18 MB of payload diffs | Packed ≈16.6 MB, growing with each release's payload blobs | Highest tolerance: `npm run build` works on a bare clone even if builder forgotten; PRs show data diffs for review | Dataset URLs maximally stable (Pages *and* raw git) |
| **B. Untrack derived groups; regenerate at build (builder already does)** | **−18,053,042 B (−17.7%)**; future releases add only canonical `Data/Releases/*` blobs (~6 MB/release) | **~Unchanged today** (≈16.6 MB packed — history retains past blobs); stops payload-driven *growth* | CI unaffected (builder-first already). Local: needs fail-fast guard for `public/` silence (§02); `src/data` failures are loud anyway. CONTRIBUTING flow already builder-first | PR data-diff transparency lost (reviewers run builder or read release diff instead). Pages URLs unchanged. Raw/blob payload URLs break (risk §03) |
| **C. Downloads → GitHub Release assets; untrack rest** | −18.05 MB **plus** downloads leave Pages hosting | Same as B | Release-asset URLs are versioned/per-release; site-relative links would need target changes per release (link rot by design churn) | Worse: no directory-stable dataset URL; release-asset hosting is for attachments, not a dataset tree. **Not recommended** |
| **D. History rewrite (filter-repo) after B** | Same working tree as B | Clone could drop toward canonical-only history (~10 MB class) | Breaks every existing clone/commit reference (566 tracked reports cite commit hashes; freeze/release governance assumes append-only history) | High disruption, low marginal gain. **Not recommended** |
| **E. New hosting (object storage/CDN)** | −18 MB possible | Same as B | New infra, credentials, cost, failure modes | Unjustified for a 16 MB static payload inside an existing Pages deploy. **Rejected** |

**Sizing honesty:** the often-quoted clone-cost argument is weak here — GitHub serves this repo
packed at ~16.6 MB regardless; the working-tree saving (18 MB) is real but modest, and the
durable win of B is *stopping payload blob growth* and eliminating dual-copy sync risk, not an
immediate clone shrink. Conversely B's costs are also modest and one-off: `.gitignore` entries,
one prebuild guard, CONTRIBUTING already compliant.
