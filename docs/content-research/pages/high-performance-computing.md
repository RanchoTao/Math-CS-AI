# 高性能计算（high-performance-computing）

- 阶段与范围。L5，计算机系统。落在并行计算和数值线性代数的交界，面向计算科学的扩展实验。依赖边仍以图谱为准。
- 三套课程实现。LLNL 教程以通用并行模型、负载和波动模板为重点；UC Berkeley 的 CS267 用 1D 与不同网络上的矩阵乘引入 α+βm 的通信成本；Cornell 的 CS 5220 用内存层级与分块解释单处理器核的局部性。共同核心是分解计算、核算数据移动、测量并验证结果。MPI 标准为非阻塞完成语义提供一手定义，原始 Roofline 报告给算力与带宽上界。
- 主要差异。LLNL 示例从物理网格及边界展开，CS267 把网络拓扑作为算法参数，CS 5220 更强调核内复用和内存层级。本页将并行分解、设备内存和数值残差放在同一个验收流程中，使用简化可复算的参数。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HP-L · LLNL Introduction to Parallel Computing Tutorial](https://hpc.llnl.gov/documentation/tutorials/introduction-parallel-computing-tutorial) | 2026-11-30 | Scalability、Domain Decomposition、Communications、Load Balancing、Granularity、1-D Wave Equation Parallel Solution |
| [HP-D · James Demmel, CS267, Mapping Matrix Multiplication to Different Architectures](https://people.eecs.berkeley.edu/~demmel/cs267-1995/lecture11/lecture11.html) | 2026-11-30 | 1D Blocked Layout 的消息启动时间、每字开销和通信与计算分项 |
| [HP-M · MPI Forum, MPI 4.1 Nonblocking Communication](https://www.mpi-forum.org/docs/mpi-4.1/mpi41-report/node71.htm) | 2026-11-30 | 非阻塞发送和接收的启动与独立完成、缓冲区与重叠条件 |
| [HP-T · Cornell CS 5220, Matmul and tiling](https://www.cs.cornell.edu/~bindel/class/cs5220-f15/slides/2015-09-08-matmul.html) | 2026-11-30 | Matrix multiply 普通循环、blocking 建议、Simple model 的双层存储访问 |
| [HP-R · Williams、Waterman、Patterson, Roofline](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf) | 2026-11-30 | §3 The Roofline Model 中的 DRAM 字节口径、Figure 1a 与最小上界式 |

## 待核验

本页没有采用待核验条目。

## 复核

在仓库根目录运行 `python docs/content-research/checks/high-performance-computing.py`。脚本枚举邻接域和分块访问量，并用有理数复核计算、通信、数值残差和所有比值。练习计时为给定模型，未将它们列作物理机器的实测结果。

| 项目 | 结果 |
| --- | --- |
| 主例 | 条带 2048 字、方块 1024 字；α=5 μs 时 12.048、21.024 μs；α=0.3 μs 时 2.648、2.224 μs；临界 0.512 μs |
| HP-E01–E04 | 强扩展速度比 10/3、16/3，效率 5/6、2/3；弱扩展效率 2/3，总吞吐比 16/3；Amdahl 速度比 80/17、极限 10；聚合少用 189 μs |
| HP-E05–E08 | 负载 26、10、4 与 14、13、13；网格消息 2、4 条和用时 0.736、0.704 μs；归约 6.024、14.056 μs；重叠模型 56→38 μs |
| HP-E09–E10 | 块长 8、16 的流量 557 056、294 912 B，运算强度 16/17、16/9；分块矩阵乘与逐行点积给出相同结果 |
| HP-E11–E12 | 相对残差 1/35 和解误差 1/20；总时间 104、46、52 ms，最快为 4 进程 |

## 图谱关系

本轮未发现须报告的疑似错误。计算科学作为直接后续，用于说明数值仿真的实验衔接。
