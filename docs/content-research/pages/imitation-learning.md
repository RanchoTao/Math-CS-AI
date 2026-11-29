# 模仿学习｜imitation-learning

## 来源

下列课程、作者教材与原论文均于 2026-11-30（JST）实际打开。Berkeley、Carnegie Mellon 和 MIT 计作三套独立教学实现。原论文补充算法及上界的一手出处。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Berkeley CS 285 | [课程目录](https://berkeleydeeprlcourse.github.io/deeprlcourse/)、[ILB Lecture 2 Supervised Learning of Behaviors](https://berkeleydeeprlcourse.github.io/deeprlcourse/static/slides/lec-2.pdf)、[ILI Lecture 20 Inverse Reinforcement Learning](https://berkeleydeeprlcourse.github.io/deeprlcourse/static/slides/lec-20.pdf)。先讲动作的监督学习和分布漂移，再用独立讲次说明由示范反推奖励。 |
| Carnegie Mellon | [10-703 课程页](https://www.cs.cmu.edu/~rsalakhu/10703/)、[10-703 讲次表](https://www.cs.cmu.edu/~rsalakhu/10703/lectures.html)、[ILC 10-403 Imitation Learning with Behavior Cloning](https://cmudeeprl.github.io/403_website/assets/lectures/s21/s21_lec7_immitation_learning.pdf)、[ILR 10-703 逆强化学习讲义](https://www.cs.cmu.edu/~rsalakhu/10703/Lectures/Lecture_inverse_RL.pdf)。10-403 并列展示独立时刻错误及闭环误差累积；10-703 讲次表将行为克隆和 IRL 分为两讲，后者直接写出线性奖励的专家最优性约束。 |
| MIT 的课程教材 | [ILM 学习示范章](https://underactuated.csail.mit.edu/imitation.html)。第 21 章从状态或观测—动作轨迹进入反馈闭环，讨论分布差异和多种有效动作，再把逆强化学习列为专题。 |
| DAgger 原论文 | [ILD AISTATS 2011 正文](https://proceedings.mlr.press/v15/ross11a/ross11a.pdf)。定义策略产生的访问分布，以逐轮采集和专家标签建立算法，并把成本保证写为带条件的有限时长命题。 |

三套教学实现均从专家数据和动作策略进入，接着处理策略执行改变数据来源的现象。Berkeley 将动作模仿与奖励学习分别组织，CMU 把闭环误差和线性奖励条件写成可计算问题，MIT 更关注反馈与观测表达。正文选择共同的行为克隆、分布差异、专家补标、逆强化学习问题定义，模型架构只在划分边界时点到。

## 出处核对

- 专家示范的状态或观测—动作序列核对 [ILM] 第 21 章 Imitation Learning 开头。[ILB] Lecture 2 PDF 第 5 页 behavioral cloning 展示示范数据、监督学习和策略；负对数概率是本页给出的离散动作监督目标实例。[ILD] §2.1 式 (2) 给出专家分布上的通用代理损失。
- [ILD] §2 式 (1) 前定义了各时刻和全程平均的策略访问分布；§2.1 Theorem 2.1 写出 T²ε 上界。本页的逐时刻权重使用首次分歧耦合补出细节，[ILC] 的 Compounding Errors 幻灯片给出同类剩余步数求和，Distribution mismatch (distribution shift) 幻灯片区分两种访问分布。
- [ILD] §3 Algorithm 3.1 与其后关于混合采集的段落逐项核对执行策略、查询专家、汇总训练数据与保留验证结果。[ILC] 的 DAGGER (in simulation) 给出相同步骤。主例和 IL-E05–IL-E07、IL-E11 的卡片状态机、新标签、首步扰动和实验预算为本页编写。
- 奖励推断及多解核对 [ILR] 的 Problem Setup、Principle: Expert is optimal、Feature Based Reward Function 与 Challenges: Reward function is ambiguous。[ILI] Lecture 20 PDF 第 6 页 Inverse reinforcement learning 明示多个奖励可解释同一行为，第 30 页 Generalization via inverse RL 讨论条件变化与目标。IL-E08 的特征及权重均为本页编写。
- 多种有效动作与观测不足核对 [ILB] Lecture 2 的 Why might we fail to fit the expert? 以及 [ILM] 第 21 章 Dealing with suboptimal and multimodal demonstrations 与 Output/action decoders。IL-E09 直接展开本页合成样本的平方误差。IL-E10、IL-E12 为本页设计的评估反例。

## 复核

执行 python -X utf8 docs/content-research/checks/imitation-learning.py。脚本用标准库 Fraction 做精确分数运算，执行有限状态机并穷举测试分支，比较两种专家标签来源，同时逐题检查编号与三段格式。闭环成本上界的普遍结论由正文的首次分歧和并集上界推导。

| 项目 | 实跑结果 |
| --- | --- |
| 推导与主例 | 专家状态平均误差前后均 1/25。逐步加权上界为 1，补标前闭环成本恰为 1，补标后为 2/5。学习者访问状态上的误差从 1/5 降到 1/25，终点 Q 概率从 1/5 降到 0。 |
| IL-E01 | S 的 A 频率 1，N 的 A、Z 频率为 3/4、1/4，Q 无样本率。 |
| IL-E02 | 似然为 9/64 与 1/8，前者负对数损失更小。两模型按约定取最大概率动作都选 A。 |
| IL-E03 | ε̄=3/40，分步上界 1/2，粗界 6/5。 |
| IL-E04 | 专家状态误差 1/12，闭环成本 3/4 和 1/2，终点 Q 概率 1/4 和 0。 |
| IL-E05 | 两个行动前状态序列分别为 SQQQQ、SQNNN，动作和每步成本均检查，终点为 Q、N。 |
| IL-E06 | 新增一个 (S,A) 与四个 (Q,B)，总数 8，新策略等于模拟专家表。 |
| IL-E07 | 组合接管与扰动事件，训练、评估进入 Q 的概率分别为 2/25、1/5，比例 2/5。 |
| IL-E08 | 两组旧奖励分别为 (6,1)、(4,3)，都选 A；新奖励分别为 (3,1)、(2,3)，排序分歧。 |
| IL-E09 | 均值动作 0 的均方误差为 4 且失败，输出 2 的均方误差为 8 且成功。 |
| IL-E10 | 逐帧拆分准确率 6/6，整条 w 留出准确率 0/4，轨迹标识交集分别为 3 个与空集。 |
| IL-E11 | 两组各用五个新标签；相同 100 回合中累计成本分别为 100、40，终点失败次数为 20、0。 |
| IL-E12 | 两策略的动作错误率同为 1/5；总成本为 1、2，终点分别为 Q、N。 |

单页 JSON schema 无错误，拟登记摘要的 C01–C11 预检全通过。

## 待解决

- 正文没有待核验条目。Tavily 返回 432 后，改用直接打开上述课程和正文。CMU 从课程日程点击逆强化学习 PDF 一次超时，该 PDF 的同一 URL 已通过独立直接打开读到原文，日程也明确链接该正文。
- 未发现图谱关系疑点。机器学习的监督拟合与评估、强化学习的策略与回报支撑本页。图谱无直接后续，正文只说明与离线强化学习、具身智能等同群节点的内容边界。示范、策略执行和专家查询均为本页的有限合成环境。
