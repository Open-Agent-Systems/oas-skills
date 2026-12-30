---
name: oas-retire
description: Use when evaluating safe removal of obsolete development worktrees after handoff.
---

# oas-retire

## 安全回收开发工作树

交接完成后，取得仓库和工作树 `TREE`、预期分支及提交 `HEAD_SHA`、整合版本 `INTEGRATED`、保护目录清单、负责人确认、保留要求和删除授权。

1. 先用 `git worktree list --porcelain` 核对登记与物理路径。主工作树、锁定、共享、符号链接、嵌套或不明确的目标一律保留。目标与发布、部署、备份、迁移检查点、回放日志或活跃目录重合或相互包含也须保留。
2. 确认所有使用者和进程已停止，无保留要求、子模块或嵌套仓库。用 `git -C "$TREE" status --porcelain=v1 --ignored --untracked-files=all` 和 `git -C "$TREE" ls-files -v` 检查改动、忽略项和索引标记。发现任何改动、未跟踪文件、忽略文件、未知标记、稀疏检出或假定未变的条目，立即停止回收。
3. 核实分支与 HEAD，用 `git merge-base --is-ancestor "$HEAD_SHA" "$INTEGRATED"` 验证已整合。单独备份所需状态并试恢复。
4. 展示目标与影响。明确获准且独占后，从目标外再次检查全部前提，仅用 `git worktree remove "$TREE"` 移除。确认登记和路径均已消失，分支及保护内容仍在。

**交接与异常处理**　交接路径、保留或移除理由、提交、整合与备份证明、恢复负责人。情况不明就保留，不强制、递归删除、批量清理或删分支。登记和路径都不存在则无需操作。移除中断时冻结清理，分别查登记和文件，获准后用保留分支及备份恢复到新位置。

**示例**　书签测试工作树含未知文件时，即使分支已合入也必须保留。

**会话演练**　确认旧候选的失败证据已归档且不被活动任务引用。核对临时目录归属与删除授权，不动共享缓存、其他工作树或真实会话。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

## Inputs

Exact repository and registered worktree, expected branch and head, integration ref, protected path inventory, owner clearance, retention and removal authority.

## Steps

1. Start with a dry inventory via `git worktree list --porcelain`. Match physical roots and registration. Reject primary, locked, shared, symlinked, nested or ambiguous targets and any overlap in either direction with releases, deployment roots, backups, migration checkpoints, replay logs or active directories.
2. Confirm all users and processes stopped, handoff accepted, no hold, no submodules or nested repositories. Inspect `git -C "$TREE" status --porcelain=v1 --ignored --untracked-files=all` and hidden index flags via `git -C "$TREE" ls-files -v`. Stop on edits, ignored files, unknown flags, sparse or assume-unchanged entries.
3. Verify exact HEAD and branch against inventory and `git merge-base --is-ancestor "$HEAD_SHA" "$INTEGRATED"` against the trusted integration tip. Preserve the branch. Verify a separate backup including any required local state and rehearse recovery.
4. Show exact target and consequences. With explicit deletion permission and exclusive access recheck all conditions immediately from outside the target. Run only `git worktree remove "$TREE"`. Verify absence from registration and filesystem and survival of protected paths and branch.

## Boundaries

Unknown state means retain. Never force, recursively delete, bulk prune or delete branches. Already absent and unregistered means no action.

## Handoff

Return kept or removed paths, reasons, head, integration proof, backup reference and recovery owner.

## Acceptance

Only the approved disposable checkout disappeared. Protected content is intact and recovery remains possible.

## Recovery

On partial removal freeze cleanup, inspect registration and filesystem separately and recover to a fresh path from the retained ref and verified backup with permission.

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
