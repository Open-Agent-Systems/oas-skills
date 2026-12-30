---
name: oas-deploy
description: Use when planning or performing an authorized rollout of an accepted artifact to a specific environment.
---

# oas-deploy

## 部署与回退

默认只做计划。明确目标账号、区域、环境、操作人与授权窗口，取得验收版本、产物摘要、当前版本、部署与恢复命令、健康阈值。

1. 核实构建来源、评审和验收证据，检查命令、锁与正在部署的任务。记录当前指向、配置和数据。保护备份并隔离试恢复，版本目录放在开发树外且不可覆盖。
2. 取得针对目标的明确授权后独占执行，重新核对状态与产物。数据变更须有独立授权、已审核方案、兼容范围、写入进度和恢复证明。锁内比对版本顺序、摘要、已执行记录及真实数据，遇到偏差或部分执行就停。
3. 已生效的版本只查健康。切流前小范围试运行，由获准人员控制写入并核对增量和兼容性。切流后按约定时长核实版本、功能、健康指标、行数与关键查询，安全后释放锁。

**交接与异常处理**　交付前后版本、摘要、时间、检查结果、备份引用与回退决定，去除敏感信息。不得擅自发版或清理。超阈值停止扩大范围，获准后仅切回兼容的应用版本并核验。存在新增写入或状态不明时禁止直接恢复旧快照，保留增量，升级处理并核对后再开放流量。

**示例**　书签服务探针返回错误标题时暂停切流；若已有新书签，先保护这些写入，再评估回放或修复。

**会话演练**　用已验收制品摘要匹配目标环境授权。先用隔离项目验证标题和全文、跨项目拒绝与健康指标。权限泄漏立即停止扩量，核对旧版可读性再恢复。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
