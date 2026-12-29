---
name: oas-deploy
description: Use when planning or performing an authorized rollout of an accepted artifact to a specific environment.
---

# oas-deploy

## Inputs

Target identity, approved window and operations, accepted commit and artifact digest, current version, rollout, health and restore commands, thresholds and operator.

## Steps

1. Default to a plan. Match target account, region and environment with the operator. Bind build provenance and digest to review and test evidence. Inspect each configured command, lock ownership and active rollouts.
2. Record current pointer, configuration and data state. Verify a protected backup and rehearse restore in isolation. For persisted changes require a reviewed plan, tested version range, write watermark, restore proof and separate execution authority. Reserve new immutable version storage outside development trees.
3. Only with explicit target-specific permission acquire exclusivity, recheck state and stage verified bytes. Under the lock compare ordered IDs and checksums to applied history and verify actual schema and data. Stop on drift or partial effects. Skip only verified steps. Require the approved operator to reconcile concurrent writes at the cutover fence and confirm old and new compatibility. If already active, verify health instead of redeploying. Run a bounded canary or staged smoke check before switching traffic.
4. Verify served identity, functional probe and agreed health metrics for the stated window. Compare pre/post counts, key invariants, write deltas and representative reads against the plan. Record observations and release the lock when safe.

## Boundaries

No publication, pruning, implicit production access or overwriting a release directory. Unknown target, recovery or health means hold.

## Handoff

Give the operator previous and current identities, digest, checks, timing, backup reference and rollback decision without secrets.

## Acceptance

Served version matches approval and all thresholds hold for the agreed window.

## Recovery

On breach stop expansion. With rollback authority switch back only to a compatible application and verify identity, data and health. Never directly restore a snapshot over newer or uncertain writes. Preserve deltas for approved replay or forward repair and reconcile before reopening traffic. If outcome is uncertain freeze changes and escalate before retrying.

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
