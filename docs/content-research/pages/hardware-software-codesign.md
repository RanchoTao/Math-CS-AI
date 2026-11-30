# 软硬件协同设计（hardware-software-codesign）

- 范围。L6，体系结构与硬件软件协同。工作负载划分、流水、带宽、接口正确性、时延和能量。
- 共同核心。划分需用同一功能与边界比较，配合数据移动和调度限制，优化须由整条路径量化。
- 主要差异。Brno 课程强调系统级分配、绑定、调度与低功耗；Véstias 和 Duarte 的课程实验把剖析、接口及通信作为实际设计步骤；AMD 文档给具体 HLS 与突发行为。Roofline 约束可达上界，Linux 文档补充 DMA 完成与可见性的关系。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HW-V · Brno 官方课程](https://www.fit.vut.cz/study/course/HSCa/.en) | 2026-12-01 | Learning objectives 与 Syllabus of lectures 的划分、调度、优化和低功耗 |
| [HW-L · Véstias 与 Duarte 原稿](https://web.tecnico.ulisboa.pt/~ist14551/papers/REC17.pdf) | 2026-12-01 | 首页题名及署名、Table I、Lecture 10 的剖析、划分与通信 |
| [HW-P · AMD UG1399 2021.1](https://docs.amd.com/r/2021.1-English/ug1399-vitis-hls/Function-and-Loop-Pipelining) | 2026-12-01 | Function and Loop Pipelining 正文、Figure 1–2、II 和 latency |
| [HW-B · AMD UG1399 2024.2](https://docs.amd.com/r/2024.2-English/ug1399-vitis-hls/AXI-Burst-Transfers) | 2026-12-01 | Burst Semantics、Pipeline Burst |
| [HW-R · Berkeley Roofline 报告](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf) | 2026-12-01 | §3 的 DRAM 运算强度、Figure 1a 与 Attainable GFlops/sec |
| [HW-D · Linux 核心文档](https://docs.kernel.org/core-api/dma-api-howto.html) | 2026-12-01 | DMA Direction 和接收示例中等待完成与同步读取 |

## 待核验

- [LBL 的候选讲义链接](https://crd.lbl.gov/assets/pubs_presos/parlab08-roofline.pdf) 本轮无法访问，正文使用已读的 Berkeley 原始技术报告。

## 复核

运行 `python docs/content-research/checks/hardware-software-codesign.py`。全部时间、资源和输入为自拟，用分数、离散调度、状态模拟与逐维比较复算。未将模型数值作为上板测量。

| 项目 | 结果 |
| --- | --- |
| 主例 | 临界批 41，批 64 的两路径耗时 1424、1064 ns |
| HW-E01–E04 | 端到端 48 ms；给定另一参数无盈亏点；30 周期为 120 ns；读端口需 4 或 2 周期 |
| HW-E05–E08 | 80、56 ns；Roofline 32、64 GFLOP/s；流水与串行 30、50 μs；饱和 127、回绕 −116 |
| HW-E09–E12 | 可见性依赖同步；能耗 30、21 mJ，时限只能选 CPU；Pareto 可行选 B；配对比中位 5/4 |

## 图谱关系

必要前置为计算机体系结构和编译原理，暂无直接后续。本轮未发现须报告的疑似错误。
