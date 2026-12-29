---
name: oas-release
description: Use to prepare or publish a versioned release from an explicitly selected commit.
---

# oas-release

## Inputs

Repository, exact commit, version policy, channel, reviewer and test evidence, build recipe, publication permissions and withdrawal plan.

## Steps

1. Verify trusted remote, selected object, reachability from the agreed branch and approval for that exact revision. Inspect local and remote tags, release records and distribution channels for collisions.
2. Build in a clean isolated checkout. Inspect the full package manifest, dependency provenance, rights, secrets and checksums. Link the artifact digest to builder inputs and acceptance checks.
3. Draft notes covering changes, compatibility, upgrade, verification and rollback. For storage changes name required migration IDs and digests, the supported version window and the point beyond which downgrade is unsafe. Publication does not authorize data changes. Preview exact refs, destination and files. With explicit authority per action create a new version tag at the selected commit and publish only verified bytes through the required gates.
4. Read back the peeled remote tag, published manifest and downloaded digest. Treat an identical verified publication as complete.

## Boundaries

No inferred license, moving tags, replacing public bytes, environment changes or bypassing reviews. Stop on conflicting version.

## Handoff

Supply version, channel, commit, digests, verification evidence, notes and outstanding publication steps.

## Acceptance

Distinguish prepared from published. Published requires all destinations to match approved bytes and version.

## Recovery

After partial failure inspect each destination before resuming missing steps. For bad public bytes seek authorized withdrawal or advisory and a fresh corrective version. Preserve history.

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
