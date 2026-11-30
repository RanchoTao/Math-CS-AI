# 基于模型的强化学习（model-based-rl）

- 阶段与范围。L5，决策、控制与具身智能。用强化学习和动力系统的先修，研究从真实数据估计模型、规划与验证误差。
- 五套一手实现。Berkeley CS 185/285 把动力学拟合、计划和分布偏移串成一课；Sutton 的 Dyna 原论文交错使用真实与假想经验；Kearns、Singh 用模拟引理约束固定策略的模型评估；Chua 等通过概率集成和滚动规划处理未知动力学；Janner 等用从真实状态分支的短模型轨迹支持策略优化。共同核心是把模型作为计算工具，同时核对其误差、覆盖和策略的真实回报。
- 主要差异。Dyna 重复低成本价值更新，PETS 以集成预测做滚动控制，MBPO 用模型产生额外训练经验。价值界采用页内明确的有限状态和总变差条件，与 Kearns、Singh 文中对应引理的常数和假设分别处理。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MB-B · Berkeley CS 185/285 Section 8](https://rail.eecs.berkeley.edu/deeprlcourse/static/sections/section-8.pdf) | 2026-11-30 | Algorithm 1–2、模型错误段落、§1.2 和 §2 Planning、Algorithm 5 Dyna |
| [MB-D · Richard Sutton, Integrated Modeling and Control](https://papers.nips.cc/paper_files/paper/1990/file/d9fc5b73a8d78fad3d6dffe419384e70-Paper.pdf) | 2026-11-30 | Figure 1，§4 Dyna-Q: Dyna by Q-learning 的模型与更新 |
| [MB-K · Kearns、Singh, Near-Optimal Reinforcement Learning in Polynomial Time](https://www.cis.upenn.edu/~mkearns/papers/KearnsSinghE3.pdf) | 2026-11-30 | §5.2 Lemma 4 Simulation Lemma 和模型条件 |
| [MB-P · Chua 等，PETS](https://arxiv.org/pdf/1805.12114) | 2026-11-30 | Figure 1、§4 的两类不确定性、Algorithm 1 MPC |
| [MB-J · Janner 等，MBPO](https://arxiv.org/pdf/1906.08253) | 2026-11-30 | 短分支展开、Algorithm 2 与真实状态缓冲区 |
| [MBPO NeurIPS 论文候选地址](https://proceedings.neurips.cc/paper/2019/file/5faf461eff3099671ad63c6f3f094f7f-Paper.pdf) | 2026-11-30 | 首次打开见题名与摘要，进一步定位请求超时，正文使用核验过的作者 arXiv 版本 |

## 待核验

- David Silver 第 8 讲的候选 PDF 返回 404。Sutton 教材作者端返回网关错误，Stanford 托管地址超时。PETS 的 NeurIPS 候选正文地址也超时。正文所用 Dyna 原始论文、Berkeley 讲义及 PETS 作者 arXiv 文本均已打开。 [Silver 候选](https://www.davidsilver.uk/wp-content/uploads/2020/03/dyna.pdf) · [教材作者端](https://www.incompleteideas.net/book/RLbook2020.pdf) · [Stanford 候选](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf) · [PETS NeurIPS 候选](https://proceedings.neurips.cc/paper_files/paper/2018/file/3de568f8597b94bda53149c7d7f5958c-Paper.pdf)

## 复核

在仓库根目录运行 `python docs/content-research/checks/model-based-rl.py`。使用标准库有理数，独立解 Bellman 线性方程，枚举滚动规划、验证同步备份及条件模型的误差。例题的实验数据是自拟模型。

| 项目 | 结果 |
| --- | --- |
| 主例 | 真实价值 5/2、模型 10/3；差 5/6，上界 5 |
| MB-E01–E04 | 频率与加一平滑；动作值 37/10、9/2；真实、模拟更新到 5/4、13/8；一步与两步规划选不同动作 |
| MB-E05–E08 | 重规划从 −1 得零代价，旧计划下一步代价 4；误差 1/10、3/10、7/10、3/2；错选真实损失 14/25；总变差 1/4，值差 9/10 |
| MB-E09–E12 | 集成方差 14/9、2/9；四步轨迹平均绝对误差 13/40、1/5；真实步成本比 1/2、墙钟比 3/2；同步值迭代由 (2,5) 达 (5/2,5) |

## 图谱关系

本轮未发现须报告的疑似错误。世界模型是直接后续，模型预测控制是同群专题，文中只在所需的滚动重规划例子中引用。
