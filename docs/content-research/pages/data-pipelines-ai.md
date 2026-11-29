# 大规模数据流水线审核记录

## 来源

四套独立教学实现都把数据分段和处理状态明确下来，使重复读取、合并和故障恢复有可复查的边界。CMU 的 AI 系统工具课先建日志、事件时间和校验门槛。MIT 的实验从批数据的输入切分、按键分配和工作进程故障切入。Beam 把分片聚合、窗口和监测组织为统一数据流抽象。Spark 提供分布式缓存重算与流任务状态恢复的工程例子。页面保留这些方法的交集，增加面向训练数据产物的版本清单和质量账本。

| 来源 | 本轮打开日期（JST） | 实际查阅位置 |
| --- | --- | --- |
| [DP1] [CMU 06-763 Lecture 6: Streaming concepts and data validation](https://kitchingroup.cheme.cmu.edu/f26-06763/lectures/l06/notes.html) | 2026-11-30 | Batch, streaming, and the log、Windows, event time, and watermarks、Data validation: checks as a gate、Where streaming and validation push back。 |
| [DP2] [Apache Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/) | 2026-11-30 | §§4.2.2、4.2.4、4.2.4.2、4.2.4.6，§§8.2.1、8.4–8.4.1，§10 的 Metrics 和 §10.4 的计数示例。 |
| [DP3] [MIT 6.5840 Spring 2026 Lab 1: MapReduce](https://pdos.csail.mit.edu/6.5840/labs/lab-mr.html) | 2026-11-30 | Your Job 与 Hints。核对 map 与 reduce 分工、按键选 reduce 任务、工作进程故障测试和临时文件原子更名。 |
| [DP4] [Apache Spark 4.1.0 RDD Programming Guide](https://spark.apache.org/docs/4.1.0/rdd-programming-guide.html) | 2026-11-30 | RDD Persistence、Storage Levels、Which Storage Level to Choose? 中的缓存复用、存储与分片重算。 |
| [DP5] [Apache Spark 4.1.0 Structured Streaming Programming Guide](https://spark.apache.org/docs/4.1.0/streaming/apis-on-dataframes-and-datasets.html) | 2026-11-30 | Streaming Deduplication，Using Foreach and ForeachBatch 的 ForeachBatch 小节，以及 Recovering from Failures with Checkpointing。 |

同日为校对课程身份还打开了 [CMU 教师组教学目录](https://kitchingroup.cheme.cmu.edu/teaching.html)、[教材首页](https://kitchingroup.cheme.cmu.edu/f26-06763/index.html)、[教学大纲](https://kitchingroup.cheme.cmu.edu/f26-06763/course/syllabus.html) 和 [课程进度](https://kitchingroup.cheme.cmu.edu/f26-06763/course/schedule.html)。

## 出处核对

- 输入日志、批和流的区分、事件时间与校验门槛由 [DP1] 原文小节支持。互斥状态优先级与完整快照的冲突隔离是本页约定。
- [DP2] §4.2.2 对应按键收集，§4.2.4.2 提供局部累加器合并思路。本页从互不重叠的分片、精确加法及单位元推导均值，另用同版本分片重试和空分片验证适用条件。未使用原讲义代码或题目。
- [DP3] Hints 的按键路由与单个文件原子更名支持分片与发布的教学背景。版本键、稳定构建产物和切换全窗输出指针是示例中的方案。单个文件更名与跨系统原子提交的条件不同。
- [DP2] §§8.2.1、8.4–8.4.1 讲固定窗口和迟到处置。DP-E07、DP-E11 的单输入最大时间减固定滞后，以及到达按旧水位线判窗，均由题设定义。
- [DP4] 的 RDD Persistence 描述已计算的分片可复用或重算。本页补入缓存键的快照、转换和分片维度。[DP5] 分别讨论状态恢复、去重与写入保证。DP-E08 在一个事务内控制幂等键和外部状态，没有把单纯的检查点当成持久写入保证。
- 质量计数参考 [DP2] §10 与 [DP1] 的验证门槛，小型质量账本的指标分母、迟到去向和告警阈值来自题设。

## 复核

执行 `python -X utf8 docs/content-research/checks/data-pipelines-ai.py`。正文算例与 DP-E01–DP-E12 均打印计算结果并通过断言。脚本使用合成输入、Python 标准库的 `Fraction` 与本机内存 `sqlite3`。

| 项目 | 复算与结果 |
| --- | --- |
| 正文推导与算例 | 局部摘要 (12,3)、(10,1)、(0,0) 的全部合并排列均得 (22,4)。全量均值 11/2，等权平均 7。重复追加变为 (32,5)，均值 32/5。同键替换仍得到 (22,4)。 |
| DP-E01 | 枚举输入排列，接受恒为 u1=3，接受、重放、坏值、冲突的条数为 1、1、2、2，合计 6。 |
| DP-E02 | 按键取模路由后负载 9、8、2。平均 19/3，最大负载比 27/19。 |
| DP-E03 | 摘要 (5,2)、(8,1)、(7,4)，总体均值 20/7，分片等权均值 49/12。另加入空分片复查不变。 |
| DP-E04 | 原负载 9、2、1，热键按事件 ID 分桶后负载 3、5、4。三桶部分和 12、15、18，最终 45。 |
| DP-E05 | 模拟仅以分片 ID 缓存得到旧和 20，以快照、转换版本和分片键重算得到 22。 |
| DP-E06 | 事件时间两窗和 5、12，处理时间三窗和 2、8、7，二者总数值均为 17。 |
| DP-E07 | 水位线为 1、9、9、12、12、15。仅 (8,6) 太迟。第一窗第 4 项后封闭且和值 5，有限流冲刷后第二窗为 10。 |
| DP-E08 | 验证同事务写入前的模拟故障回滚、成功后的输入重放与二次应用的对照。无去重得到 (26,6)，去重后 (18,4)，恢复偏移 6。 |
| DP-E09 | 保持 r1 可读再切为 r2。三种均值是 4、14/3 和错误追加的 22/5。 |
| DP-E10 | 各类计数合计 40。剔除率 1/8，新鲜度滞后 10，两警报均触发。 |
| DP-E11 | 完整批量 [0,10) 和为 11。L=3 第 4 项封窗，和值 5，绝对误差 6，迟到 1。L=6 第 6 项封窗，和值 11，无误差、无太迟。 |
| DP-E12 | 核对 24 种输入排列和两种重放选择共 48 条重试轨迹，K=(9,2)，M=(13,2)。另核对相同 ID 的不一致载荷被拒绝。 |

## 待核验与图谱

页面五条引用全部已查读。CMU 课程根路径和猜测的 intro.html 未返回讲义，正式 index.html、公开教学大纲、进度及第 6 讲正文均已打开。两个不可用地址没有进入页面的来源列表。

必要前置是 AI 数据工程与分布式系统。内容从校验、快照和重试出发，增加分片合并、缓存和产物发布。流处理系统是相邻专题，本页只用事件时间和水位线来评估数据到达问题，完整的状态管理协议和运行时调度留在该专题。图谱没有直接后续，完成标准只提同群应用场景。未发现需要上报的图谱关系疑点。
