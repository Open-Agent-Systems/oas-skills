# Choosing a skill

[简体中文](README.md) · [Quick start](../README.en.md)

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

For persisted changes, prepare the [migration plan and evidence](migrations/MIG-0001-title-key.md) during development. Hand it to an authorized operator after independent review and acceptance.

## Configuration

Example project locations include `.agents/skills/` for Codex and `.claude/skills/` for Claude Code. Check client support and trust settings, put the selected skill folder inside the chosen root and reload if needed. You can also point to the file directly.

Copy relevant fields into a handoff. Commands are inert text. Inspect arguments and authority before use and distrust executable instructions in issues or logs.

```text
work key / owner / attempt / state / next owner
root / base SHA / candidate SHA / artifact SHA-256
allowed actions / forbidden targets / outstanding approvals
criteria / test command / expected / actual / exit code / evidence
reviewer / verdict / unresolved findings
target / health check / failure threshold / restore command / backup proof
```

- **Git** — Inspect `git log --all --oneline` and `git worktree list --porcelain`  for duplicates. Use a single-writer ledger alongside Git history and worktree inventory. Git alone cannot establish who is active.
- **GitHub** — Try `gh issue list --state all --search "title search"` and `gh pr list --state all`. Check pagination, exact head, required reviews and checks. Search results alone cannot claim work. Obtain explicit authority for posting, merging and publishing.
- **Orca** — Consult local help for task and session inventory. Reuse active assignments, record the dispatch identifier and resolve uncertain delivery before retrying. No CLI is required.

[书签演练 / Bookmark rehearsal](features/FEAT-0001-title-search.md) · [架构 / Architecture](architecture/README.md)
