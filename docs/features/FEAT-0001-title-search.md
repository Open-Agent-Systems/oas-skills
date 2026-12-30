# 个人书签库 / Bookmark Library

按标题搜索书签。去掉查询首尾空白，忽略大小写，按原顺序返回包含查询的标题，空查询不返回内容。URL 不参与搜索。

Search titles by case-insensitive substring after trimming the query. Keep input order. Blank input returns nothing. Exclude URLs.

```sh
python3 examples/bookmarks.py " PYTHON "
python3 examples/rehearse.py
```

| 查询 / Query | 标准输出 / stdout (exit 0) |
| --- | --- |
| `" PYTHON "` | `Python Guide`<br>`Python Notes` |
| `地图` | `城市地图` |
| `example.org`, `unknown`, `"  "` | 无输出 / no output |

## 编排与证据 / Run and inspect

1. **bootstrap → claim** — 将本页作为需求。在临时 Git 项目中独占创建 FEAT-0001，第二次认领应显示 `duplicate claim blocked`。
2. **develop** — 基线对未知词错误地输出 `all titles`。在独立工作树里替换实现，只提交搜索文件。
3. **review → develop** — `self-check only` 后是本次的基线和候选提交。实际评审需保留候选，把两个 SHA、完整差异和测试对照表交给独立评审人。若 `python` 误命中“城市地图”，修正查询范围后重新提交并复审。
4. **accept** — 五个输入应各有一个 `PASS`，退出码非零或结果不符就停止。自检不能代替独立审核。
5. **deploy** — 错误摘要被拦截，模拟探针失败后回退内存中的版本指针，核实基线输出后再验证候选。应看到 `wrong digest blocked` 和 `rollback verified`。
6. **release** — 仅准备候选，不打标签或上传。核对 `local candidate` 后的提交是否与第 3 步候选一致，并记录文件 SHA-256。
7. **maintain → retire** — 快进合入临时主分支，备份并恢复，核对恢复后的版本和文件内容。拒删发布目录和含未知文件的工作树，只移除干净的测试工作树，确认分支及发布副本仍在，最后显示 `PASS`。

临时内容退出时清理，请按需保存脱敏输出。实际工作须单独获得授权并满足各技能校验。

<details>
<summary>English walkthrough</summary>

1. **bootstrap → claim** — Use this page as the scope. A single local runner exclusively creates FEAT-0001. The second attempt prints `duplicate claim blocked`.
2. **develop** — The baseline prints `all titles` for an unknown term. The linked search worktree replaces it with [the implementation](../../examples/bookmarks.py) and commits only that file.
3. **review → develop** — The demo prints `self-check only` and two run-specific hashes. For real review retain the candidate in your own project and give an independent reviewer the hashes, diff and matrix. If searching URLs returns 城市地图 for `python`, restrict the predicate to titles, commit again and repeat review.
4. **accept** — Each row prints one `PASS` per input. A nonzero process exit or mismatch stops the run. Independent approval remains pending in this simulation.
5. **deploy** — Expect `wrong digest blocked` and `rollback verified`. The process switches an in-memory pointer back to baseline, verifies its output, then tests the staged copy with the correct probe.
6. **release** — `local candidate` prints the selected commit and file SHA-256. Compare the commit to the second hash in step 3. No tags, uploads or live changes occur.
7. **maintain → retire** — The runner restores a Git bundle, checks HEAD and bytes, refuses the release path and dirty tree, removes only the clean test worktree and checks the retained branch and staged bytes. Expect a final `PASS`.

Temporary fixtures disappear on exit. Retain sanitized console evidence as needed. Real operations require their own approvals and the full [skill checks](../README.md).

</details>
