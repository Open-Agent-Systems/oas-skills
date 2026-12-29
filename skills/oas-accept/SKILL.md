---
name: oas-accept
description: Use when testing a selected revision against observable requirements and recording a verdict.
---

# oas-accept

## Inputs

Criteria, exclusions, selected hash or digest, review status, environment, approved commands and fixtures.

## Steps

1. Match clean checkout or artifact to full identity. Inspect commands and dependencies. Use disposable storage and synthetic data with external writes disabled.
2. Map each criterion to inputs, expected output and exit status before running. Include success, boundary, negative control and regression cases.
3. Run approved commands. Capture versions, exit codes and sanitized expected versus actual results. Check skips, side effects and stale outputs. Recheck identity and status.
4. For persisted changes compare pre/post keys and counts, empty values and query results. Exercise both client generations, competing runs, interruption, repeat execution and recovery with post-backup writes. Record the tested migration digest and gaps.
5. Distinguish failed assertions from blocked setup. Mark missing required review or unchecked criteria pending.

## Boundaries

Do not edit product code, weaken expectations or retry until green. Passing grants no deployment authority.

## Handoff

Send matrix, identity, environment, reproduction steps, evidence location and verdict to the next owner.

## Acceptance

Pass only when required rows ran and matched on the selected version with required sign-off.

## Recovery

Preserve first failure. Reset disposable fixtures before diagnostic retry. On change renew review and rerun affected and mandatory checks.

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
