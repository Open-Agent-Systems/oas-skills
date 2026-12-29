---
name: oas-review
description: Use for independent read-only review and verification of fixes before acceptance.
---

# oas-review

## Inputs

Base and selected full commit, trusted source, criteria, allowed inspection methods and author identity.

## Steps

1. Confirm reviewer independence. Verify both objects and intended ancestry. Compare `git diff --no-ext-diff --no-textconv "$BASE" "$CANDIDATE"` and name and mode changes. Inspect exact candidate files including scripts and configuration.
2. Trace ordinary and adverse inputs through changed boundaries. Check authorization, data loss, retries, compatibility, test relevance and disclosure. Flag binaries needing separate evidence. For data changes compare ordered versions and digests with applied history, check concurrent writes during backfill and require recovery evidence covering writes after the snapshot.
3. Report severity, file and line, triggering input, consequence and minimal verification for each defect. Separate evidence gaps.
4. Route findings to the author. On replacement inspect fix delta and full scope, rerun permitted checks and resolve or reopen each finding.

## Boundaries

Stay read-only. No code execution without isolated execution authority. Label self-review explicitly and leave independence pending.

## Handoff

Return reviewer, base, head, checks, findings, untested areas and pass, changes requested or blocked verdict.

## Acceptance

Pass only with required evidence for this version and no blockers. Approval never silently transfers.

## Recovery

On missing objects, drift or unreadable evidence stop approval and request the missing artifact. Preserve previous verdicts.
