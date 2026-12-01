# 多核与一致性（multicore-architecture）

- 阶段与范围。L5，体系结构与硬件软件协同。前置为计算机体系结构、并行计算。围绕缓存行权限、内存顺序和互连通信。
- 共同核心。Primer 与 MIT 讲义都追踪缓存权限和数据归属。RISC-V 的说明用允许的全局顺序和测试程序定义可观察行为。gem5 的 Garnet 文档说明这些协议消息怎样在片上被路由和排队。四者都能将硬件动作与可检验的事件分开描述。
- 主要差异。Primer 同时讲协议不变量和 SC、TSO。MIT 分别展示监听和目录的具体协议，含过渡状态。RVWMO 给出栅栏及读值公理，gem5 展示一套可配置的网络模型。本文中的流量和时延参数均为自拟分析模型。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MC-P · A Primer on Memory Consistency and Cache Coherence](https://pages.cs.wisc.edu/~markhill/papers/primer2020_2nd_edition.pdf) | 2026-11-30 | §2.4–2.4.1、§3.2–3.5、§3.9、Table 3.3、§4.1–4.2 Table 4.1 与 Figure 4.2、§6.4.1、§7.1、§7.3、§8.2.2、§9.2.2 |
| [MC-D · MIT 6.823 目录讲义](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/6620f8baa4395cc18ba2c03ecfcecc4c_handout12.pdf) | 2026-11-30 | Cache states、Home directory states 的 W(id)、T_R(dir)、T_W(id) 和转换表 |
| [MC-S · MIT 6.823 监听讲义](https://ocw.mit.edu/courses/6-823-computer-system-architecture-fall-2005/eddc1752317cffd12852547ef1e745d7_handout13.pdf) | 2026-11-30 | MBus Transactions、Cache to Cache Intervention、The Five Possible States of a Data Block |
| [MC-R · RVWMO Explanatory Material](https://docs.riscv.org/reference/isa/v20260120/unpriv/mm-eplan.html) | 2026-11-30 | §37.1.3.1–37.1.3.2、Table 3 及 §37.1.3.6 的 Rule 4 与 FENCE RW,RW |
| [MC-G · Garnet 2.0](https://www.gem5.org/documentation/general_docs/ruby/garnet-2/) | 2026-11-30 | Topology、Routing、Router Microarchitecture，含网格方向链路、XY 实现引用与仲裁 |

## 待核验

- RVWMO 独立规范入口本轮返回内容过短。页面采用已打开各节的官方解释材料。 [RVWMO 独立入口](https://docs.riscv.org/reference/isa/unpriv/rvwmo.html)

## 复核

在根目录运行 `python docs/content-research/checks/multicore-architecture.py`。按权限和事件模拟、整数计数、保序交错枚举、最短网格路径以及精确中位数比率复算。模拟数据也用代码复核，没有进行硬件实测。

| 项目 | 结果 |
| --- | --- |
| 主例 | 目录 8 份、广播 16 份，计点到点递送 |
| MCA-E01–E05 | 四次 MESI 状态和值与正文相符；同一行失效 5 次，分离为 0；16 核消息 12/32 份；目录位向量 32/64 KiB；脏所有者数据 9 |
| MCA-E06–E08 | SC 六个交错计数为 1、1、4；有栅栏且标志读到 1 时数据为 5；写缓冲两次读为 (1,0)，排空后为 (1,1) |
| MCA-E09–E12 | 请求与回复各 3 跳，往返 20 ns；切面 64 B/周期、积压 360 B；非原子和原子最终值分别为 1、2；模拟时延比 2.025 |

## 图谱关系

本轮未发现须报告的疑似关系错误。图谱无直接后续；GPU 体系结构、异构计算和软硬件协同设计作为同群边界。
