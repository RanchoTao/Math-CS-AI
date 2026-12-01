# 约束满足审核记录

## 来源

- [CSP1] CMU 07-280 AI/ML I 课程讲义。2026-11-30（JST）实开，核对 CSP Formulation 的变量、域、关系和作用域，Constraint Graph 的二元边，以及 Backtracking Search、Filtering Algorithms 下的分支与支持规则。[CMU 课程讲义](https://www.cs.cmu.edu/~07280-f26/notes/csp/index.html)
- [CSP2] Berkeley CS 188 的 §2.2 Solving Constraint Satisfaction Problems。2026-11-30（JST）实开，核对固定变量顺序、已赋值约束检查以及试值失败后回溯。[回溯搜索](https://inst.eecs.berkeley.edu/~cs188/textbook/csp/solving.html)
- [CSP3] Berkeley CS 188 的 §2.3 Filtering。2026-11-30（JST）实开，核对 forward checking 段、弧的双向表示、支持判据、因尾端域变小而重查入弧及 AC-3 的停止条件。[前向检查和 AC-3](https://inst.eecs.berkeley.edu/~cs188/textbook/csp/filtering.html)
- [CSP4] Poole、Mackworth《Artificial Intelligence: Foundations of Computational Agents》第 3 版 §4.3。2026-11-30（JST）实开，核对 Example 4.17 前的弧一致定义、Figure 4.4 的队列规则、Example 4.20 的一致但无解反例。[一致性算法](https://artint.info/3e/html/ArtInt3e.Ch4.S3.html)
- [CSP5] 同书 §5.2。2026-11-30（JST）实开，核对命题可满足性、子句、§5.2.1 的每值布尔变量、恰一值编码和禁配对，核对 Examples 5.5–5.6 和末段传播、分支的讨论。[命题约束](https://www.artint.info/3e/html/ArtInt3e.Ch5.S2.html)
- [CSP6] Berkeley CS 188 的 §2.4 Ordering。2026-11-30（JST）实开，核对开头最少剩余值与最少限制值算法。[变量与值排序](https://inst.eecs.berkeley.edu/~cs188/textbook/csp/ordering.html)
- [CSP7] Poole、Mackworth 3e §4.4。2026-11-30（JST）实开，核对 Figure 4.6 第 10–14 行按两份域副本分案，以及算法之后用并集枚举全解的说明。[分割域](https://artint.info/3e/html/ArtInt3e.Ch4.S4.html)

CMU、Berkeley 和 Poole、Mackworth 教材三套独立教学实现都从变量、域、局部约束出发，在搜索时利用可证无效的组合剪枝。CMU 把一般搜索和约束建模并列，Berkeley 用回溯、筛选和排序组织求解，作者教材从传播、域分割推进到命题编码和单元传播。正文取二元有限域的共同框架，再用小型 SAT 编码检验完整赋值与布尔模型的对应。

## 出处核对

- CSP 定义与部分、完整赋值核对 [CSP1] CSP Formulation。前向检查和回溯分别对应 [CSP3] §2.3 与 [CSP2] §2.2。采用各子分支独立域副本的实现参考 [CSP7] Figure 4.6，失败支留不下删值状态。
- 二元弧只检查其尾端值，反向用同一关系逆序计算。依据 [CSP3] §2.3 和 [CSP4] 定义。正文另写双向包含与归纳，证明删值前后完整解集合相等。展示卡约束、初始域、处理顺序和数值为本项目编写。
- 局部一致不推出可满足性，见 [CSP4] Example 4.20 的等号与不等号反例。本页采用两色不等三角形，并追加分支固定和 CNF 编码的联动练习。MRV、LCV 依据 [CSP6]，平局用邻居数及用一次前向检查计 LCV 分数属于题设约定。
- CNF 的恰一值及禁配对规则核对 [CSP5] §5.2.1。教材 Example 5.5 用严格顺序及化简子句，CSP-E09 另写总和约束并直接编译全部禁止配对。单元传播核对同节 Example 5.6 附近的规则。CSP-E11 实现单元传播和按布尔值分支的基础过程。

## 复核

运行 `python -X utf8 docs/content-research/checks/constraint-satisfaction.py`。Python 标准库实现定向修订、队列传播、回溯和 CNF 化简，并用直接穷举独立比对解。

- 推导与展示卡例题。穷举两个二值域上的 16 个二元关系，传播前后完整解均相同。展示卡四次删除为 `B:{2,4}`、`A:{1,4}`、`B:{1}`、`C:{3}`，穷举前后都只有 `(2,3,1)`。入门真值表只有 `(p,q)=(假,真)` 满足。
- CSP-E01。直接枚举得到 `(1,2,1)`、`(1,3,1)`、`(1,3,2)`、`(2,3,1)`、`(2,3,2)`。
- CSP-E02。A→B 删除 A 的 1，B→A 删除 B 的 4。剩余域为 `{2,4}` 和 `{1,3}`，三解为 `(2,1)`、`(4,1)`、`(4,3)`。
- CSP-E03。回溯各层尝试次数为 2、4、4，共 10。唯一解 `(1,2,2)`。
- CSP-E04。P=2 后两域为 `{1}`、空集，父域仍各为 `{1,2}`。P=1 后两域均为 `{2}`，恢复正确时找到 `(1,2,2)`。
- CSP-E05。真删除依次为 C 的 6、B 的 2、A 的 1 和 4、B 的 4、C 的 5。解为 `(2,3,4)`，四条初始弧的 24 种队列顺序都得到同样的域。
- CSP-E06。六条弧在根节点都不删值，八个完整候选均无效。先固定 X=红，再检查 Y→X、Z→X、Y→Z，实际在最后一条弧删空 Y。
- CSP-E07。X、Y 的邻居数 3、1，选 X。前向检查确认 X=1、X=2 分别删 3、4 个邻域值。
- CSP-E08。三策略的赋值尝试为 15、7、3，解都为 `(3,3,3)`。本实现另计传播阶段的二元支持比较 0、12、20 次。计数采用升序支撑搜索，根 AC-3 的初始队列为 X→Y、Y→X、Y→Z、Z→Y；每次域变小后按该顺序重入指向缩小域的弧，队列内去重。赋值时对已赋值邻居的普通约束检查不计入传播次数。
- CSP-E09。编码出 6 个布尔变量、14 条子句，其中 6 条禁配对。穷举 64 份布尔赋值，解码只得 `(1,3)`、`(2,2)`、`(3,1)`。
- CSP-E10。两组都按 p、q、r、s 顺序置真。保留末条时得到空子句，删掉末条时子句列表为空，穷举确认唯一模型四变量全真。
- CSP-E11。两次都先试 p 假再试 p 真。原公式返回三变量全真的唯一模型，新增子句后无解，均和八份布尔赋值的穷举一致。
- CSP-E12。6 个布尔变量和 12 条子句，根传播序列空。固定 X=红或 X=蓝，实际都推出空子句。完整穷举 64 份布尔赋值无模型。

## 待解决

- 页面来源均已实开，待维护者抽查。另于 2026-11-30（JST）打开 CMU 15-281 秋季 2023 日程及首轮约束讲义作为历史课程对照，打开 Poole、Mackworth §4.1 比对用词。正文精确出处采用上列 7 条。[CMU 日程](https://www.cs.cmu.edu/~15281-f23/) [CMU 15-281 历史讲义](https://www.cs.cmu.edu/~15281-f23/lectures/15281_Fa23_Lecture_5_CSPs_inked.pdf) [教材变量与约束](https://artint.info/3e/html/ArtInt3e.Ch4.S1.html)
- 图谱未见须报告的关系疑点。必要前置为搜索与启发式、数理逻辑基础，页面没有直接后续。自动规划与知识表示仅用于解释同群分工，实践限合成排程、配对、着色和布尔公式。
