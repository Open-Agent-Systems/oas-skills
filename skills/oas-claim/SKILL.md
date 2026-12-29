---
name: oas-claim
description: Use before assigning or resuming a requirement to detect duplicates and track ownership.
---

# oas-claim

## Inputs

User outcome, project and version scope, authoritative queue or ledger, identity and allowed writes.

## Steps

1. Search open, closed and in-flight records by behavior, aliases and paths. Check branches, reviews, active sessions and leases. For shared data changes check reserved migration IDs and other writers even across different feature names. Resolve collisions before assignment. Compare criteria and version ranges before merging similar titles.
2. Reuse equivalent records. Split partial overlap into distinct criteria with dependency links. Verify completed work against the selected version.
3. Claim via authorized atomic free-to-owned transition with expected revision, owner and time. Otherwise obtain single-writer coordination. Reread ownership and live attempts before starting. Key dispatches by record, scope and attempt.
4. Track proposed → owned → active → review → verified → closed with evidence at applicable transitions. Record blockers and next owner. For transfer confirm previous owner stopped and successor accepted.

## Boundaries

Search access grants no posting permission. With incomplete visibility, stale ownership or ambiguous dispatch outcome return a proposal without dispatch.

## Handoff

Return canonical key, criteria, revision, owner, state, attempts and next check.

## Acceptance

One confirmed owner and at most one live attempt per scope. Closure cites the accepted revision.

## Recovery

Query by key before retrying a timeout. Reconcile competing claims with the coordinator. Silence or lease expiry alone cannot prove exit.
