# 在线学习（online-learning）

- 阶段与范围。L5，学习理论与概率推断。根据统计学习理论和在线算法前置，讲全信息专家、凸决策与两类多臂反馈。
- 共同核心。Cesa-Bianchi 与 Lugosi 刻画逐轮预测，Arora 等用指数势分析专家混合，Hazan 用固定对照统一在线凸优化，Auer 等两篇论文分别建模对抗收益和固定随机收益。它们均区分当前可用反馈和事后比较量。
- 主要差异。Hedge 写完整损失向量，Exp3 只观察抽到的分量并按采样概率估计。随机模型下的 UCB1 用适用于固定均值的置信项，全信息的投影梯度依赖可得到次梯度和凸几何。页面的损失版多臂算例单独设置了步长，未重现原论文收益版的全部参数。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [OL-H · Introduction to Online Convex Optimization](https://arxiv.org/pdf/1909.05207) | 2026-11-30 | §1.1 式 (1.1)、§3.1 Algorithm 8 和 Theorem 3.1、FTL 例、§10.1 |
| [OL-W · The Multiplicative Weights Update Method](https://theoryofcomputing.org/articles/v008a006/v008a006.pdf) | 2026-11-30 | §2.1 及 Theorem 2.3，核对 Hedge 更新与势函数证明；本页的系数来自针对 [0,1] 的独立推导 |
| [OL-C · Prediction, Learning, and Games 正文节选](https://assets.cambridge.org/97805218/41085/excerpt/9780521841085_excerpt.pdf) | 2026-11-30 | 第 2 章开头的预测时序与专家基准 |
| [OL-E · The Nonstochastic Multiarmed Bandit Problem](https://homepages.math.uic.edu/~lreyzin/papers/auer02.pdf) | 2026-11-30 | §3 Upper bounds on the weak regret、Figure 1、Theorem 3.1 |
| [OL-U · Finite-time Analysis of the Multiarmed Bandit Problem](https://people.eecs.berkeley.edu/~russell/classes/cs294/s11/readings/Auer%2Bal:2002.pdf) | 2026-11-30 | §1 的 regret、§2 Main results 的 Figure 1、Theorem 1 |

## 待核验

- Schapire 主页的候选副本本轮打不开，正文使用已读的 UIC 教师镜像。 [候选 PDF](https://www.cs.princeton.edu/~schapire/papers/AuerCeFrSc01.pdf)

## 复核

在根目录运行 `python docs/content-research/checks/online-learning.py`。用有理数逐轮复算两种专家序列、投影和部分反馈的期望及波动，使用独立稳定浮点权重实现核对主例，并验算步长和置信指数。

| 项目 | 结果 |
| --- | --- |
| 主例 | 四轮损失 1/2、2/3、1/2、2/3，总损失 7/3，固定遗憾 1/3 |
| OL-E01–E04 | 均匀策略总损失 5/3、固定遗憾 2/3；FTL 八轮遗憾 4；Hedge 上界约 23.5482；权重比 7/8 |
| OL-E05–E09 | 稳定实现与分数相符；投影遗憾 5/2；固定步投影界 30；逆概率方差 3 和 1/12；探索混合新概率 (11/14,3/14) |
| OL-E10–E12 | UCB1 索引约 1.774、1.212；模拟间隙和 1.7；切换例的固定遗憾 15/34，分段差 151/34 |

## 图谱关系

必要前置的统计学习理论与在线算法已核对。无直接后续，强化学习作为边界。本轮未发现须报告的疑似错误。
