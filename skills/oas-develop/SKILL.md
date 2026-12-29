---
name: oas-develop
description: Use for scoped implementation or rework in a separate Git worktree.
---

# oas-develop

## Inputs

Confirmed assignment, repository, trusted base hash, unused branch and sibling path, edit scope and test command.

## Steps

1. Verify remote ownership, `git status --short --branch`, `git worktree list --porcelain` and `git rev-parse --verify "$BASE^{commit}"`. Match the approved hash. Check for branch, path and assignment conflicts.
2. With local write permission and validated values run `git worktree add -b "$BRANCH" "$TREE" "$BASE"`. Verify root, HEAD and clean status there. Keep edits, tests and outputs isolated there.
3. Reproduce the failing criterion, make the narrow change and rerun with regressions. Inspect ignored and untracked files. Stage explicit paths only when authorized and inspect `git diff --cached --check` and the full staged diff.
4. For storage changes design a versioned plan and test only on disposable data. Include the exact script digest, legacy read/write limits, retry and restore evidence. Leave target execution to the authorized operator.
5. If authorized to commit, record full HEAD and compare the complete base-to-HEAD diff. Otherwise supply a patch and flag it as uncommitted.

## Boundaries

Preserve other checkouts, shared stash and live data. Inspect hooks before use. No implicit push, merge or cleanup.

## Handoff

Send base, path, branch, candidate identity, paths, evidence and risks for independent review.

## Acceptance

Scope matches assignment. Tests cover the original failure and status accounts for every edit.

## Recovery

Inspect registrations before retrying partial creation. Preserve unexpected changes. Rework only the confirmed candidate and request fresh review.

## License

```text
MIT License

Copyright (c) 2026 Open Agent Systems contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
