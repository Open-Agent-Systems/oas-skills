---
name: oas-review
description: Use for independent read-only review and verification of fixes before acceptance.
---

# oas-review

## 独立只读评审

验收前或返工后，取得可信来源、基线 `BASE`、候选 `CANDIDATE` 的完整提交号、验收条件、作者身份和允许的检查方式。

1. 确认评审人与作者独立，核对提交对象和祖先关系。用 `git diff --no-ext-diff --no-textconv "$BASE" "$CANDIDATE"` 检查完整差异，核对名称、权限、脚本、配置和二进制证据。
2. 追踪正常和异常输入，检查授权、数据丢失、重试、兼容、测试覆盖和信息泄露。数据变更还须核对版本摘要、并发回填及快照后写入的恢复证据。
3. 逐项写明严重程度、文件行号、触发输入、后果和验证方法。把证据缺口单列，修复后重新核查改动和整体范围。

**交接与异常处理**　报告评审人、两个版本、检查、问题、未测项及通过、需修改或受阻的结论。只读操作，未获隔离执行授权不运行代码。自评不算独立审核。版本漂移、证据不足或仍有阻断项时不通过，不沿用旧批准。

**示例**　用 `python` 检查是否把仅网址含该词的“城市地图”列入结果；若是，要求只匹配标题并补回归用例。

**会话演练**　对 S-02 先查跨项目同名项是否进入计数，再查正文定位与撤权。C1 标题返回四条就附条件号和复现步骤退回原作者。C2 重新核对全部差异。没有隔离只做静态检查，实测留空并阻断。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
