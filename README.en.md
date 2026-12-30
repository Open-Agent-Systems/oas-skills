# OAS Skills

[简体中文](README.md) · [MIT License](LICENSE) · [Chinese reference translation](docs/LICENSE.zh-CN.md)

Ten standalone software delivery skills. Read one as Markdown or combine several through explicit handoffs.

Try [oas-review](skills/oas-review/SKILL.md) with two full commit IDs and your criteria. “Follow this file to review title search from the supplied base to candidate read-only. Check for URL matches and list evidence and gaps.”

## Quick start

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

Expect `validated 10`, two titles (`Python Guide` and `Python Notes`), a final rehearsal `PASS` and test `OK`. The demo uses synthetic data, local Git and simulated deployment and publication.

The [MIG-0001 rehearsal](docs/migrations/MIG-0001-title-key.md) uses Python’s SQLite module. Expect eight `blocked` lines and `forward repair PASS`. For planning alone select `--skill oas-migrate` without deployment access.

## Optional installation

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

Preview is the default. Only `--apply` writes skills. Identical entries are skipped and conflicts block the batch in preflight. Use trusted local directories with exclusive access. Symlink paths, parent traversal and checkout overlap are rejected. Writes are not transactional. After interruption inspect leftovers, back up and move aside only confirmed partial installs, then preview again.

## Selection and upgrades

[流程与配置 / Workflow and configuration](docs/README.en.md) · [个人书签库 / Bookmark Library](docs/features/FEAT-0001-title-search.md)

Record `git rev-parse HEAD` and back up the target. Verify the remote and use `git pull --ff-only` in a clean checkout or select a reviewed commit. Install into a fresh directory, compare and manually merge customizations, then retest. Restore the verified backup to roll back. Contribute focused pull requests with the checks above and a failure case. Exclude credentials and real data.

可选协作 / Optional companions only · [OAS Standards](https://github.com/Open-Agent-Systems/oas-standards) · [OAS Design](https://github.com/Open-Agent-Systems/oas-design) · [OAS Skills](https://github.com/Open-Agent-Systems/oas-skills)

## License

Original material in this repository uses the [MIT License](LICENSE). Retain the copyright and English permission notices in all copies or substantial portions. Each `SKILL.md` includes the full license at the end. Keep it when copying a skill separately. Third-party dependencies and downstream authors’ own work retain their respective terms. The Chinese translation is for reference only.

[简体中文](README.md) · [MIT License](LICENSE) · [Chinese reference translation](docs/LICENSE.zh-CN.md)

## Offline rehearsal

Use this repository alone. No Python, network or client installation is needed for the manual path. Keep the license, pin a full revision or manifest digest and respect host rules. Read-only planning stops before assignment. A small local fix may be self-checked if allowed. Unknown risk or a permission change requires independent read-only review and separate acceptance. In project A, title search for 检索 returns the first three sessions. Full text adds 整理周报. Denied project B yields no metadata. Preserve the failed C1 evidence and review C2 again. Stop on missing evidence or authority. These examples simulate roles and cannot enforce access.

[Open the local example](examples/session-search/handoff.md).
