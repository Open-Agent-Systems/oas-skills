# OAS Skills

[English](README.en.md) · [MIT 英文原文](LICENSE) · [中文参考译文](docs/LICENSE.zh-CN.md)

给开发者和智能体用的十个独立技能，覆盖从需求认领、隔离开发到验收、部署和回收的常见任务。可以直接读 Markdown，也可以把文件交给支持技能的客户端。无需安装其他 OAS 项目。

**只想评审一次？** 打开 [oas-review](skills/oas-review/SKILL.md)，提供基线和候选的完整提交 SHA、验收条件及允许的检查方式。例如，“只读检查书签搜索是否误匹配 URL，列出证据和未测项。”也可先看[十个技能的选用与交接](docs/README.md)。

## 快速开始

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
