---
name: oas-claim
description: Use before assigning or resuming a requirement to detect duplicates and track ownership.
---

# oas-claim

## 查重、认领与跟踪

派发或恢复任务前，明确用户目标、项目与版本、权威台账、操作者身份和写入权限。

1. 按行为、别名和路径查历史与在途任务，核对分支、评审、会话和租约。数据变更还要查迁移编号与并发写入者。
2. 比较验收条件与版本范围。等价任务复用，重叠部分拆分并关联，已完成项核对选定版本。
3. 获准后按预期版本原子登记负责人和时间，做不到就由一人统一登记。开始前复查归属，用任务编号、范围和尝试次数标识派发。每次状态变化附证据。

**交接与异常处理**　交接编号、条件、版本、负责人、状态、尝试记录和下一步。每个范围只能有一个负责人，最多一次活跃执行。确认原负责人已停且新负责人接手才转交，关闭时注明验收版本。只读查询不能发帖，状态不明不派发，超时先查原记录。

**示例**　发现“标题筛选”已有负责人，即使租约到期也先确认是否仍在开发，不能仅凭沉默重新派发。

**会话演练**　询问 S-01 进度只读台账。要执行时按项目与条件查重，核对尝试号再登记唯一实现者。版本冲突重读，重复请求返回既有记录。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
