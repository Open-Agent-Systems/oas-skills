---
name: oas-bootstrap
description: Use when starting a project or introducing lightweight engineering documentation.
---

# oas-bootstrap

## Inputs

Target root, audience, requested deliverable, write scope and known run or test commands.

## Steps

1. Confirm the root with the owner or `git rev-parse --show-toplevel`. Inspect existing instructions, indexes, tests and pending edits.
2. Map existing paths first. Defaults are `docs/README.md`, `docs/architecture/README.md`, `docs/adr/ADR-0001-topic.md` and `docs/features/FEAT-0001-topic.md`. Check reserved numbers.
3. Preview only missing material needed now. For the entry point give prerequisites, one safe command and expected output. For architecture describe components, data flow and trust boundaries. Record a decision only for a lasting tradeoff with options, consequences and revisit trigger. Add a feature record for a new observable contract or multi-step handoff, with goal, exclusions and examples. Reuse existing criteria for unchanged behavior. For a persisted format change or backfill link a migration plan with version, coexistence, reconciliation and recovery evidence.
4. Create approved files exclusively. Link them from the agreed index and exercise the example in a clean sandbox.

## Boundaries

A typo needs no decision or feature record. Never initialize a parent repository or implicitly create remotes.

## Handoff

Return path map, edits, command result and unverified assumptions to the next owner.

## Acceptance

A newcomer can locate and reproduce the example. Links resolve and existing work survives.

## Recovery

On collision reread both versions and propose a merge. On failure retain diagnostics and undo only identified edits with permission.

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
