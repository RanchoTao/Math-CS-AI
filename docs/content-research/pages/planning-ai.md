# 自动规划｜planning-ai

## 来源

下列一手材料于 2026-11-30（JST）实际打开，共四套独立教学实现。

| 实现 | 打开的地址与侧重 |
| --- | --- |
| [PLA]、[PLP] Poole 与 Mackworth《Artificial Intelligence: Foundations of Computational Agents》第三版 | [第 6 章 Deterministic Planning](https://artint.info/3e/html/ArtInt3e.Ch6.html)、[§6.1 状态、动作、目标](https://artint.info/3e/html/ArtInt3e.Ch6.S1.html)、[§6.2 前向规划](https://artint.info/3e/html/ArtInt3e.Ch6.S2.html)、[§6.3 回归规划](https://artint.info/3e/html/ArtInt3e.Ch6.S3.html)、[第 12 章 Planning with Uncertainty](https://artint.info/3e/html/ArtInt3e.Ch12.html)与[§12.5 Decision Processes](https://artint.info/3e/html/ArtInt3e.Ch12.S5.html)。用同一任务表述比较了前向规划和回归规划，并另讲随机转移与策略。同一教材计为一套。 |
| [PLM] MIT AIRR | [L04 Constraint Satisfaction and Factored Planning](https://airr.mit.edu/_static/fall23/lectures/lec04/L04-CSP-Planning.pdf)。以因子化事实表示说明 STRIPS 和 PDDL，区分领域与问题，把求解转为路径搜索。 |
| [PLR]、[PLH] University of Basel《Foundations of Artificial Intelligence》 | [F3 Automated Planning: Delete Relaxation](https://ai.dmi.unibas.ch/_files/teaching/fs25/ai/slides/ai-f03-handout4.pdf) 和 [F4 Automated Planning: Delete Relaxation Heuristics](https://ai.dmi.unibas.ch/_files/teaching/fs25/ai/slides/ai-f04-handout4.pdf)。从放宽后的事实可达性出发，比较最大、加和及 FF 启发式。本文只要求前两种。 |
| [PLU] Dana Nau／University of Maryland | [CMSC 722 课程页](https://www.cs.umd.edu/~nau/cmsc722/)、[课程使用的讲义目录](https://www.cs.umd.edu/~nau/planning/slides/)、[第 4 章 State-Space Planning](https://www.cs.umd.edu/~nau/planning/slides/chapter04.pdf)、[第 9 章 Heuristics in Planning](https://www.cs.umd.edu/~nau/planning/slides/chapter09.pdf)、[第 11 章 Hierarchical Task Network Planning](https://www.cs.umd.edu/~nau/planning/slides/chapter11.pdf)、[第 16 章 Planning Based on Markov Decision Processes](https://www.cs.umd.edu/~nau/planning/slides/chapter16.pdf)。在经典规划基础上展开层次任务方法和随机规划。 |

共同核心是明示状态、动作及目的，用当前事实计算动作能否执行与执行结果，再用模型验证计划。教材和 UMD 对照前向状态与回归子目标，MIT 更注重命题化和 PDDL 的领域分工，Basel 深入比较删除松弛的估价。本文以经典模型为主，把层次方法和随机策略控制在可手算的单个任务。

## 出处核对

- 经典规划定义与目标包含关系核对 [PLA] 第 6 章前言、§6.1.1 Explicit State-Space Representation 和 §6.2 Forward Planning 的 nodes、arcs、goal node。本文只用有限正事实子集，允许比目标多的真事实。
- 动作前置与效果核对 [PLA] §6.1.2 The STRIPS Representation 中 precondition、effect、STRIPS assumption 的陈述。教材允许派生特征和变量赋值，本页选用互斥的增加与删除集合。PDDL 实例化、领域与问题以及状态转移分别核对 [PLM] 的 Planning domain description language、Path-search problem given PDDL domain and problem、State transition function。
- 计划、回归定义和回归误区核对 [PLA] §6.2 的前向路径、§6.3 Regression Planning 首段和对回归节点、弧、停止条件的陈述。原创推导对应 §6.3 的 possible、useful 以及前置条件与未被效果直接达成的子目标的并集。本文的正事实等价式一般性地刻画任一合法最后一步，搜索时还可使用教材的 useful 过滤。归档实例的符号、动作、代价及数值为本页编写。
- 删除松弛定义核对 [PLR] F3.2 第 10 张 Relaxed Planning Tasks 的动作松弛及任务松弛两条定义。启发式和原计划误区核对 [PLH] F4.1 的 Relaxed Planning Graphs，以及 F4.2 第 13–17 张幻灯片的聚合式、示例和比较。第 17 张说明最大聚合可采纳，加和可能高估。柜位和实验实例为本页编写。
- 分层规划核对 [PLU] 第 11 章第 5–7 张幻灯片的 HTN Planning、Simple Task Network (STN) Planning、Methods，内容涉及 operators、primitive/nonprimitive tasks、方法前置与子任务。该讲义也谈部分序方法，本页仅用两种给定的有序方法做显式回放。
- 随机结果误区、第七章及 PL-E10 按 [PLP] §12.5 Decision Processes 开头的 MDP 转移定义和 §12.5.1 Policies 的可观测条件与策略。第 12 章前言也解释为何要事先规划怎样根据结果行动。有限重试、剩余次数入状态和分支算术为本页例子，不要求先修 MDP 求解。

## 复核

运行 python -X utf8 docs/content-research/checks/planning-ai.py。使用 Python 标准库重放动作，穷举事实集合，比较队列和优先队列输出，并以 Fraction 验证随机分支。以下全部通过。

| 项目 | 实跑结果 |
| --- | --- |
| 推导和主例 | 回归 CR、C、PL、P、DF。正向状态 DF、P、PL、CL、CLR。四步的总代价为 4，终态满足 CR。 |
| PL-E01 | DFR 经封装得到 PR，目标 CR 被 CLR 包含。 |
| PL-E02 | 封装后为 P，第二步入柜缺 L，保留首个失败点。 |
| PL-E03 | 广度优先找两步代送方案、代价 7。一致代价搜索选四步，代价 4。 |
| PL-E04 | CP 与入柜的删除集冲突。CL 回归为 PL，从 PL 经入柜得到 CL。 |
| PL-E05 | 枚举 64 个状态、4 个动作、64 个目标，共 16,384 组，转移和回归的布尔结果全部一致。 |
| PL-E06 | 正常初态见 5 个状态并返回 4 步，只有 D 时见 1 个状态且无计划。 |
| PL-E07 | P、L、C、R 的最大标签为 1、2、3、4，加和标签为 1、2、4、5。目标聚合为 4、9，真实最优代价 4。 |
| PL-E08 | 原任务共 3 个可达状态，无计划。松弛任务预期的两步可执行且达标。 |
| PL-E09 | 甲方法有效并到达目标，乙方法到第 2 步入柜时缺 L。 |
| PL-E10 | 分支概率 3/4、3/16、1/16 合计 1。重试成功率 15/16，只试一次为 3/4，重试策略期望 5/4 次。 |
| PL-E11 | n=0、2、3 时，h=0 有效弹出次数为 5、13、21，最大启发式为 5、5、5。两者各组代价均为 4，计划一致。 |
| PL-E12 | 两个前缀都可执行，从 DFR 得 CLR 并成功，从 DF 得 CL、缺 R。 |
| 项目 | 比对四种公开测试输入的回放与最优结果，已达标初态返回空序列，删去登记动作的任务返回无计划。 |

## 待解决

- 正文无待核验条目。Tavily 提取返回用量上限 432，同一轮直接打开上述教材和原始课程资料完成核验。另打开[教材参考文献](https://artint.info/3e/html/ArtInt3e.bib.html)及 [Automated Planning and Acting 讲义目录](https://www.cs.umd.edu/users/nau/apa/slides/)，用于核对入口，未计入页内来源。
- 未发现图谱关系疑点。搜索与启发式提供队列、代价及估价，知识表示与推理提供状态命题和谓词。随机分支只涉及题内给定的有理数和有限结果树。通用随机控制、复杂工具执行及长时任务学习保留给专门节点。
