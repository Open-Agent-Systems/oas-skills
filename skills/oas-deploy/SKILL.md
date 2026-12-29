---
name: oas-deploy
description: Use when planning or performing an authorized rollout of an accepted artifact to a specific environment.
---

# oas-deploy

## Inputs

Target identity, approved window and operations, accepted commit and artifact digest, current version, rollout, health and restore commands, thresholds and operator.

## Steps

1. Default to a plan. Match target account, region and environment with the operator. Bind build provenance and digest to review and test evidence. Inspect each configured command, lock ownership and active rollouts.
2. Record current pointer, configuration and data state. Verify a protected backup and rehearse restore in isolation. Resolve incompatible migrations before proceeding. Reserve new immutable version storage outside development trees.
3. Only with explicit target-specific permission acquire exclusivity, recheck state and stage verified bytes. If already active, verify health instead of redeploying. Run a bounded canary or staged smoke check before switching traffic.
4. Verify served identity, functional probe and agreed health metrics for the stated window. Record observations and release the lock when safe.

## Boundaries

No publication, pruning, implicit production access or overwriting a release directory. Unknown target, recovery or health means hold.

## Handoff

Give the operator previous and current identities, digest, checks, timing, backup reference and rollback decision without secrets.

## Acceptance

Served version matches approval and all thresholds hold for the agreed window.

## Recovery

On breach stop expansion. Under rollback authority restore the previous pointer and compatible state, then verify identity and health. If outcome is uncertain freeze changes and escalate before retrying.
