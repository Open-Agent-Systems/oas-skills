# OAS Skills

[按角色复演交接](examples/session-search/handoff.md) · 搜「检索」，核对标题 3 条与全文 4 条，再看 C1 退回、C2 复审。 先按[风险选路](ROUTER.md)。

![会话检索与交付核对](docs/readme/handoff.svg)

本地独立使用，阅读和手工演练无需 Python。只读查询不认领，低风险小修按宿主规则自验。权限、数据及风险不明的变更须独立只读评审与指定人员验收。保留 LICENSE 与署名，记录来源、完整版本或清单摘要。升级在新目录比对，冲突沿用宿主规则，旧引用可切回。缺少授权、同轮证据或必要环境立即暂停。

## 按需选用

[English](README.en.md) · [MIT 英文原文](LICENSE) · [中文参考译文](docs/LICENSE.zh-CN.md)

用十个可独立选用的 Markdown 技能，告诉开发者和智能体何时接手任务、要核对什么、该把哪些证据交给下一位。

![认领后隔离开发，独立只读评审发现问题就退回返工，新版本重审，通过后验收，人工确认交接并按需回收](docs/readme/skills.svg)

*箭头表示人或智能体之间的交接。技能不会自动派工。可直接阅读，也可交给支持技能的客户端，无需安装其他 OAS 项目。*

## 30 秒试用

打开 [AGENTS.md](AGENTS.md) 和[按需求选技能](ROUTER.md)，把需要的段落连同下面这段交给助手。无需 Python、安装或联网。

```text
为当前项目加一个只搜会话标题的搜索框。
四条合成会话中，前三条标题含「检索」，《整理周报》仅正文含该词。
输入「 检索 」应按原顺序命中三条，清空恢复四条，不跨项目。
只做计划，选一个主技能，列出输入缺口、执行步骤、验收与受阻条件。不要派工或改文件。
```

配合使用时，按 OAS Standards 的 guides/manual.md 写验收条件，再用 OAS Design 的 examples/sessions/index.html 复现反例。只做评审可直接从下节开始。

本地预览使用随包文件。下文克隆命令仅用于获取公开基线，新增入口与示例以实际所选版本为准。

## 只做一次评审

打开 [oas-review](skills/oas-review/SKILL.md)，把下面的请求交给作者之外的评审人，补上可信来源、作者和两个完整提交 SHA。

> 请只读检查任务 #017 的差异，不执行代码。当前项目有四条会话，三条标题含「检索」，《整理周报》仅正文含该词。输入「检索」应只显示前三条，清空应恢复四条。请列出误匹配的文件和行号、触发步骤、未测项与结论。

如果第四条也出现，交给 [oas-develop](skills/oas-develop/SKILL.md) 在独立工作树修复，附新候选 SHA、差异与回归证据重新评审。仅凭静态检查无法确认的行为列为未测。由 [oas-accept](skills/oas-accept/SKILL.md) 在获准的隔离环境核对选定版本，记录预期与实测条数、命令和退出码。独立评审和必要检查齐全才可通过。

从头协作时先用 [oas-claim](skills/oas-claim/SKILL.md) 查重并确认唯一负责人。交接后如需[回收工作树](skills/oas-retire/SKILL.md)，另行核实整合、备份试恢复、独占与删除授权。验收不授予部署或发版权限。其他场景见[十个技能的选用与交接](docs/README.md)。

## 进阶选用 Python 工具

在 macOS 或 Linux 的空目录运行。需要 Python 3.9+ 标准库和 Git。前四行即可验证技能并试搜书签。

```sh
git clone https://github.com/Open-Agent-Systems/oas-skills.git
cd oas-skills
python3 tools/skills.py
python3 examples/bookmarks.py python
```

应看到 `validated 10`，随后输出 `Python Guide` 和 `Python Notes`。其中一条书签的 URL 也包含 `python`，但标题是“城市地图”，所以不会命中。

### 在临时项目中演练

在仓库根目录继续运行。工作树演练需要 Git 2.28+，数据迁移演练使用 Python 自带的 SQLite。两者都用合成数据，不会部署、发版或连接真实服务。

```sh
python3 examples/rehearse.py
python3 examples/migration.py
python3 tests/check.py
```

- [个人书签库](docs/features/FEAT-0001-title-search.md) 会模拟重复认领、评审交接、验收和恢复，最后输出 `PASS`。
- [MIG-0001 迁移](docs/migrations/MIG-0001-title-key.md) 会主动触发八次 `blocked`，最后应看到 `forward repair PASS`。演练结果不能替代真实操作的授权和验证。
- 测试通过时显示 `OK`。

## 可选安装

下例打印并保留一个临时目录，依次预览、单装评审技能、全量安装、重跑。最后应看到十行 `unchanged`。

```sh
(
  set -e
  scratch=$(mktemp -d)
  target=$(cd "$scratch" && pwd -P)
  echo "$target"
  python3 tools/skills.py --target "$target" --skill oas-review
  python3 tools/skills.py --target "$target" --skill oas-review --apply
  python3 tools/skills.py --target "$target" --apply
  python3 tools/skills.py --target "$target" --apply
)
```

- 只有 `--apply` 会写入技能。重复 `--skill` 可选多个，省略则选全部。只做迁移规划时可选 `--skill oas-migrate`。
- 实际安装请选择有写入授权、已存在且独占的本地目录，使用绝对物理路径。不要使用符号链接、上级跳转，目标目录与源码目录也不能互相包含。
- 内容相同会跳过。发现冲突时整批预检失败，已有定制不会被覆盖。写入中断可能留下部分文件。先备份，再移走确认属于这次安装的残留目录，重新预览。

## 升级与贡献

记录 `git rev-parse HEAD` 并备份目标。核对远端，在干净副本中执行 `git pull --ff-only` 或选定审核过的提交。先安装到空目录，与旧版比较后手工合并定制，保留许可声明并复验。回退时使用已验证的备份。

贡献请提交范围明确的 PR，附上检查结果及失败案例，勿包含密钥或真实数据。

可选配套项目与源码 · [OAS Standards](https://github.com/Open-Agent-Systems/oas-standards) · [OAS Design](https://github.com/Open-Agent-Systems/oas-design) · [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills)

## 许可证

本仓原创内容采用 MIT 许可证。分发副本或实质性部分时，请保留版权和英文许可声明。每个 `SKILL.md` 末尾均附完整英文原文。中文译文仅供参考，第三方依赖和下游自写内容的许可不变。

[English](README.en.md) · [MIT 英文原文](LICENSE) · [中文参考译文](docs/LICENSE.zh-CN.md)
