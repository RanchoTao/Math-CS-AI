# 形式化验证（formal-verification）

- 范围。L6，程序语言与软件。顺序程序的 Hoare 证明、有限状态模型检测、有界检查和并发公平性。
- 共同核心。明确初态、原子转移和待证谓词，区分有限坏路径与无限进度，交代模型与实现之间的假设。
- 主要差异。Software Foundations 给出赋值、顺序和循环规则；Lamport 以并发规格和 TLC 说明可达图，再区分两种公平；NuSMV 给 CTL 的可查询语法；Biere 等解释如何把有界见证转成可满足性。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [FV-H · Software Foundations](https://softwarefoundations.cis.upenn.edu/plf-current/Hoare.html) | 2026-12-01 | Sequencing + Assignment、While Loops、部分和全正确性段落 |
| [FV-L · Lamport 作者稿](https://lamport.azurewebsites.net/pubs/spec-and-verifying.pdf) | 2026-12-01 | §2 TLA+ 和 TLC，Init、Next、Liveness 以及可达状态和不变式 |
| [FV-F · Lamport 教材原文](https://lamport.azurewebsites.net/tla/book-02-02-27.pdf) | 2026-12-01 | 第 8 章开头解释安全和活性；§8.4、§8.6 弱与强公平 |
| [FV-N · NuSMV 官方教程](https://nusmv.fbk.eu/userman/v21/nusmv_2.html) | 2026-12-01 | CTL model checking 的 AG、EF、AF 及嵌套性质 |
| [FV-B · Biere 等论文存档](https://www.cs.cmu.edu/~emc/15-820A/reading/biere99symbolic.pdf) | 2026-12-01 | §1 的长度界和可满足性；§4 Translation；§5 的完备边界 |

## 待核验

无。所用材料都已打开对应位置。

## 复核

运行 `python docs/content-research/checks/formal-verification.py`。脚本使用枚举、广度优先、显式有限约束与 EF/AF 的最小不动点。所有模型和题目为自拟，无需安装外部的模型检测器。

| 项目 | 结果 |
| --- | --- |
| 主例 | 3 态、7 边，EF 为真、AF 为假 |
| FV-E01–E04 | 整数边界 2；中间 x=5、终态 y=10；循环终态 a=10；有非终止自环 |
| FV-E05–E08 | 3 个可达安全态；核对 CTL；检查触发为空；深度 2 无见证、深度 3 有 |
| FV-E09–E12 | 2 个交错、4 个状态；弱公平排除连续使能停顿；4 个状态及最短反例；抽象可达和实际不可达 |

## 图谱关系

必要前置为程序语义、类型系统和数理逻辑，直接后续为定理证明与证明助手。本轮未发现须报告的疑似错误。
