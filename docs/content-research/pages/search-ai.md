# 搜索与启发式审核记录

图谱节点 `search-ai` 为 L2 课程节点，页面为 v2 草稿。例子使用有限确定性图与有限离散配置。

## 来源

以下八条地址均在 2026-11-30（JST）打开并核对所列正文，直接 HTTPS GET 均返回 200。

- [SA1] Berkeley CS188《Introduction to Artificial Intelligence》§1.2 `State Spaces and Search Problems`。核对开头的状态空间、动作、后继、代价、起点与目标判定，以及同一环境可以有不同的有效搜索状态表示。<https://inst.eecs.berkeley.edu/~cs188/textbook/search/state.html>
- [SA2] Berkeley CS188 §1.3 `Uninformed Search`。核对开头的前沿与 TREE-SEARCH，§1.3.1 的 DFS 栈，§1.3.2 的 BFS 队列、步数和最优条件，以及 §1.3.3 的 UCS 代价键。<https://inst.eecs.berkeley.edu/~cs188/textbook/search/uninformed.html>
- [SA3] Berkeley CS188 §1.4 `Informed Search`。核对 §1.4.1 的曼哈顿距离与问题放松，§1.4.2–1.4.3 的贪心与 A* 键，§1.4.4 `Admissibility` 的反例和 `A*-GRAPH-SEARCH` 代价比较。<https://inst.eecs.berkeley.edu/~cs188/textbook/search/informed.html>
- [SA4] Berkeley CS188 §1.5 `Local Search`。核对开头的目标配置与路径目标分工，以及 §1.5.1 `Hill-Climbing Search` 中的严格提升、平台、平移和重启。<https://inst.eecs.berkeley.edu/~cs188/textbook/search/local.html>
- [SA5] Stanford CS221，Autumn 2018，Liang，`Lecture 6: Search II`。核对 `Consistent heuristics`、`Correctness of A*`、`Proof of A* correctness` 的非负改写边权与望远镜求和，及 `Admissibility` 的定义。<https://web.stanford.edu/class/archive/cs/cs221/cs221.1192/lectures/search2-6pp.pdf>
- [SA6] David L. Poole 与 Alan K. Mackworth《Artificial Intelligence: Foundations of Computational Agents》3e，§3.5 `Uninformed Search Strategies`。核对 §3.5.1–3.5.2 的 BFS／DFS 邻居次序、栈队列和潜在循环，以及 §3.5.4 `Lowest-Cost-First Search` 的最小路径和出队顺序。<https://www.cs.ubc.ca/~poole/aibook/3e/html/ArtInt3e.Ch3.S5.html>
- [SA7] 同一开放教材 §3.7 `Pruning the Search Space`。核对 §3.7.2 `Multiple-Path Pruning` 的关闭表、低代价路径和一致性条件，及 §3.7.3 `Summary of Search Strategies`。<https://www.cs.ubc.ca/~poole/aibook/3e/html/ArtInt3e.Ch3.S7.html>
- [SA8] 同一开放教材 §4.6 `Local Search`。核对 §4.6.1 `Iterative Best Improvement` 中的局部／全局最优区别，以及 §4.6.2 `Randomized Algorithms` 的重启及随机步。<https://www.cs.ubc.ca/~poole/aibook/3e/html/ArtInt3e.Ch4.S6.html>

## 成熟实现比较

- Berkeley CS188 先教状态表示，再从前沿的数据结构解释无信息搜索和带启发式的搜索，随后用反例解释图搜索中的重复状态处理，并单列局部搜索。
- Stanford CS221 用有限状态图和改写边代价推导 A*。与直接按 f 写伪代码的 Berkeley 实现相比，这个推导便于解释逐边一致性如何保证出队条件。
- Poole 与 Mackworth 从通用搜索过程出发，分开比较路径成本、访问多个相同状态的剪枝和无须保留路径的局部优化，附带无限搜索空间上的条件讨论。
- 三套实现的共同核心是明确状态、动作及目标，按前沿规则选路，并用启发式和重复状态规则约束最优性。本文将证明限制于有限图，给出非负及零权边的实现检查。局部搜索使用 [SA4] 与 [SA8] 对照，只保留爬山、平台及重启。

## 出处核对

| 部件 | 已核验的位置与使用方式 |
| --- | --- |
| 状态空间与搜索前沿 | [SA1] §1.2 枚举问题元素和两种状态表示，[SA2] §1.3 开头说明前沿保存部分路径。电量示例为原创。 |
| 三种优先键 | [SA3] §1.4.2–1.4.4 逐项给出贪心、A* 与 UCS 的代价键，[SA6] §3.5.4 核对 UCS。 |
| 可采纳和一致 | [SA5] `Consistent heuristics` 与 `Admissibility` 定义，结合 [SA7] §3.7.2 对逐边条件和任意路径的关系。本文明确启发式非负和目标值零。 |
| 局部最优 | [SA4] §1.5.1 解释严格爬山和平台，[SA8] §4.6.1 区分局部／全局，§4.6.2 说明重启。 |
| 推导 | [SA5] `Proof of A* correctness` 的逐边改写及望远镜求和，[SA7] §3.7.2 核对 UCS 出队性质。[SA6] §3.5.4 另外讨论有正代价下界的搜索树。本文在有限图上直接证明非负边权、严格改善与有效目标出队版本，未把无限树结论套给零权图。 |
| 例题 | [SA3] §1.4.2–1.4.4 说明优先队列和更小代价路径更新的规则，图与全部边权由本项目编写。 |
| 误区 | [SA2] §1.3.2 的 `Optimality`， [SA7] §3.7.2 的更便宜路径，[SA3] §1.4.4 末段的图搜索反例，以及 [SA8] §4.6.1–4.6.2 的局部最优和重启。本文仅比较给定预算中的重启结果。 |

## 复核

从仓库根目录运行 `python docs/content-research/checks/search-ai.py`。标准库的队列和堆走查图搜索，独立枚举无重复状态的路径验证最优代价，并运行逐边改权、一致性检查和有界平移。所有断言通过。

| 部件 | 复核结果 |
| --- | --- |
| 推导 | 课内图八条改写权重依序为 (1,2,4,0,1,1,2,0)。同一批 S 到 T 路径的代价由 (6,7,8,9,9,9) 变为 (1,2,3,4,4,4)。改写后 UCS 的键恰为 A* 键减 5，出队状态顺序相同。 |
| 例题 | BFS 路径 S→T，代价 9，一步。UCS 出队 (S,B,A,C,T)，有效 g=(0,1,2,4,6)。A* 出队 (S,A,C,T)，优先键 (5,6,6,6)。两者都返回 S→A→C→T，代价 6。 |
| SA-E01 | (S,1)→(C,0)→(C,2)→(T,0)，耗时 3。无其他终点电量可达。 |
| SA-E02 | BFS 出队 (S,A,B,C,T)，路径 S→B→T 长 2。DFS 取出 (S,A,C,D,T)，同名路径长 4。 |
| SA-E03 | 有效出队 (S,0)、(B,2)、(A,4)、(T,7)，旧 A(6) 被跳过。返回 S→B→A→T。 |
| SA-E04 | 贪心路径 S→B→T、13，UCS 路径 S→A→T、7。候选启发式逐边一致。 |
| SA-E05 | 改写权重 (1,0,1,1)，两条路径代价 (5,6) 改为 (1,2)，排序保持。 |
| SA-E06 | 真正剩余代价 (4,2,0)，估计 (4,1,0) 逐点可采纳，仅 S→A 违反一致性。 |
| SA-E07 | 真正剩余代价 (5,3,4,0)，B→A 违反一致性。永久关闭出队 (S,A,B,T)、代价 6；重开出队 (S,A,B,A,T)、代价 5。 |
| SA-E08 | 四邻网格起点估计 4，逐边一致，最短四步、代价 8。允许同价斜走的反例估计 4、真实代价 2。 |
| SA-E09 | 无解仅取出 S,A；起点为 T 时路径 [T]，代价 0；零权环测试返回 [S,B,T]，代价 2。 |
| SA-E10 | 三次爬山轨迹 (0,1)、(2,1)、(3,4,5)，末端分数 (4,4,8)。穷举最大值 8。 |
| SA-E11 | 严格版本轨迹 (1)，得 3。有一次平移的版本为 (1,2,3)，得 6。 |
| SA-E12 | 两次均返回 S→A→T，代价 3。h=0 的有效出队与边扫描均为 5，非零 h 均为 3。 |
| 项目 | 课内图四种运行均复核。BFS 扫边 7，贪心扫描 3，UCS 扫描 8，A* 扫描 6。贪心有效出队 (S,T)，走直达路线的代价 9。独立枚举证实最小值 6。 |

## 待核验与图谱

- 待核验条目无。
- 图谱必要前置为数据结构，算法设计与分析是推荐关联。直接后续为约束满足、自动规划、博弈智能。课内算法只依赖栈、队列、堆、状态表与基础算术，未引入复杂度课程的设计分析、约束传播和对手决策。未发现图谱关系疑点。
