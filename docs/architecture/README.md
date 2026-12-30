# 架构 / Architecture

技能本身是单文件指令。执行者提供权限、工具、版本和证据。安装器仅向所选目录写入这些文件，不注册客户端，也不调用技能。

Each skill is one instruction file. The operator supplies authority, tools, revision and evidence. The [installer](../../tools/skills.py) copies only these files. It neither configures a client nor executes instructions.

校验器限定本仓的元数据子集和目录清单，不判断指令是否可信。安装前审查来源。目标目录须由操作者独占，避免挂载别名及并发替换。安装器只新建文件，不覆盖已有内容，中断后可能留下不完整的目录。

Validation enforces this catalog’s metadata subset and inventory. Review the source before trusting instructions. Avoid bind mounts and concurrent directory changes. Exclusive file creation prevents replacement, but interruption can leave partial results.

[演练](../../examples/rehearse.py) 将测试数据、发布副本和恢复副本分开。模拟检查仅用于说明操作条件，不能授予真实环境的操作权限。

The [rehearsal](../../examples/rehearse.py) separates fixtures, staged bytes and restored data. Its simulated gates demonstrate decisions. They cannot authorize operations in a real environment.
