# MIG-0001 · 书签搜索键 / Bookmark search key

沿用[按标题搜索](../features/FEAT-0001-title-search.md)的需求，仅以 `python` 查询验证切换前后结果。这里只演练可空列和回填，没有引入长期存储选型。若要改为不可逆编码或删除原标题，应先记录决策和替代方案。

Reuse the [title search](../features/FEAT-0001-title-search.md) criteria. This rehearsal compares only the `python` query across cutover. Record a separate decision before an irreversible encoding change or removal of original titles.

## 输入与执行 / Inputs and execution

在仓库根目录运行 `python3 examples/migration.py`。脚本只创建临时 SQLite 数据库和内存快照，不接受目标参数。单装 [oas-migrate](../../skills/oas-migrate/SKILL.md) 时可直接用内嵌交接模板，演练脚本留在本仓。

Run `python3 examples/migration.py` from the root. The [script](../../examples/migration.py) owns its temporary SQLite fixture and in-memory snapshot. It accepts no external target. The standalone skill includes its own handoff template. The optional script stays in this repository.

| 检查 / Check | 预期 / Expected |
| --- | --- |
| 基线 / Baseline | 迁移记录为空，四行含空字符串和 NULL。 Empty ledger, four rows with stable IDs including empty text and SQL NULL |
| 版本 / Version | 两条 UTF-8 语句用分号加换行符 LF 连接，末尾不加 LF，计算 SHA-256。 MIG-0001, SHA-256 of the two UTF-8 statements joined by semicolon and LF, no trailing LF |
| 变更 / Change | 新增可空列 `title_key`，用 `lower(trim(title))` 回填，保留原标题。 Add nullable `title_key`, backfill `lower(trim(title))`, preserve all titles |
| 重试 / Retry | 结构变更和记录同一事务提交，中断回滚，重试应显示 `4 rows, retry unchanged`。 One immediate transaction including the ledger entry. Interrupted DDL rolls back. Verified retry prints `4 rows, retry unchanged` |
| 恢复 / Recovery | 先在新库试恢复并校验完整性，停写且无业务变更时才恢复基线并重跑。 Test a fresh restore and integrity check. With writers paused and no business changes, restore baseline and reapply |
| 增量 / Delta | 旧版改一行、增一行，新版增一行，共六行，`python` 命中 5 和 6。 One legacy edit, one legacy insert and one new insert. Six rows, search for `python` returns IDs 5 and 6 |
| 止损 / Stop | 出现无法解释的差异立即停止，禁止用旧快照覆盖新数据。 Zero unexplained changes. Abort on any mismatch. Never replace newer data with the old snapshot |

预期四行原数据（含空字符串和 NULL）完整保留。中断后回滚，再次执行跳过已完成步骤。新增两行、修改一行后共六行，查询 `python` 应只返回 ID 5 和 6。恢复前必须由操作方确保从检查到恢复完成全程停写，脚本仅控制自身两条连接。

The operator must keep writers paused from the first recovery check through completion. The fixture controls only its two connections.

## 兼容窗口与证据 / Compatibility and evidence

旧客户端必须显式指定列名。新旧并存期间按原标题读取，避免旧版更新后搜索键过期。停止旧写入、取得写锁、核实增量并重新计算搜索键后，才改用新键。保留旧列以便应用回退。若旧写入恢复，先恢复原标题读取。

Legacy clients must name columns explicitly. Read original titles during coexistence because a legacy update can leave a stale non-null key. Drain legacy writers, lock writes, reconcile deltas and rebuild keys before switching reads. Keep original titles for application fallback. Switch reads back first if legacy writers return.

八次预期拒绝覆盖缺少授权、无效备份、并发写入、中断、版本摘要冲突、新写入后重跑迁移、新写入后直接恢复和过期搜索键。成功退出还需看到 `restore and reapply PASS` 和 `forward repair PASS`。

Eight expected holds cover missing permission, an unusable backup, a competing writer, interruption, ledger checksum conflict, retry against changed rows, unsafe restore after new writes and stale keys. Expect both `restore and reapply PASS` and `forward repair PASS` with exit zero.

交接时附上 `git rev-parse HEAD`、输出中的摘要、行数、查询结果和失败证据。真实操作另需核对目标、审批、备份时效、恢复预算和写入日志。

Hand off `git rev-parse HEAD`, the printed digest, counts, query results and failure evidence. Real operations still need target verification, approvals, a fresh backup, recovery budgets and durable write tracking.

此例仅验证小型合成数据的迁移，不验证线上容量或完整 Unicode 搜索。SQLite 内置大小写转换仅覆盖 ASCII，计数器只用于本次受控连接。

This fixture demonstrates migration on a small synthetic dataset. SQLite’s built-in case conversion handles ASCII. It cannot establish full Unicode equivalence with Python case folding or production capacity. Connection counters only model this controlled run.
