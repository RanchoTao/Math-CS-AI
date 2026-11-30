# 在线算法（online-algorithms）

- 阶段与范围。L5，理论计算机科学。根据算法设计与分析、概率论两项前置，讨论在线信息、最坏比较、租买、作业调度、分页、匹配和固定对照。
- 共同核心。Alberta、MIT 和 Waterloo 的课程都先定义信息何时可见，再用知道完整请求的对照做竞争分析。Sleator 与 Tarjan 把替换和缓存大小作为比较条件。Karp 等把随机优先次序用于不可撤销的匹配。Hazan 给出以后逐轮学习所用的固定对照。
- 主要差异。租买的比较对象是知道期限的成本最优，分页和调度还受资源容量约束，匹配是收益最大化。固定对照遗憾用的是加性差值，且持续采用同一个动作。小规模枚举只能验证限定域。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [OA-A · University of Alberta CMPUT 498/501 Lecture 23](https://webdocs.cs.ualberta.ca/~mreza/courses/AdvancedF25/scribe23.pdf) | 2026-11-30 | §23.1 Definitions 1–2、§23.1.1 Rent-or-Buy、Lemma 1 |
| [OA-M · MIT 6.854 Notes 25](https://courses.csail.mit.edu/6.854/21/Notes/n25-online.html) | 2026-11-30 | Motivation、Definition: competitive ratio、Graham’s Rule、Randomized Online Algorithms 小节的 Adversaries |
| [OA-W · University of Waterloo CS 466 Lecture 17](https://cs.uwaterloo.ca/~r5olivei/courses/2024-spring-cs466/lecture17.pdf) | 2026-11-30 | Paging 的 Belady、LRU 和 Phases 分段 |
| [OA-P · Sleator 与 Tarjan 原论文](https://www.cs.cmu.edu/~sleator/papers/amortized-efficiency.pdf) | 2026-11-30 | §4 Paging、MIN 与 LRU 定义、Theorems 5–6 的比较模型 |
| [OA-K · Karp、Vazirani 与 Vazirani 原论文](https://people.eecs.berkeley.edu/~vazirani/pubs/online.pdf) | 2026-11-30 | §2 Problem Statement、The Ranking Algorithm；论文主要设定有完美匹配 |
| [OA-H · Introduction to Online Convex Optimization](https://arxiv.org/pdf/1909.05207) | 2026-11-30 | §1.1 的式 (1.1)、§10.1 Dynamic Regret |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/online-algorithms.py`。用有理数计算竞争成本和期望，用全分派枚举检查调度最优，用缓存状态动态规划独立核对 MIN。练习中的请求和损失序列为编辑自拟。

| 项目 | 结果 |
| --- | --- |
| 主例 | 阈值 7 的比为 1、13/7、13/7；阈值 5 和 9 的最坏比为 11/5、15/7 |
| OA-E01–E05 | 价格为 9、租金 2 时阈值 4 最优；价格 8 时最优比 15/8；固定对手的随机阈值比 13/8；调度实例结果 11/8、5/3 |
| OA-E06–E08 | LRU 与 MIN 缺页 6、5；相位 ABA、CBC、A；循环长度 9 时 9/6，长度 18 时 18/10 |
| OA-E09–E12 | 匹配 1 对 2，Ranking 份额 3/4；固定遗憾 2、−2；729 序列中 6 条达到最大比 3/2 |

## 图谱关系

已核对算法设计与分析、概率论和直接后续在线学习。本轮未发现须报告的疑似错误。
