# 查询处理与优化审核记录

## 来源

三套独立教学实现是 Carnegie Mellon 15-445/645、UC Berkeley CS 186 和 University of Washington CSE 444。它们都从可产生同一查询结果的计划出发，区分物理算子、访问方式、输入或中间基数和模型代价。CMU 把分工拆到连接算法、迭代器和优化三讲。Berkeley 沿 System R 的多趟搜索，展开左深树、页读模型和有用顺序。UW 用选择率、包含假设和分步计数说明代价如何依赖中间结果。这一页保留三套都需要的执行树、算子选择、基数与计划搜索。SQLite 文档用于本地执行计划及 SQL 语义的复查。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [QP1] [CMU 15-445/645 秋季 2024 第 12 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/12-joins.pdf) | 2026-11-30 | §§1–2 等值连接和逐匹配输出，§3 嵌套循环，§4 排序归并，§5 Basic Hash Join 的建表与探测。 |
| [QP2] [CMU 15-445/645 秋季 2024 第 13 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/13-queryexecution1.pdf) | 2026-11-30 | §§1–3 数据沿计划树流动、阻塞与拉取，图 1 Iterator Model，§4 Access Methods 的顺序扫描。 |
| [QP3] [CMU 15-445/645 秋季 2024 第 15 讲](https://15445.courses.cs.cmu.edu/fall2024/notes/15-optimization.pdf) | 2026-11-30 | §1 图 1 及 Logical vs. Physical Plans，§3 图 2–3，下推筛选和投影，§§5–6 的选择率、假设和直方图，§§9–10 的多表搜索与左深树。 |
| [QP4] [UC Berkeley CS 186 Query Optimization](https://cs186berkeley.net/notes/note10/) | 2026-11-30 | Iterator Interface、Common Heuristics、Pass 1、Passes 2..n、Calculating I/O Costs for Join Operations，查到访问成本、顺序保留和中间结果例。 |
| [QP5] [UW CSE 444 春季 2024 第 10 讲](https://courses.cs.washington.edu/courses/cse444/24sp/lectures/lecture10-plan-cost.pdf) | 2026-11-30 | Selectivity Factors for Conditions 的等值连接页，以及紧随的 Assumptions 和 Cardinality Estimation: JOIN 幻灯片，核对包含、重合数及公式。 |
| [QP6] [SQLite EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) | 2026-11-30 | 开头的输出格式提示与 Table and Index Scans，核对 SCAN、SEARCH、覆盖索引及连接嵌套。 |
| [QP7] [SQLite SELECT](https://www.sqlite.org/lang_select.html) | 2026-11-30 | §2.1 Determination of input data 的左外连接，以及 §2.3 WHERE clause filtering 的 ON、补行与过滤顺序，以及 §2.6 Removal of duplicate rows 对 SELECT ALL 与默认行为的说明。 |

## 出处核对

- [QP3] §1 将逻辑表达式与物理访问路径分开，§3 图 2–3 支持下推章节。投影保留重复及外连接过滤语义结合 [QP7]，查读其 §2.6 对 SELECT DISTINCT 的介绍与 §§2.1、2.3 的连接和筛选。
- [QP2] §§1–3 支持迭代器、流水和阻塞的定义，§4 与 [QP4] Pass 1 支持扫描和索引的页成本区分。页成本题的整数和每页一次读是题设。
- [QP1] §§1–2、§5 描述每对匹配产生一条结果和哈希阶段。在主例中，插入、探测和输出等权，成本来自三种行事件计数，区别于讲义的页 I/O 模型。
- [QP5] 的 Cardinality Estimation: JOIN 给出去重数简式及假设。正文从各键的配对实例推导精确式，并在均匀及包含条件下推出简式。[QP3] §5 支持独立情况下的合取选择率及不满足假设时的误差。
- [QP4] Common Heuristics、Pass 1、Passes 2..n 支持左深树、有用顺序和子集逐趟搜索。QP-E08、QP-E09 的代价及输入原创，单成本状态只在给出的局部代价独立条件下使用。
- [QP6] 支持计划字段的阅读。QP-E11 的计划是这次 SQLite 3.50.4 的实跑观察，输出文本可随版本改变。脚本测了计划结构和行集，模型单位无法换算为实际耗时或页读。

## 复核

运行 `python -X utf8 docs/content-research/checks/query-processing.py`。以 Python 标准库的整数、`fractions.Fraction`、穷举和内存 SQLite 3.50.4 校核。主例及全部 12 题通过。未读外部数据库或运行性能基准。

| 项目 | 方法与结果 |
| --- | --- |
| 主推导及主例 | 键域包含且均匀的独立输入给出精确数与估计同为 24。展馆例的两棵哈希树、三表穷举及 SQLite 得到同样两行 (r3,s3,t1)、(r4,s5,t2)。中间行分别 6、3，分步代价 (15,10)、(10,9)，总和 25、19。 |
| QP-E01 | 配对检查早筛选和晚筛选。首次连接分别 3、5 行，最终都为 (a,2,x)、(a,2,y)、(b,2,z)。 |
| QP-E02 | 在生成器里记录读行。流式读 3 行出 [2,3]，排序读 4 行出 [4,2]，合格 3 行。 |
| QP-E03 | 双重循环与哈希行对多重集一致，比较 20、插入 4、探测 5、输出 6。 |
| QP-E04 | 按键组归并并用笛卡尔式朴素连接核对 6 对，依序为 (2,1)、(2,2)、(3,1)、(3,2)、(4,4)、(4,5)。 |
| QP-E05 | 枚举可能的 D，平局 D=76，D=5、78 的索引页数为 9、82，对照全扫 80。 |
| QP-E06 | 精确式与逐实例配对依序为 44、0，简式两组均为 24，绝对误差 20、24。 |
| QP-E07 | 从四格计数复原边际与合取，独立预估 10、真实 20、条件比例 4/5、估计除以真实为 1/2。 |
| QP-E08 | 子集动态规划得到 ABC=7、BCD=9、全树 11。穷举约束内有方向的 8 序列，最优 CDBA；固定首对 BC 的两种代价 15、16。 |
| QP-E09 | 代入给定排序支出，哈希的相关成本 21、归并 18。 |
| QP-E10 | SQLite 执行两个 LEFT JOIN。WHERE 版得 [(1,new)]，ON 版另有 (2,NULL)。 |
| QP-E11 | SQLite 3.50.4 索引前观察到 SCAN item，索引后 SEARCH item USING COVERING INDEX item_shelf (shelf=?)。两边均得 20 行，id 从 7 每隔 15 至 292。 |
| QP-E12 | 候选树、穷举和 SQLite 核对两份数据的最终行多重集。新数据中间行 6、9，最终 14 行。成本从原先的 25、19 变为 40、46，沿用旧赢家多 6 个模型单位。 |

## 待核验与图谱

正式引文均已查读指定位置，无待核验条目。必要前置为数据库系统与算法设计与分析。关系数据库在同群承担语义和模式设计，数据库系统的表、页、索引和等值连接已经足以进入本页。事务、分布式执行及底层存储只作边界说明。本节点无直接后续，完成标准使用应用场景作为检验对象。未发现有证据支持的图谱疑点。
