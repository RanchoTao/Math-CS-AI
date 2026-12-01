# 关系数据库审核记录

## 来源

- [RD1] CMU 15-445/645 春季 2025 第 1 讲。2026-11-30（JST）实开讲义，核对 §4 Relational Model 的模式、元组与键，及 §6 Select、Projection、Difference、Product、Join 的操作定义和 SQL 对照。[CMU 讲义](https://15445.courses.cs.cmu.edu/spring2025/notes/01-relationalmodel.pdf)
- [RD2] Berkeley CS 186 春季 2023，Jenny Huang 的 DB Design。2026-11-30（JST）实开，核对 §3 的超键、候选键与 B⁺、D⁺、AD⁺，§3.1 的 BCNF，§3.2 的无损判据，§3.3 的依赖保持。[数据库设计讲义](https://cs186berkeley.net/resources/static/notes/n13-DBDesign.pdf)
- [RD3] Berkeley CS 186 SQL Part 1。2026-11-30（JST）实开，核对 Filtering Null Values 的 WHERE 条件及空值比较。[基本查询讲义](https://cs186berkeley.net/notes/note1/)
- [RD4] Berkeley CS 186 SQL Part 2。2026-11-30（JST）实开，核对 Cross Join、Inner Join、Outer Joins、Correlated Subqueries 和 EXISTS。[连接与子查询讲义](https://cs186berkeley.net/notes/note2/)
- [RD5] Silberschatz、Korth、Sudarshan 的《Database System Concepts》第 7 版。2026-11-30（JST）实开作者的幻灯片目录和第 7 章。核对 7.8 的无损定义、7.15–7.16 的键及依赖、7.18 的二表判据、7.23 的 BCNF、7.28 的 3NF 和 7.100–101 的 1NF。[作者目录](https://www.db-book.com/slides-dir/index.html) [第 7 章幻灯片](https://www.db-book.com/slides-dir/PDF-dir/ch7.pdf)
- [RD6] SQLite SELECT。2026-11-30（JST）实开，核对 §2.1 的匹配、USING、NATURAL 与外连接补行，§2.3–2.4 的 WHERE、GROUP BY、HAVING，§2.6 去重、§3 EXCEPT、§4 ORDER BY。[SELECT 文档](https://sqlite.org/lang_select.html)
- [RD7] SQLite Built-in Aggregate Functions。2026-11-30（JST）实开，核对 §3 `count(X)`、`count(*)` 与 `sum(X)` 中的 NULL 行为。[聚合函数文档](https://sqlite.org/lang_aggfunc.html)
- [RD8] SQLite Foreign Key Support。2026-11-30（JST）实开，核对 §1 的引用匹配、可空性及 §2 按连接开启外键约束的 `PRAGMA`。[外键约束文档](https://www.sqlite.org/foreignkeys.html)
- [RD9] UT Arlington 的 Lecture Notes on Database Normalization。2026-11-30（JST）实开，核对 §2 Normal Forms 的主属性、非主属性和 2NF 真子集判据。[数据库范式讲义](https://ranger.uta.edu/~cli/lecnotes/notes-db-normalization.pdf)
- [RD10] SQLite CREATE TABLE。2026-11-30（JST）实开，核对 §3.5 的 `INTEGER PRIMARY KEY` 及 §3.7–3.8 的 `CHECK`、`NOT NULL`。同日实开 SQLite 命令行文档 §1.3，核对临时内存库、命令分隔和 `INSERT INTO` 示例写法。[建表文档](https://sqlite.org/lang_createtable.html) [命令行文档](https://sqlite.org/cli.html)

CMU、Berkeley 和《Database System Concepts》三套独立实现都从关系模式、键和跨表匹配解释关系设计。CMU 第 1 讲用算子与 SQL 的对照建立行集语义，Berkeley 用查询与设计讲义展开缺失值、分组、闭包和分解，《Database System Concepts》第 7 章集中比较信息恢复和约束保持两项判据。UT Arlington 追加 2NF 判据，SQLite 文档用于验证本页实验所用方言。

## 出处核对

- 关系实例及算子的集合读法核对 [RD1] §4、§6。自然连接用全部共同列，SQL `USING` 可显式指定共同列，SQLite `NATURAL` 按同名列补全这个列表。对照 [RD6] §2.1、§2.6 核实普通查询会保留重复行，`DISTINCT` 才去重。
- 主外键、约束与样本的关系核对 [RD1] §4、[RD5] 7.15–7.16、[RD8] §1–2、[RD10] §3.5、§3.7–3.8。RD-E01 限定分钟输入为整数或 NULL，并在连接开始时启用外键。SQLite 的 `CHECK` 对 NULL 表达式不会判违约。
- [RD3] 的空值条件与 [RD6] §2.3 分开核对。普通比较遇到 NULL 得到未知，`WHERE` 只留下真。外连接补行在过滤前完成，计数与聚合遵循 [RD4] Outer Joins、[RD6] §2.1、§2.4、[RD7] §3。
- 属性闭包、超键与候选键核对 [RD2] §3 和 [RD5] 7.15–7.16。2NF 引用 [RD9] §2，3NF 与 BCNF 引用 [RD5] 7.23、7.28。正文把右侧拆成单属性，明确非平凡时才检查。
- 无损定义和二表充分条件核对 [RD5] 7.8、7.18。五步证明重新给出从合法原实例到连接结果的双向行集包含。依赖保持核对 [RD2] §3.3，正文另用局部合法实例的连接说明怎样构造反例。正文借用登记例、十二道练习和项目均为项目原创。

## 复核

运行 `python -X utf8 docs/content-research/checks/relational-databases.py`。Python 标准库 `sqlite3` 连接内存库，实跑 SQLite 3.50.4。用 Python 集合求闭包和枚举候选键。

- 推导和例题。对三列的二值域枚举全部 256 个实例，其中 49 个满足共同列 x→b，各自的两个 `DISTINCT` 投影连接均还原了原集合。Borrow 两个投影为 4 行、3 行，连接依次得到原四行和楼栋北楼、南楼、北楼、北楼。
- RD-E01。保存点逐次隔离测试，实际返回主键违约、外键违约、插入成功、`CHECK` 违约。最后查询与原六条 Visit 完全相同，含编号 14 的 0 分钟值。
- RD-E02。普通查询得 A、A、A、C，带 `DISTINCT` 得 A、C。
- RD-E03。查询积与内连接得到 24 对、6 个匹配与 5 个不同输出，逐行对比姓名和房间。
- RD-E04。四个过滤结果分别是 `[10,11]`、`[13,14]`、`[12,15]`、空列表。
- RD-E05。SQL 得 `(A,3,3,25)`、`(B,2,0,NULL)`、`(C,1,1,0)`，`HAVING` 选中 B。
- RD-E06。`ON` 的计数为 `(1,2)`、`(2,0)`、`(3,0)`、`(4,0)`。`WHERE` 只剩 `(1,2)`。改数 `COUNT(*)` 时编号 2、3、4 各数到一个补行。
- RD-E07。分别用 `NOT EXISTS` 和 `EXCEPT` 运行，两者都得到 3、4。
- RD-E08。对三个起点反复作闭包得到 `{building,room}`、`{reader}`、全列。枚举属性子集得到唯一候选键 `{kit,reader}`。
- RD-E09。枚举确认唯一候选键，比较真子集闭包和非主属性以核对范式判定。SQL 的两个投影行数为 2、3，重新连接与三条原行相同。
- RD-E10。两个投影各 3 行，连接 5 行。两向 `EXCEPT` 验证原行全部保留，且伪行恰为 `(r1,S,D2)`、`(r2,S,D1)`。
- RD-E11。闭包为 BC、AD，候选键为 AB、AC、BD、CD。对所有属性子集检查非平凡的单列结论，确认 3NF，核对 C→B 违反 BCNF。
- RD-E12。穷举两个子模式的属性子集，验证正文给出的局部规则生成全部投影依赖。局部规则合并后 AB⁺ 仍是 AB，SQL 连接得 `(a1,b1,c1,d1)`、`(a1,b1,c2,d2)`，检测到 AB→CD 违反。

## 待解决

- 已列入页面的来源均已核验，等维护者抽查。带 `www` 的 SQLite SELECT 地址打开超时，本轮实际打开并核验使用的无 `www` 地址。[SQLite SELECT](https://sqlite.org/lang_select.html)
- 图谱未发现需报告的关系疑点。本节点 L2，无必要前置，按纸表到 SQL 再到函数依赖的顺序起步。推荐的数据库系统节点及同群专题负责存储、执行、索引和事务，正文不展开其实现。
