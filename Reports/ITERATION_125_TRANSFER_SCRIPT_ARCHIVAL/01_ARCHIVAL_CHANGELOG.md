# 01 — Archival Changelog

## Preflight (matched I124 exactly)

HEAD `b644fbf`, `main...origin/main` in sync, staged = **164** (I123 untrack deletions),
unstaged = 10, untracked = 353. No discrepancy → proceeded.

## Moves executed (`git mv`, exact paths, contents untouched)

| Old path | New path | SHA-256 (pre = post, verified) |
|---|---|---|
| `Scripts/transfer_release_1_11.py` | `Scripts/archive/transfer_release_1_11.py` | `d954d39f483465fe8ae773c4f5b221a5c943e7f67fea73f2f4ddad9f5b3eed7b` |
| `Scripts/transfer_release_1_12.py` | `Scripts/archive/transfer_release_1_12.py` | `a5cda8d098cf7cea7da19ab6313bbcd4d3cad60e0af57b4585d191e0806e740f` |
| `Scripts/transfer_educational_layer_1_2.py` | `Scripts/archive/transfer_educational_layer_1_2.py` | `721d2f816880549f1e9bc0c2112b87d7b3da7466df64e64233d6f580a5ff4698` |

Post-move: all three old paths absent; all three archived paths present; hashes identical →
Git records each as a rename (`R old -> new`), preserving history through rename detection.

## Documentation edits (unstaged modifications, 2 files)

1. **`Scripts/archive/README.md`** — appended "Iteration 125 addition" section in the established
   I62/I63 style: per-script original/new paths, purpose + target, executed commits
   (`d942c48` / `3eeaf50` / `d942c48`), archival rationale, explicit statement that the three are
   **not** freeze-pinned and need no amendment, `transfer_release_1_12.py` identified as the most
   recent historical template — **not** a supported current workflow and **not reusable unchanged**
   (future use only after move-back + review/adaptation of pinned hashes, manifests, paths,
   allowlists, release-specific rules). The pre-existing note about untracked
   `transfer_educational_layer_1_1.py` retained verbatim.
2. **`Data/EducationalLayer/README.md:23`** — path updated to
   `Scripts/archive/transfer_educational_layer_1_2.py` with "(archived in Iteration 125; see
   `Scripts/archive/README.md`)" appended; surrounding explanation preserved.

No other files edited. Script contents (including their internal historical path strings) untouched.
