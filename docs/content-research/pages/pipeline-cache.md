# 流水线与缓存审核记录

## 来源

本轮于 2026-11-30（东京时间）打开 MIT 6.004、Berkeley CS 61C 和 CMU 18-344 三套独立教学实现。三个实现均通过重叠阶段说明吞吐量，并用受约束的执行时序讨论何时需要停顿。MIT 从同步电路的流水级切分推到性能，再以工作集介绍缓存。Berkeley 以五级 CPU 为起点，给出加载依赖时序、按组替换和多级访存时间的可检查算法。CMU 用方向预测的状态机推进到按地址索引的预测表。本页用固定流水级做推导，用单个饱和计数器做练习，缓存部分交叉采用 MIT 与 Berkeley 的范围。

- [PC-M] 7.1 Annotated Slides，核对 K-pipeline 的延迟、吞吐率和切分示例。2026-11-30。[MIT 讲义](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c7/c7s1/)
- [PC-L] 14.1 Annotated Slides，核对直接映射的索引、有效位、块尺寸与组相联取舍。2026-11-30。[MIT 讲义](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/)
- [PC-P] 9.1 Throughput, Latency, and the 5-Stage Pipeline，核对五级划分和延迟与吞吐的区分。2026-11-30。[Berkeley 讲义](https://notes.cs61c.org/content/pipeline/)
- [PC-D] Data Hazards，核对 §2、§4.3、§5 和 §5.1 Table 7，再用自编的四条依赖指令演算。2026-11-30。[Berkeley 讲义](https://notes.cs61c.org/content/pipeline-hazards/data-hazards/)
- [PC-C] 18-344 Fall 2025 Lecture 6，核对 PDF 第 71 页 Predicting Branch Outcomes 的两位饱和计数器状态图，以及相邻页的预测表背景。2026-11-30。[CMU 讲义](https://course.ece.cmu.edu/~ece344/course_documents/18344-f25-lecture6.pdf)
- [PC-B] Direct Mapped Cache，核对 §3.1 Tag, Index, and Offset 的余数映射、标记与偏移。2026-11-30。[Berkeley 讲义](https://notes.cs61c.org/content/caches-ii/direct-mapped/)
- [PC-S] Set-Associative Cache，核对 §3 的组内识别、§4 LRU、§5 写策略、§6 逐地址演算与写回。2026-11-30。[Berkeley 讲义](https://notes.cs61c.org/content/caches-ii/set-associative/)
- [PC-A] Average Memory Access Time，核对 Table 1、式 (1) 和 Exercise 2 解答的 Figure 4，分别确认未命中附加耗时和二级分母。2026-11-30。[Berkeley 讲义](https://notes.cs61c.org/content/caches-intro/amat/)
- 另打开 Berkeley 课程的 Control Hazards 作为错路径处理的对照。2026-11-30。[对照讲义](https://notes.cs61c.org/content/pipeline-hazards/control-hazards/)

## 出处核对

- 吞吐率定义和无停顿推导依据 [PC-M] 的 K-pipeline 段落，五级延迟误区对照 [PC-P] 9.1。以 i+j−1 对指令和级编号归纳是本页推导。
- 数据冒险定义、加载转发误区及原创主例用 [PC-D] §2、§4.3、§5 和 §5.1 的 Table 7。转发按值所在的级间寄存器说明，加载结果到下一周期才能用于 EX。
- 饱和预测器定义用 [PC-C] PDF 第 71 页。直接映射定义和有效位误区用 [PC-B] §3.1，并交叉核对 [PC-L] 的有效位讨论。
- 平均访存定义用 [PC-A] Table 1 和式 (1)。二级未命中误区用同一页 Exercise 2 解答与 Figure 4。

## 复核

运行 `python docs/content-research/checks/pipeline-cache.py`。全部习题、主例和项目结果逐项打印，均与正文一致。

- 从逐周期模拟验证 512 组 k、n 的无停顿结束周期。主例的 EX 周期为 3、5、6、7，完成周期为 5、7、8、9；无依赖时末条在第 8 周期完成。
- PC-E01 两安排为 30 和 10 周期，首条 5。PC-E02 时钟 6 ns、首条 30 ns、末条 48 ns。PC-E03 合成场景按端口、操作数、下一地址分别归为结构、数据、控制冒险。
- PC-E04 单比特和两位预测各错 4、3 次，额外 8、6 周期，并输出逐步状态。PC-E05 没有转发时停 2、周期 8 结束，有转发时停 1、周期 7 结束。
- PC-E06 从 60 算出块号、索引、标记、偏移 7、3、1、4，并反算到原地址。PC-E07、E08 直接映射与两路轨迹是 MHMM、MHMH，比例 1/4、1/2。
- PC-E09 精确算得 7/2 ns 和 140 ns。PC-E10 用三类路径加权得 13/5 周期，到主存 1/50。PC-E11 独立复算两写加替换的下层事务 2、1 次。
- PC-E12 冷暖轨迹 MMHH、HHHH。项目加测三块竞争两路，最少最近使用替换序列为 MMHMHM。

## 待核验

- 正文来源均可读。Cornell 两个流水线候选请求超时，未引入该校课程编号或位置。[Cornell 2025 秋季候选](https://www.cs.cornell.edu/courses/cs3410/2025fa/notes/pipeline.html) · [Cornell 2025 春季讲义候选](https://www.cs.cornell.edu/courses/cs3410/2025sp/lectures/11-pipelining_performance.pdf)
- Berkeley 的单独写策略候选路由无法访问，写策略以 [PC-S] §5–6 核对。[候选路由](https://notes.cs61c.org/content/caches-intro/writing/)

## 图谱与边界

- 节点为 L3，必要前置为计算机组成原理，直接后续为计算机体系结构。正文保留抽象指令与逻辑缓存行为，计算全部基于题设的顺序模型。未发现图谱关系疑点。
