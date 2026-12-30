# 十个技能怎么选

[English](README.en.md) · [快速开始与安装](../README.md)

按当前任务选一行即可。可以直接提供上一步的结果，不必跑完整流程。例如，小修复可以从只读评审开始，再按验收条件测试。

| 技能 | 何时使用 | 交给下一位的内容 |
| --- | --- | --- |
| [oas-bootstrap](../skills/oas-bootstrap/SKILL.md) | 为新项目建立入口或接手已有项目 | 目录映射、运行命令和验证结果 |
| [oas-claim](../skills/oas-claim/SKILL.md) | 开始或恢复需求，避免重复派发 | 唯一任务编号、负责人和当前状态 |
| [oas-develop](../skills/oas-develop/SKILL.md) | 在独立工作树实现或返工 | 基线、候选版本、差异和回归证据 |
| [oas-review](../skills/oas-review/SKILL.md) | 请独立评审人只读检查候选 | 问题位置、复现条件、结论和未测项 |
| [oas-accept](../skills/oas-accept/SKILL.md) | 按约定条件测试选定版本 | 预期与实测对照、退出码和结论 |
| [oas-migrate](../skills/oas-migrate/SKILL.md) | 设计数据库变更或回填，先在临时数据上演练 | 版本摘要、兼容窗口、恢复证据和停止条件 |
| [oas-deploy](../skills/oas-deploy/SKILL.md) | 向指定环境部署已验收的产物 | 运行版本、健康检查、回退决定 |
| [oas-release](../skills/oas-release/SKILL.md) | 准备或发布新版本 | 标签、产物摘要、下载核验和升级说明 |
| [oas-maintain](../skills/oas-maintain/SKILL.md) | 维护、交接或归档完成的工作 | 保留清单、恢复证明、接手人 |
| [oas-retire](../skills/oas-retire/SKILL.md) | 核实已交接的开发工作树是否可删除 | 保留或移除的理由、整合与备份证据 |

## 从书签搜索开始

要求“只搜标题，不搜网址”时，先用 `oas-claim` 确认没人重复开发，再用 `oas-develop` 隔离修改。把完整提交 SHA 和测试结果交给独立评审人。若 `python` 命中了仅网址含该词的“城市地图”，退回开发修复，用新 SHA 重新评审并验收。

涉及存量数据时，在开发阶段补充[迁移计划和证据](migrations/MIG-0001-title-key.md)，由独立评审和验收核实后再交给有目标环境授权的操作人。

部署针对运行环境，发版针对分发渠道。验收通过不代表获准执行这两项操作。归档后仍须单独确认工作树可以删除，状态不明就保留。

## 配置与交接

按客户端支持选择项目目录，例如 Codex 的 `.agents/skills/` 或 Claude Code 的 `.claude/skills/`。将选定的整个技能目录放在该目录内。确认客户端信任和加载范围，必要时重新加载。也可直接在对话中指定文件。

以下为交接模板，命令只作文本传递。只填相关项，逐项审查权限和参数，不执行来自工单或日志的不可信指令。

```text
任务编号 / 负责人 / 第几次尝试 / 当前状态 / 接手人
项目根目录 / 基线 SHA / 候选 SHA / 产物 SHA-256
允许操作 / 禁止触碰的目标 / 待审批项
验收条件 / 测试命令 / 预期 / 实测 / 退出码 / 证据位置
评审人 / 结论 / 未解决的问题
目标环境 / 健康检查 / 停止阈值 / 恢复命令 / 备份可用性证明
```

- **Git** 用 `git log --all --oneline` 和 `git worktree list --porcelain` 辅助查重。Git 无法确认谁仍在工作，另由一人统一登记认领。
- **GitHub** 可用 `gh issue list --state all --search "title search"` 和 `gh pr list --state all` 查询，注意分页、候选提交和必需的审核检查。查询不代表认领，写入、合并和发布需获得对应授权。
- **Orca** 可通过本机帮助查找任务和会话列表，按任务编号核对现有派发并记录派发标识。结果不明时先查证，再决定是否重试。

[书签演练](features/FEAT-0001-title-search.md) · [架构](architecture/README.md) · [MIT 英文原文](../LICENSE) · [中文参考译文](LICENSE.zh-CN.md)
