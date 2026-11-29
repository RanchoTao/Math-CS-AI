# 并行计算审核记录

## 来源

六条登记地址均于 2026-11-30（JST）打开后核对正文。终端用范围 GET 复查时五条返回 HTTP 206，CMU Sequence Algorithms 返回 HTTP 200。

| 标签 | 一手材料 | 当日打开后核对的位置 |
| --- | --- | --- |
| PC1 | [MIT 6.172 第 7 讲 Races and Parallelism](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/543e419bff1ed05b1a649115c24c44b3_MIT6_172F18_lec7.pdf) | 第 6、9–10 页 Determinacy Races、Types of Races、Avoiding Races。第 21–25 页 Work、Span、Performance Measures 与 Speedup。第 39–44 页 Greedy Scheduling、Analysis of Greedy、Optimality of Greedy 和 Linear Speedup，核对就绪项、满载步与未满载步。 |
| PC2 | [CMU 15-210 课程教材 PDF](https://www.cs.cmu.edu/afs/cs/academic/class/15210-f25/www/docs/book.pdf) | 第 2 章 Parallelism 中 §3.1 Work and Span，Definition 2.1 及顺序／并行组合表，核对总原语操作量、依赖链和附加组合成本。 |
| PC3 | [Berkeley CS267 第 3 讲](https://people.eecs.berkeley.edu/~demmel/cs267/lecture04.html) | Synchronization 的冲突读写、Mutual exclusion 和 Barriers。Parallelism, Communication and Synchronization in Programming Models 下的 Shared memory programming with threads 与 Message Passing。Measuring Performance of Parallel Programs 中串行基线、Speedup(p)、Efficiency(p) 和 Amdahl’s law。按正文讲次引用，URL 文件名不同。 |
| PC4 | [Berkeley CS267 第 5 讲](https://people.eecs.berkeley.edu/~demmel/cs267/lecture06.html) | Synchronous, or blocking communication 的收发来源、目的、标签匹配。Performance tuning using modeling 的 alpha + beta n 与同步发送先行的等待示例。按正文讲次引用，URL 文件名不同。 |
| PC5 | [CMU 15-210 Sequence Algorithms](https://www.cs.cmu.edu/~15210-s26/cppdocs/algorithms.html) | Aggregation 中 reduce、scan 与 scan_inclusive 的输出、单位元、结合性，以及工作量／关键路径表。Element Transformations 下的 map。 |
| PC6 | [MIT 6.172 作业 5 Theory of Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/cd57dbdecbce3bd4da39d620c1e61d14_MIT6_172F18hw5.pdf) | §1 Greedy scheduling 的精确上界 (T₁−T∞)/P+T∞ 及 Work Law、Span Law。页面的任务、练习数据和排程由本项目另编。 |

### 教学实现比较

MIT 6.172、CMU 15-210 和 Berkeley CS267 是三套独立课程序列。共同核心是用依赖表达可并行性，用单处理器参考和并行耗时区别可并行工作与实际加速。MIT 从竞态、计算图和调度讲起，CMU 用工作量与关键路径分析并行原语，Berkeley 比较共享地址与消息传递并给出显式通信模型。页面用小图统一引入调度，分别展示共享变量交错与无缓冲消息，并用映射、归约和扫描连接算法与本地程序。保留各原课中处理器特定实现、历史库调用和集群调优供原资料阅读。

## 出处核对

- 定义「工作量与关键路径长度」核对 PC2 第 2 章 §3.1 Definition 2.1。原文以原语操作计数，正文的带权模型把连续原语聚为具有正耗时的任务。组合的额外动作若实际存在需作为任务计入。
- 定义「加速比与并行效率」核对 PC3 第 3 讲 Measuring Performance of Parallel Programs 的两个定义。主例与定理以同一 DAG 的 W 作串行用时，实际实验应另说明基线。Amdahl 误区核对同一节的固定规模和串行比例。
- 定义「共享内存与消息传递」核对 PC3 第 3 讲的 Shared memory programming with threads 和 Message Passing。来源与标签匹配核对 PC4 第 5 讲 Synchronous, or blocking communication。
- 定义「同步与确定性竞争」及读改写误区核对 PC1 第 7 讲第 6、9 页。互斥及屏障分别核对 PC3 第 3 讲 Synchronization 中的 Mutual exclusion 和 Barriers。本文枚举采用显式的原子读、写与程序顺序模型。
- 定义「贪心调度」与原创主例核对 PC1 第 7 讲第 39–42 页。本文算例指定按名称选择以复现排程。
- 推导的精确上界与「贪心一定最优」误区核对 PC6 作业 5 §1。PC1 第 42 页写较宽的 W/p+D，上下界证明思路同源。正文用 W≥pF+U 保留未满载步也有工作量这一项，得到精确式。再用独立穷举核对自编小图的最优步数。
- 阻塞收发误区核对 PC4 的收发匹配及 Performance tuning using modeling 中明确采用配对后完成的例子。PC-E10 只模拟这类无缓冲语义。PC-E09 另按该节的消息成本模型计算，同一链路上不重叠是题设。
- 映射、树归约和包含式／不包含式扫描的定位核对 PC5 的定义与开销表。题目计算只计明确写入的操作，与库的真实实现分开。

## 复核

在仓库根目录运行 `python docs/content-research/checks/parallel-computing.py`。脚本用标准库的整数、精确分数、任务图模拟和穷举逐项断言。只使用合成数据。PC-E12 的结果对照实际使用本地进程池，题设耗时用于计算练习。

| 项目 | 复核方式与结果 |
| --- | --- |
| 主例 | 递推计算 W=10、D=4。逐步验证依赖并重放 1、2、3 工作者用时 10、6、4。后两者的通用界分别为 [5,7]、[4,6]。穷举包括少于可用处理器数的合法选择，核对最优 6、4 步。加速比分别 5/3、5/2，效率均 5/6。 |
| PC-E01 | 两条路径长度均为 9，工作量 16。两工作者容量下界 8，结合路径后下界为 9。 |
| PC-E02 | 按字母序模拟 (a,b)、(c,d)、(e,g)、(f)。W=7，D=3，界为 4 到 5 步，实际 4 步。 |
| PC-E03 | 字母序满载优先使用 4 步，优先启动三项依赖链可用 3 步。枚举最优值 3。 |
| PC-E04 | 串行基线 60 秒。六工理想时长 15 秒，加速 4、效率 2/3、理想极限 10。增加同步后 18 秒，加速 10/3。 |
| PC-E05 | 从四动作全排列筛保序交错 6 种，14、17、21 分别出现 2 次。 |
| PC-E06 | 三种负载为 (17,13,3)、(15,10,8)、(10,10,13)，每种总负载 33，最后完成用时 17、15、13。 |
| PC-E07 | 层结果 (5,5,4,4)、(10,8)、(18)。串行求和 18，七个加法，三层路径。 |
| PC-E08 | 块内前缀和、块总和 (9,4,9)、偏移 (0,9,13) 全部断言。合并后 (4,3,9,11,8,13,14,22,22)，与串行逐项一致。 |
| PC-E09 | 每小条 8 微秒，分开 32 微秒，合并 14 微秒，节省 18 微秒。 |
| PC-E10 | 双方先发送时 0 条匹配，动作无法完成。调整顺序后收值 (5,3)，完成 2 条匹配。 |
| PC-E11 | 屏障时刻 7。等待 (3,0,2)，合计 5。结束 (13,8,10)，墙钟用时 13。 |
| PC-E12 | 输出共 24 项，索引和 276、平方和 4324、输出和 5152。2、4 工作者的两次实际本地映射均与串行逐项一致。示意耗时算得加速比 (1,8/5,12/5)、效率 (1,4/5,3/5)。 |

## 待解决

- 登记来源均已核验。此前浏览打开过 [CMU 15-210 导论讲义候选](https://www.cs.cmu.edu/~15210/notes/introduction.pdf)，终端直接读返回 404，当日改用可访问的 PC2 教材。另打开过 [CMU 15-210 分册 Algorithm Design And Analysis](https://www.cs.cmu.edu/afs/cs/academic/class/15210-f25/www/algobook/design/design.pdf) 查章节候选，正文统一指向已核对的完整教材或课程接口。以上候选均未登记。
- 未见图谱疑点。并行计算基于计算机体系结构与算法设计分析。多核一致性、GPU 体系结构与计算、高性能计算按独立后续展开。本页使用本地模拟，复核脚本只运行标准库进程池，无需设备工具链或集群账户。
