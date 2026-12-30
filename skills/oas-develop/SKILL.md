---
name: oas-develop
description: Use for scoped implementation or rework in a separate Git worktree.
---

# oas-develop

## 隔离开发与返工

确认任务归属、仓库、可信基线 `BASE`、未占用的分支 `BRANCH` 和同级路径 `TREE`、允许修改的范围及测试命令。

1. 检查远端、工作区状态、工作树登记、钩子及基线完整 SHA。确认分支、路径和任务均无冲突。
2. 获本地写入授权并核实参数后，执行 `git worktree add -b "$BRANCH" "$TREE" "$BASE"`。在新工作树确认根目录、HEAD 和干净状态，隔离修改、测试和输出。
3. 先复现失败，再最小修改并回归。数据变更只用临时数据，附迁移摘要、旧版读写限制、重试和恢复证据。检查忽略和未跟踪文件，只暂存获准路径，核查全部暂存差异。

**交接与异常处理**　获准提交后交接基线、分支、路径、完整候选 SHA、差异、证据和风险，否则标明补丁未提交。保留他人工作、共享暂存栈和真实数据，不擅自推送、合并或清理。创建中断先查登记，返工后重新评审。

**示例**　先证明网址中的 `python` 导致误命中，再限定只匹配标题，回归空查询和中文查询。

**会话演练**　低风险小修可按宿主规则定向自验。S-02 涉及可见范围，由原实现者保留 C1 失败证据，修复字段后换 C2，重跑标题与全文并同步用户指南。提交前核对授权、许可和署名。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

## Inputs

Confirmed assignment, repository, trusted base hash, unused branch and sibling path, edit scope and test command.

## Steps

1. Verify remote ownership, `git status --short --branch`, `git worktree list --porcelain` and `git rev-parse --verify "$BASE^{commit}"`. Match the approved hash. Check for branch, path and assignment conflicts.
2. With local write permission and validated values run `git worktree add -b "$BRANCH" "$TREE" "$BASE"`. Verify root, HEAD and clean status there. Keep edits, tests and outputs isolated there.
3. Reproduce the failing criterion, make the narrow change and rerun with regressions. Inspect ignored and untracked files. Stage explicit paths only when authorized and inspect `git diff --cached --check` and the full staged diff.
4. For storage changes design a versioned plan and test only on disposable data. Include the exact script digest, legacy read/write limits, retry and restore evidence. Leave target execution to the authorized operator.
5. If authorized to commit, record full HEAD and compare the complete base-to-HEAD diff. Otherwise supply a patch and flag it as uncommitted.

## Boundaries

Preserve other checkouts, shared stash and live data. Inspect hooks before use. No implicit push, merge or cleanup.

## Handoff

Send base, path, branch, candidate identity, paths, evidence and risks for independent review.

## Acceptance

Scope matches assignment. Tests cover the original failure and status accounts for every edit.

## Recovery

Inspect registrations before retrying partial creation. Preserve unexpected changes. Rework only the confirmed candidate and request fresh review.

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
