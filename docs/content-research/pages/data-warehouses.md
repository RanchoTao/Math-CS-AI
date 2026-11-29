# 数据仓库与 OLAP｜data-warehouses

## 来源

以下一手资料于 2026-11-30（JST）实际打开，核心内容对照四套独立成熟教学实现。

| 实现 | 打开的地址与侧重 |
| --- | --- |
| [DWK] Kimball Group《Dimensional Modeling Techniques》 | [作者机构目录](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)和[配套 PDF](https://www.kimballgroup.com/wp-content/uploads/2013/08/2013.09-Kimball-Dimensional-Modeling-Techniques1.pdf)。从业务过程声明原子粒度，再组织事实、维度、历史版本与汇总。 |
| [DWB] Silberschatz、Korth、Sudarshan《Database System Concepts》第七版 | [第 11 章 Data Analytics 作者讲义](https://www.db-book.com/slides-dir/PDF-dir/ch11.pdf)。从仓库模式接到 SQL 扩展聚合与 OLAP 实现，区分按需计算和预计算。 |
| [DWC] CMU 15-445/645 Fall 2024 | [第 5 讲 Storage Models & Compression](https://15445.courses.cs.cmu.edu/fall2024/notes/05-storage3.pdf)。从工作负载区别出发，细讲行存、列存以及回拼和压缩的成本。 |
| [DWI] IIT Kharagpur《Data Warehousing and Data Mining》406035 | [课程讲次与教学内容](https://facweb.iitkgp.ac.in/~shamik/dwdm_lectures.pdf)。第 6–8 讲在聚合分类、事实维度、设计粒度和报告生成之间安排过渡。 |

共同主干是让记录的表示、聚合方式与读取模式服从明确的分析问题。Kimball 给出事实及维度的设计规则，经典教材将模型关联到 SQL 分组，CMU 讲物理扫描，IIT 把这些概念编进仓库教学进程。

同时实开 [DWG] Gray 等的[原作者 Data Cube 扩展预印本](https://arxiv.org/pdf/cs/0701155)及 [Microsoft Research 初版条目](https://www.microsoft.com/en-us/research/publication/data-cube-a-relational-aggregation-operator-generalizing-group-by-cross-tab-and-sub-totals/)，核对中间聚合状态。SQLite 语义实开 [DWS] [Built-in Aggregate Functions](https://www.sqlite.org/lang_aggfunc.html)和 [SELECT](https://www.sqlite.org/lang_select.html)，只用于校核示例语法与 NULL。

## 出处核对

- 事实粒度、维度与星型模式定义核对 [DWK] 第 2 页 Grain、Dimensions for Descriptive Context 和 Star Schemas and OLAP cubes，以及第 4 页 Fact Table Structure。业务粒度、商品行键和重复连接反例均为本页设计。历史版本和桥接分别定位于 Type 2: Add New Row 与 Multivalued Dimensions and Bridge Tables。
- 上卷定义核对 [DWB] 第 11.30–11.31 张 Extended Aggregation (Cont.) 的 ROLLUP 与 GROUPING SETS。第 11.13 张给星型图，第 11.28–11.29 张给分组合计与 NULL 表示，第 11.32–11.33 张 OLAP Implementation 对照立方体预计算。
- 可合并聚合状态、平均值推导和误区核对 [DWG] PDF 第 13–14 页的 Distributive、Algebraic、Holistic，其中 Average 用子集 sum 和 count 再除。正文另明确不重叠、筛选一致和空组状态，并逐步证明。主例对照 [DWK] Fact Table Structure 和 Aggregate Fact Tables or Cubes，业务、数据和数值均原创。
- 列存与行存定义、读取成本通例及性能误区核对 [DWC] §1 Database Workloads、§2 Storage Models 的 N-Ary Storage Model (NSM)、Decomposition Storage Model (DSM)，另对照 [DWB] 第 11.15 张 Database Support for Data Warehouses。字节实验由本页编写，固定无压缩的两种缓冲布局。
- SQLite 对 coupon 的空值行为校核 [DWS] 的 avg(X)、count(X)、sum(X) 定义，分层查询对照同站 SELECT 的 Compound Select Statements 中 UNION ALL。本文用显式分组和层级字段模拟上卷，不把其他系统的 ROLLUP 语法当成本地 SQLite 语法。

## 复核

运行 python -X utf8 docs/content-research/checks/data-warehouses.py，本轮 SQLite 为 3.50.4。脚本使用 sqlite3 内存数据库、Fraction 和 struct。比例用精确分数，对 SQLite 的非整数 AVG 输出按 10⁻¹² 的差值界核对。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与例子 | 01 月地区状态 (110,4)、(120,2)，合并为 (230,6)，平均 115/3，地区等权平均 175/4。02 月 (130,2)，两阶段上卷与明细按月查询一致。 |
| DW-E01 | 8 条商品行、7 笔订单，O1 含行 1 与行 2。尝试插入重复键触发 SQLite 完整性错误。 |
| DW-E02 | SQLite 分组输出 N Food (30,1)、N Tea (80,3)、S Food (80,1)、S Tea (40,1)。 |
| DW-E03 | 地区全样本状态 (170,5)、(190,3)，地区均值等权 146/3，原始明细平均 45。 |
| DW-E04 | COUNT(*)=6、COUNT(coupon)=3、SUM(coupon)=2，AVG=2/3。 |
| DW-E05 | 01 月 Food、Tea 各 2、4 个去重订单，合并去重为 5 个。 |
| DW-E06 | 地区量额状态 (110,9)、(120,12)，合并比率 230/21，地区等权 100/9。 |
| DW-E07 | 迟到明细使 01 月实际状态变为 (255,7)，旧缓存仍显示 (230,6)。用事务局部重算两次，结果一致且 02 月不动。 |
| DW-E08 | UNION ALL 输出各 4、2、1 行，分别为地区明细、月小计和总计，最后总计为 (360,8)。 |
| DW-E09 | 不带有效期只按门店匹配得到 13 行和 530。按成交日连接后 E、N、S 为 60、110、190，正确合计 360。 |
| DW-E10 | 直接桥接得 13 行和 550。使用 EXISTS 过滤可保留 5 条 Tea 行，金额 190。 |
| DW-E11 | 固定宽度模拟的两种布局都过滤出 1667 行，和为 16663332。逻辑缓冲为 640000 和 240000 字节，比值 3/8。 |
| DW-E12 | 修改 O1 两行类别后所有两级摘要的地区金额与行数不变，01 月 Tea 金额从 120 变为 140。 |
| 项目 | 按相同事实版本验证月级直接汇总和两阶段汇总一致，并用迟到、版本错接、桥接和扫描例覆盖项目验收路径。 |

## 待解决

- 正文无待核验项。Tavily 返回用量上限 432，随后直接打开作者或学校 PDF 及 SQLite 正文。Microsoft Research 的初版条目可读，文中聚合分类引用本轮已读的作者扩展预印本。
- 未发现图谱疑点。数据库系统已提供关系、SQL 与事务基础，本文自足地说明维度组织、数学合并和列式缓冲。关系数据库、AI 数据工程及大规模数据流水线只作主题分工，未据此增加任何图谱边。列存实验测逻辑字节，实际引擎性能未从该实验外推。
