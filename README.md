# OAS Skills

十个独立的开发技能，按需串联。只要能读取 Markdown 即可使用。

Ten standalone software delivery skills. Read one as Markdown or combine several through explicit handoffs.

## 许可 / License

本仓原创内容采用 [MIT 许可证](LICENSE)。复制全部或实质部分时，请保留版权和许可声明。每个 `SKILL.md` 末尾均附完整许可，单独复制时也请保留。第三方依赖和下游项目自写内容的许可不受影响。

Original material in this repository uses the [MIT License](LICENSE). Retain the copyright and permission notices in all copies or substantial portions. Each `SKILL.md` includes the full license at the end. Keep it when copying a skill separately. Third-party dependencies and downstream authors’ own work retain their respective terms.

## 快速开始 / Quick start

从空的工作目录运行。只读技能无需安装。以下可选工具使用 Python 3.9+ 标准库、macOS 或 Linux，演练还需要 Git 2.28+。

Start in an empty working directory. Reading a skill requires no installation. Optional tools use Python 3.9+ on macOS or Linux with no packages. The rehearsal needs Git 2.28+.

```sh
git clone https://github.com/Open-Agent-Systems/oas-skills.git
cd oas-skills
python3 tools/skills.py
python3 examples/bookmarks.py python
python3 examples/rehearse.py
python3 examples/migration.py
python3 tests/check.py
```

应看到 `validated 10`、两行 `Python Guide` 和 `Python Notes`、演练末尾 `PASS` 和测试 `OK`。演练在临时项目使用合成数据，模拟部署和发版，不连接服务。

Expect `validated 10`, two titles (`Python Guide` and `Python Notes`), a final rehearsal `PASS` and test `OK`. The demo uses synthetic data, local Git and simulated deployment and publication.

[MIG-0001 迁移演练](docs/migrations/MIG-0001-title-key.md) 使用 Python 自带的 SQLite，预期看到八个 `blocked` 和 `forward repair PASS`。只需迁移规划时可单装 `--skill oas-migrate`，不需要部署权限。

The [MIG-0001 rehearsal](docs/migrations/MIG-0001-title-key.md) uses Python’s SQLite module. Expect eight `blocked` lines and `forward repair PASS`. For planning alone select `--skill oas-migrate` without deployment access.

直接试用 [oas-review](skills/oas-review/SKILL.md)。“按该文件只读评审指定基线到候选提交的标题搜索，检查 URL 误匹配，列出证据与未测项。”提供实际两个完整 SHA 和验收条件。

Try [oas-review](skills/oas-review/SKILL.md) with two full commit IDs and your criteria. “Follow this file to review title search from the supplied base to candidate read-only. Check for URL matches and list evidence and gaps.”

## 可选安装 / Optional installation

下例只写新建的临时目录，保留它供检查。改用自己的目标时先确认授权，使用独立于本仓的现有绝对物理目录。去掉 `--skill` 选择全部，重复该参数可选多个。

This leaves a fresh temporary directory for inspection. For real use choose an authorized, existing physical directory outside this checkout. Omit `--skill` for all or repeat it for a subset.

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

默认预览，只有 `--apply` 才安装。相同内容跳过，冲突整批预检失败。只用可信且无并发写入的本地目录。工具拒绝符号链接路径、上级跳转和源码目录重叠。不提供事务回滚，中断后检查残留，先备份再手动移走确认属于该次安装的不完整目录，重新预览。

Preview is the default. Only `--apply` writes skills. Identical entries are skipped and conflicts block the batch in preflight. Use trusted local directories with exclusive access. Symlink paths, parent traversal and checkout overlap are rejected. Writes are not transactional. After interruption inspect leftovers, back up and move aside only confirmed partial installs, then preview again.

## 选择和升级 / Selection and upgrades

[流程与配置 / Workflow and configuration](docs/README.md) · [个人书签库 / Bookmark Library](docs/features/FEAT-0001-title-search.md)

升级前记录 `git rev-parse HEAD`，备份目标，核对远端后在干净副本用 `git pull --ff-only` 或选择已审核的完整提交。先安装到空目录，对比并手动合并定制，再复验。回退用已验证备份。贡献请提交小范围 PR，附上述检查和失败案例，勿含密钥或真实数据。

Record `git rev-parse HEAD` and back up the target. Verify the remote and use `git pull --ff-only` in a clean checkout or select a reviewed commit. Install into a fresh directory, compare and manually merge customizations, then retest. Restore the verified backup to roll back. Contribute focused pull requests with the checks above and a failure case. Exclude credentials and real data.

可选协作 / Optional companions only · [OAS Standards](https://github.com/Open-Agent-Systems/oas-standards) · [OAS Design](https://github.com/Open-Agent-Systems/oas-design) · [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills)
