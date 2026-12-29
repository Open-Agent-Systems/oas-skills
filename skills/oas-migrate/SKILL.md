---
name: oas-migrate
description: Plan and rehearse a persistent schema change, backfill or data conversion and assess readiness for a separate operator.
---

# oas-migrate

## Inputs

Change goal, affected stores and writers, supported application versions, approved source revision and ordered migration bytes, sanitized fixture, invariants, downtime and loss limits. Mark missing facts as open. Never request credentials or a production export.

## Steps

1. Reuse the existing feature record for the user outcome. Add a decision record only for a lasting choice such as an irreversible format. For persisted changes record a short migration plan in the local equivalent of `docs/migrations/MIG-0001-topic.md`. Include owner, target class, predecessor, unique ID, digest, prerequisites, budget and stop conditions.
2. Compare the ordered manifest with the applied ledger and actual schema. Block duplicate IDs, gaps, unexpected versions, altered checksums or unexplained partial state. Verify postconditions even for an exact match. Skip proven work. Correct applied steps through a new reviewed version.
3. Design an additive change first. Specify how old and new readers and writers coexist, how to capture updates during backfill, and when to reconcile under a final write fence. Defer destructive cleanup until old clients drain and the rollback window closes under a separate approval.
4. In an authorized disposable fixture, restore a consistent backup to fresh storage. Check integrity, source identity, counts, representative reads and recovery time against the budget. Establish a write watermark. Rehearse exclusive ownership, rechecking the ledger under lock, bounded batches, durable checkpoints and atomic completion records where supported.
5. Inject interruption, competing execution and a legacy write. Compare keys, row counts, nulls, duplicates, business totals and application queries before and after the simulated switch. Explain each delta since the watermark. Verify that a retry neither duplicates rows nor overwrites newer values.

## Boundaries

Design and sandbox only. No live changes, real cutover or deletion. If fixture access is missing return a plan with untested checks. A rehearsal cannot authorize deployment.

## Handoff

Give the operator a compact record, with sensitive values removed.

```text
ID / predecessor / revision / digest / observed ledger
old and new reader-writer matrix / coexistence deadline / cleanup owner
backup reference / restore proof / write watermark / replay method
lock / batches / checkpoint / pre and post metrics / abort thresholds
switch and fallback order / approvals still needed / evidence / next owner
```

## Acceptance

Report ready for operator review only for a specific tested version with reconciled data, safe retry, proven restore and explicit compatibility limits. Record remaining target checks separately.

## Recovery

On drift, stop the simulation and preserve diagnostics. Resume only from a verified checkpoint after reconciling partial effects. For a failed switch prefer compatible application fallback. If writes occurred or cannot be ruled out, forbid direct snapshot replacement. Preserve deltas and rehearse replay or forward repair with reconciliation and fresh approval.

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
