---
name: oas-release
description: Use to prepare or publish a versioned release from an explicitly selected commit.
---

# oas-release

## 准备和发布版本

明确仓库、指定提交、版本规则、渠道、评审与测试证据、构建步骤、发布权限和撤回方案。

1. 核对远端、指定提交与约定分支关系、该版本的批准记录，排查本地和远端标签、发布记录及渠道冲突。
2. 在干净隔离副本构建，检查完整清单、依赖来源、许可、敏感数据和摘要，关联构建输入与验收证据。
3. 说明变化、兼容、升级、验证和回退。涉及数据时写明迁移编号与摘要、兼容期限和禁止降级的节点。预览目标、引用和文件，逐项获准后才为指定提交创建新标签并按流程分发核验过的产物。
4. 回读远端标签最终指向的提交、发布清单和下载摘要。已核实完全相同就不重复发布。

**交接与异常处理**　交接版本、渠道、提交、摘要、验证结果、说明和待办。所有渠道均一致才能标为已发布。不得移动标签、覆盖公开产物、推断授权、跳过评审或改环境。冲突就停，部分失败先查各渠道。错误产物另行获准撤回或公告，用新版本修正。

**示例**　书签客户端新版本要求 MIG-0001 时，写明前置条件；发布应用不代表获准修改数据库。

**会话演练**　按候选核对测试、标签、包版本、稳定指南、许可与署名。草稿单列。渠道已有同名不同摘要即停，获准公开后重新下载验摘要，部署另记。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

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
