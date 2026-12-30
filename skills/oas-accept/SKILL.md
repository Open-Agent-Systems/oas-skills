---
name: oas-accept
description: Use when testing a selected revision against observable requirements and recording a verdict.
---

# oas-accept

## 按条件验收

准备验收条件及排除项、选定提交或产物摘要、评审状态、环境、允许的命令和测试数据。

1. 核对干净副本或产物身份，检查命令和依赖。仅用临时存储和合成数据，关闭对外写入。
2. 事先列出正常、边界、反例和回归输入的预期输出与退出码。运行后记录版本、实际结果和脱敏证据，排查跳过项、残留输出、副作用和版本变化。
3. 数据变更须比较前后键值、行数、空值和查询，覆盖新旧客户端、并发、中断、重跑与新增写入后的恢复，记录迁移摘要。

**交接与异常处理**　交接版本、环境、复现步骤、结果对照和结论。区分断言失败与环境受阻。必要检查和独立评审齐全才通过，不授予部署权限。不改产品或放宽预期，保留首次失败，重试前重置临时数据，换版本后重新评审和复验。

**示例**　书签搜索 `地图` 应返回“城市地图”，仅网址包含的 `example.org` 和空查询应无输出。

**会话演练**　高风险 S-02 要求独评人与实现者分离。验收人重读候选和尝试号，逐项对照 E2。C1 旧批准失效。冲突重读，重复决定只返回原结果。无事务只准单人串行登记，注明并发未证。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
