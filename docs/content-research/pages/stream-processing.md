# 流处理系统审核记录

## 来源

六条 URL 于 2026-11-30（JST）逐条真实打开，查读正文相应位置。三套独立系统实现为 Beam、Flink 和 Spark。Dataflow 原论文补充模型来源，与 Beam 有技术渊源，共计三套独立实现。

| 来源 | 本轮打开的 URL | 日期（JST） | 实际查读位置与内容 |
| --- | --- | --- | --- |
| SP1 · Akidau 等，*The Dataflow Model*，PVLDB 8(12) | [论文 PDF](https://www.vldb.org/pvldb/vol8/p1792-Akidau.pdf) | 2026-11-30 | §1.1 区分数据是否有界与处理方式。§1.2 的 Figure 1 及相邻正文说明三类窗口。§1.3 定义两类时钟。§2.3 概述水位线局限、触发职责与三种输出修订模式。 |
| SP2 · Apache Beam Programming Guide | [官方指南](https://beam.apache.org/documentation/programming-guide/) | 2026-11-30 | §8.2.1–§8.2.3 给出固定、滑动和会话窗口。§8.4、§8.4.1 解释进度和允许迟到。§9.1、§9.1.1 的原文说明事件时间触发器和默认行为。§9.4.1.1–§9.4.1.2 对比累积与丢弃式输出，§9.4.2 说明迟到触发。 |
| SP3 · Apache Flink，Learn Flink: Streaming Analytics | [官方讲义](https://nightlies.apache.org/flink/flink-docs-stable/docs/learn-flink/streaming_analytics/) | 2026-11-30 | Event Time and Watermarks 下的 Latency vs. Completeness、Lateness。Windows 下的 Window Assigners、Late Events 及 Surprises 下的 Late Events Can Cause Late Merges。核对了迟到重触发、状态保留和旁路。 |
| SP4 · Apache Flink，Stateful Stream Processing | [官方文档](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/stateful-stream-processing/) | 2026-11-30 | Keyed State、State Persistence 以及其下的 Checkpointing、Barriers 和 Exactly Once vs. At Least Once。核对了源位置与算子状态、从最近成功检查点恢复、以及不一致切面导致重复的场景。 |
| SP5 · Apache Spark 4.0.1，Structured Streaming Programming Guide | [官方接口指南](https://spark.apache.org/docs/4.0.1/streaming/apis-on-dataframes-and-datasets.html) | 2026-11-30 | Handling Late Data and Watermarking 的窗口聚合条件。Using Foreach and ForeachBatch 下的 ForeachBatch 末尾 Note 第 1 条。Recovering from Failures with Checkpointing 的第一段。 |
| SP6 · Apache Flink，Timely Stream Processing | [官方文档](https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/) | 2026-11-30 | Notions of Time: Event Time and Processing Time、Event Time and Watermarks 下的 Watermarks in Parallel Streams。多输入算子采用输入时间进度最小值。 |

三套实现的共同核心是按事件时间定义窗口，在乱序输入上追踪进度，用保留状态实现增量更新，并为迟到记录设置处理或清理条件。Beam 的指南重点是窗口、触发与批次累积策略。Flink 的讲义和文档把事件时间与状态恢复串起来，示范迟到旁路和会话合并。Spark 通过有状态聚合和微批阐述水位线、检查点与外部写入，文档明确限定 foreachBatch 的默认保证。主例用日志内显式水位线和独立的允许迟到期，保留共同概念并以整数边界展示具体策略。各系统的阈值公式与触发默认值由各自文档定义。

## 出处核对

| 页面项目 | 定位 | 对应证据 |
| --- | --- | --- |
| 事件时间与处理时间 | SP1 §1.3 Time Domains | 两种时钟及其时间偏差。 |
| 按键窗口 | SP2 §8.2.1 Fixed time windows 至 §8.2.3 Session windows | 半开固定窗口、重叠窗口和按键会话。零对齐的下取整公式由半开区间直接写出。 |
| 水位线与迟到 | SP2 §8.4 Watermarks and late data 与 §8.4.1 Managing late data | 进度、窗口的迟到记录和允许迟到。W≥E、W≥E+L 在正文显式定义为本页模型。 |
| 触发器与输出批次 | SP2 §9.4.1.1 Accumulating mode 与 §9.4.1.2 Discarding mode | 各次触发时全量累积与仅新增的输出示例。 |
| 检查点与状态恰好一次 | SP4 State Persistence → Checkpointing，首两段与 Barriers | 一致算子快照与源位置。 |
| 检查点重放的推导 | SP4 State Persistence 与 Checkpointing → Barriers，源位置 Sₙ 与状态快照 | 读取相同逻辑后缀的恢复机制。页面中的单日志确定性归纳是原创推导。 |
| 北馆主例 | SP3 Windows → Late Events | 允许迟到、窗口状态保留、迟到触发与旁路。日志、数值、修订标识和故障位置由本页自编。 |
| 误区一，过水位线后仍可能到旧事件 | SP3 Event Time and Watermarks → Latency vs. Completeness 与 Lateness | 进度与完整性的取舍，及相对水位线划分迟到事件。 |
| 误区二，累积批次不可直接求和 | SP1 §2.3 Triggers & Incremental Processing 的三种 refinement modes | 三种输出契约和撤回旧贡献的用途。 |
| 误区三，外部回调可能重试 | SP5 Using Foreach and ForeachBatch → ForeachBatch 末尾 Note 第 1 条 | 默认至少一次写入，可用批次 ID 去重。 |
| 误区四，源位置需要和状态匹配 | SP4 Checkpointing → Barriers 的源位置与状态快照 | 快照屏障与源位置共同标定恢复切面。 |

## 复核

在仓库根用 Python 3.10+ 标准库执行 `python docs/content-research/checks/stream-processing.py`。断言逐项比较脚本从合成日志或输入重新计算的结果与题解。脚本中的窗口、版本、源位置、计数均为整数。

| 项目 | 方法与实跑结果 |
| --- | --- |
| 主推导与主例 | 模型从头执行一次，再用深拷贝重建已完成检查点，模拟故障后从位置 3 重放。检查点为 W=10、下一位置 3、和 11、版本 1、已见 e1 与 e2。逐字段比较恢复与无故障的最终状态，两者均到 W=20、下一位置 9，活跃窗 [10,20) 的版本 1 为 6。正常修订与恢复后的逻辑修订一致，依次 11、16、6。旁路为 e5。模拟外部追加记录 11、16、16、6。按窗口与版本去重有 3 条，最新结果分别为 16 与 6。归纳证明另按假设手工检查。 |
| SP-E01 | 按时钟分别分桶。事件窗口起点和值为 0→5、10→12，处理窗口为 10→10、20→7，两套总和都为 17。 |
| SP-E02 | 对每个起点枚举成员。窗口和为 7、12、18、11，输入总和 25、窗口和之和 48。 |
| SP-E03 | 排序并按相邻时间差分组。初次 [2,10)→(2,5)、[10,15)→(10)、[16,25)→(16,20)。插入 13 后保留第一组，其余合为 [10,25)→(10,13,16,20)。 |
| SP-E04 | 取最小值并运行窗口规则。W 为 9、12、14，分别不输出且保留、首发且保留、清理。 |
| SP-E05 | 顺序执行水位标记与到达事件。版本与值依次 (1,2)、(2,5)、(3,10)，旁路值 7。 |
| SP-E06 | 对新增组求和并取前缀和。增量 10、8、2，累积 10、18、20。错误相加为 48，正确总和为 20，偏差 +28。 |
| SP-E07 | 模拟重复投递、撤回和原子更新的逻辑结果。11 变为 8，撤回 −8、加入 +5，净变化 −3。第二次投递保持 8。 |
| SP-E08 | 比较检查点重放与逐条追加。状态 15，追加 [4,5,5,6] 合计 20，按偏移去重后合计 15。 |
| SP-E09 | 比较三条日志的位置计数与业务 ID 去重。总和分别 16 与 9。 |
| SP-E10 | 用同一遥测序列分别执行 L=6、9。W=26 后活跃窗口数为 3、4，分别从起点 20、10 开始，到 [40,50) 为止。 |
| SP-E11 | 用同一到达序分别执行 L=0、4、6，截止 W 为 10、14、16。版本依次为 [4]、[4,9]、[4,9,16]。旁路条数为 2、1、0，未入计册数为 12、7、0。 |
| SP-E12 | 用最新版本表按顺序提交。每步可见值 [8,11,11,11]，最终 (3,11)，盲目累加为 44。 |

## 待解决

- 待核验来源：无。正文使用相应原始来源的概念与文档行为，其余记录、数值和推导由本项目编写。
- 图谱疑点：无。节点简报给出的直接必要前置为分布式系统、数据库系统，未列直接后续。页面范围为事件时间窗口和恢复语义。
- 核验范围：脚本验证本地确定性模型、数值与故障夹具。真实连接器的提交协议、外部持久化和性能由读者在选定配置后验证。
