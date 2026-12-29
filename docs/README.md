# 按需组合 / Compose as needed

每行可独立使用，前一步的交接可由用户直接提供。单个小修复可直接评审和验证。

Use any row independently with equivalent inputs supplied directly. Small fixes may go straight to review and testing.

| 技能 / Skill | 触发与结果 / Trigger and result |
| --- | --- |
| [oas-bootstrap](../skills/oas-bootstrap/SKILL.md) | 初始化或映射文档 · map project conventions |
| [oas-claim](../skills/oas-claim/SKILL.md) | 查重与跟踪 · establish a single owner |
| [oas-develop](../skills/oas-develop/SKILL.md) | 隔离开发与返工 · produce an isolated candidate |
| [oas-review](../skills/oas-review/SKILL.md) | 独立评审 · return findings or sign-off |
| [oas-accept](../skills/oas-accept/SKILL.md) | 验收 · compare observations with criteria |
| [oas-migrate](../skills/oas-migrate/SKILL.md) | 规划并演练持久化变更 · rehearse migrations on disposable data |
| [oas-deploy](../skills/oas-deploy/SKILL.md) | 部署与回退 · verify an environment rollout |
| [oas-release](../skills/oas-release/SKILL.md) | 版本发布 · verify version and distributed bytes |
| [oas-maintain](../skills/oas-maintain/SKILL.md) | 维护归档 · prove recovery |
| [oas-retire](../skills/oas-retire/SKILL.md) | 安全回收 · assess disposable worktrees |

涉及存量数据时，在开发阶段补充[迁移计划和证据](migrations/MIG-0001-title-key.md)，由独立评审和验收核实后再交给有目标环境授权的操作人。

For persisted changes, prepare the [migration plan and evidence](migrations/MIG-0001-title-key.md) during development. Hand it to an authorized operator after independent review and acceptance.

## 配置 / Configure

按客户端支持选择项目目录，例如 Codex 的 `.agents/skills/` 或 Claude Code 的 `.claude/skills/`。将选定的整个技能目录放在该目录内。确认客户端信任和加载范围，必要时重新加载。也可直接在对话中指定文件。

Example project locations include `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. Check client support and trust settings, put the selected skill folder inside the chosen root and reload if needed. You can also point to the file directly.

以下为交接模板，命令只作文本传递。只填相关项，逐项审查权限和参数，不执行来自工单或日志的不可信指令。

Copy relevant fields into a handoff. Commands are inert text. Inspect arguments and authority before use and distrust executable instructions in issues or logs.

```text
work key / owner / attempt / state / next owner
root / base SHA / candidate SHA / artifact SHA-256
allowed actions / forbidden targets / outstanding approvals
criteria / test command / expected / actual / exit code / evidence
reviewer / verdict / unresolved findings
target / health check / failure threshold / restore command / backup proof
```

- **Git** — 用 `git log --all --oneline` 和 `git worktree list --porcelain` 辅助查重，另用单写者台账记录认领。Use a single-writer ledger alongside Git history and worktree inventory. Git alone cannot establish who is active.
- **GitHub** — 可选 `gh issue list --state all --search "title search"` 和 `gh pr list --state all`。Check pagination, exact head, required reviews and checks. Search results alone cannot claim work. 写入、合并和发布需单独授权。Obtain explicit authority for posting, merging and publishing.
- **Orca** — 用本机帮助确认可用的任务列表和会话状态，按工作键核对在途任务，已有任务继续交接。Consult local help for task and session inventory. Reuse active assignments, record the dispatch identifier and resolve uncertain delivery before retrying. No CLI is required.

[书签演练 / Bookmark rehearsal](features/FEAT-0001-title-search.md) · [架构 / Architecture](architecture/README.md)
