---
name: oas-maintain
description: Use for periodic maintenance, ownership transfer or archival of completed engineering work.
---

# oas-maintain

## 维护与归档

定期检查、移交或归档时，确认范围、保留策略、负责人、未结事项、可信归档位置、访问限制和恢复办法。

1. 清点任务、分支、决策、依赖、支持期限和事故，确认关闭条件及禁止处置的记录。
2. 标明每项继续使用、暂缓或可归档的理由、责任人和复查时间。保留权威链接、发布目录、回退证据及兼容和恢复期内的迁移历史与回放材料。
3. 经授权后复制到新的受限位置，减少个人数据，排除密钥。记录源版本、摘要、保留期限和取回步骤。另选空目录试恢复，核对清单、摘要及可用性，再更新获准的索引。

**交接与异常处理**　交接清单、遗留事项、归档位置、恢复证明、保留要求和接手人。不得部署、删除原件、改生产配置或擅自关闭活跃任务。校验或访问失败时保留原件，标注副本不完整，修复后重试恢复。

**示例**　书签功能验收后，可恢复 Git 备份并核对提交和文件摘要。通过后仍不能据此删除开发工作树。

**会话演练**　交接会话索引维护人、授权到期、兼容窗口与脱敏证据位置。保留失败轮次和新轮次，抽查 E1、E2 能分别复读，注明未实测项。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

## Inputs

Scope, retention policy, owners, open obligations, trusted archive destination, access restrictions and restore method.

## Steps

1. Inventory active assignments, branches, decisions, dependencies, support windows and outstanding incidents. Confirm closure criteria and identify records under hold.
2. Classify each item as active, deferred or eligible for archive with reason and owner. Propose isolated follow-up changes for drift. Keep migration history, restore evidence and replay inputs protected through the compatibility and recovery windows. Keep canonical links and a next review date.
3. With archive authority copy eligible records into fresh restricted storage. Minimize personal data and exclude secrets. Record source revisions, checksums, retention dates and retrieval instructions.
4. Restore into a separate empty location and compare manifest, checksums and usability. Only then mark the archive verified and update approved indexes.

## Boundaries

Do not deploy, delete originals, change production configuration or silently close live work. Preserve release directories and rollback evidence.

## Handoff

Deliver inventory, open actions, archive reference, restore proof, retention holds and named successor role.

## Acceptance

Every item has a disposition and owner. Archived items are recoverable and links remain usable.

## Recovery

If integrity or access fails retain originals, flag incomplete copies, repair access with the owner and repeat restoration before closure.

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
