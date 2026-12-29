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
