---
name: oas-retire
description: Use when evaluating safe removal of obsolete development worktrees after handoff.
---

# oas-retire

## Inputs

Exact repository and registered worktree, expected branch and head, integration ref, protected path inventory, owner clearance, retention and removal authority.

## Steps

1. Start with a dry inventory via `git worktree list --porcelain`. Match physical roots and registration. Reject primary, locked, shared, symlinked, nested or ambiguous targets and any overlap in either direction with releases, deployment roots, backups, migration checkpoints, replay logs or active directories.
2. Confirm all users and processes stopped, handoff accepted, no hold, no submodules or nested repositories. Inspect `git -C "$TREE" status --porcelain=v1 --ignored --untracked-files=all` and hidden index flags via `git -C "$TREE" ls-files -v`. Stop on edits, ignored files, unknown flags, sparse or assume-unchanged entries.
3. Verify exact HEAD and branch against inventory and `git merge-base --is-ancestor "$HEAD_SHA" "$INTEGRATED"` against the trusted integration tip. Preserve the branch. Verify a separate backup including any required local state and rehearse recovery.
4. Show exact target and consequences. With explicit deletion permission and exclusive access recheck all conditions immediately from outside the target. Run only `git worktree remove "$TREE"`. Verify absence from registration and filesystem and survival of protected paths and branch.

## Boundaries

Unknown state means retain. Never force, recursively delete, bulk prune or delete branches. Already absent and unregistered means no action.

## Handoff

Return kept or removed paths, reasons, head, integration proof, backup reference and recovery owner.

## Acceptance

Only the approved disposable checkout disappeared. Protected content is intact and recovery remains possible.

## Recovery

On partial removal freeze cleanup, inspect registration and filesystem separately and recover to a fresh path from the retained ref and verified backup with permission.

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
