---
name: oas-bootstrap
description: Use when starting a project or introducing lightweight engineering documentation.
---

# oas-bootstrap

## 建立项目入口

新建或接手项目时，先明确根目录、读者、交付目标、可写范围和已知运行命令。

1. 用 `git rev-parse --show-toplevel` 或向负责人确认根目录，检查已有约定、索引、测试与未提交修改。
2. 先复用项目目录和编号。入口写前提、命令和预期结果，架构页说明组件、数据流与信任边界。新行为或多步交接才补 FEAT，影响长期选择的取舍才补 ADR，数据变更另记版本、兼容、核对与恢复计划。
3. 预览必要变更，获准后只新建缺失文件，更新约定索引，在干净沙箱中复现。不可在父目录初始化仓库或擅建远端。

**交接与异常处理**　交付路径、变更、验证结果和待核实项。确认新人能找到入口并复现，链接有效。遇到同名文件先比较，失败保留诊断，仅在获准后撤销自己的改动。

**示例**　书签新增按标题搜索，可在 `docs/features/FEAT-0001-topic.md` 写明只搜标题、空查询无结果。修正文案错字无需新建记录。

**会话演练**　核对技能来源、版本、文件摘要、工具白名单、授权人与失效时间。试读会话指南，无发现能力则手动提供文本，不自动安装。

**交接字段**　任务号、尝试号、候选、授权范围、实现者、独评者、验收人、条件号、预期、实测、证据目录、决定、下一责任人、返工上限。只填适用项。证据缺失暂停，超限交协调者。

## Inputs

Target root, audience, requested deliverable, write scope and known run or test commands.

## Steps

1. Confirm the root with the owner or `git rev-parse --show-toplevel`. Inspect existing instructions, indexes, tests and pending edits.
2. Map existing paths first. Defaults are `docs/README.md`, `docs/architecture/README.md`, `docs/adr/ADR-0001-topic.md` and `docs/features/FEAT-0001-topic.md`. Check reserved numbers.
3. Preview only missing material needed now. For the entry point give prerequisites, one safe command and expected output. For architecture describe components, data flow and trust boundaries. Record a decision only for a lasting tradeoff with options, consequences and revisit trigger. Add a feature record for a new observable contract or multi-step handoff, with goal, exclusions and examples. Reuse existing criteria for unchanged behavior. For a persisted format change or backfill link a migration plan with version, coexistence, reconciliation and recovery evidence.
4. Create approved files exclusively. Link them from the agreed index and exercise the example in a clean sandbox.

## Boundaries

A typo needs no decision or feature record. Never initialize a parent repository or implicitly create remotes.

## Handoff

Return path map, edits, command result and unverified assumptions to the next owner.

## Acceptance

A newcomer can locate and reproduce the example. Links resolve and existing work survives.

## Recovery

On collision reread both versions and propose a merge. On failure retain diagnostics and undo only identified edits with permission.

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
