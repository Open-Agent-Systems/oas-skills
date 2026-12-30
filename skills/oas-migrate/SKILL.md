---
name: oas-migrate
description: Plan and rehearse a persistent schema change, backfill or data conversion and assess readiness for a separate operator.
---

# oas-migrate

## 规划与演练数据迁移

仅在设计阶段或获准的临时环境使用。收集变更目标、存储和写入方、支持版本、源提交和有序脚本、脱敏样本、必须保持的条件、停机与损失上限。缺项标明待确认，不索要凭据或生产导出。

1. 复用需求记录，长期取舍才补决策。迁移计划写明负责人、目标类型、前置版本、唯一编号、摘要、预算和停止条件。
2. 比对清单、已执行记录和实际结构。重号、缺号、版本或摘要不符、部分执行情况不明就停止。已执行项也要核验结果，纠错用新版本。
3. 优先新增兼容字段，约定新旧读写、回填期间的增量捕获和最后停写核对。旧客户端退出且回退窗口结束后，清理仍须另行批准。
4. 先把备份恢复到空位置，检查来源、完整性、行数、查询和耗时。记录写入进度，在锁内复查记录，演练分批、检查点、原子记账、中断、并发和旧版写入。核对切换前后的主键、空值、重复、总量和查询，逐笔解释增量。

**交接与异常处理**　交接版本摘要、兼容期限、备份与恢复证明、重试与回放方式、核对结果、停止阈值、切换与回退顺序、待审批项和接手人。缺样本只交计划。有差异先停，核清局部影响后才从验证过的检查点恢复。有新增写入或无法排除时禁止直接覆盖，保留增量，另行审批回放或向前修复。演练通过仍不允许真实切换或删除。

**示例**　MIG-0001 新增可空 `title_key`。旧版改标题后旧键可能非空但过期，先按原标题读，停写核对后再重算并切换。

**会话演练**　标题扫描无需迁移。持久索引另审授权，演练空库、存量升级、中断重跑、并发改名与撤权清索引。恢复前验证新写入可保留，无法证明就停。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
