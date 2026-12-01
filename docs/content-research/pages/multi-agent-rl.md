# 多智能体强化学习

核验日期为 2026-12-01（JST）。

## 成熟实现

- Lowe 等用局部策略与集中评价器学习不同奖励的多方系统。核对 §3 的 Markov Games、DQN 非平稳性、§4.1 和 Figure 1、§4.3 的策略组。[集中评价原文](https://arxiv.org/pdf/1706.02275)
- Foerster 等用只边缘化自身动作的反事实基线。核对 Counterfactual Multi-Agent Policy Gradients 一节的式 (4)、随后基线贡献为零的段落及 Figure 1c。[COMA 原文](https://arxiv.org/pdf/1705.08926)
- Rashid 等在团队共享回报下进行非负单调混合。核对 §3.4、§4 式 (4)–(6)、Figure 2 与 §4.1 的表达限制。[QMIX 原文](https://proceedings.mlr.press/v80/rashid18a/rashid18a.pdf)
- Lanctot 等用分开训练的搭档交叉配对，比较回报的对角项和非对角项，并累计各方最优回应增益。核对 Figure 3 附近的 JPC 定义和 §4.2 的 NashConv。[博弈论评测原文](https://arxiv.org/pdf/1711.00832)

共同核心是声明各方观察、奖励和可用训练信息，再检验联合决策。Lowe 等支持分方评价，COMA 强调合作信用，QMIX 依靠单调性得到可分散贪心，Lanctot 等强调与新组合协作及最佳回应。示例使用抽象工位和收益表。

## 待核验

Littman 旧 PDF 候选一次重定向后工具拒绝访问，另一次返回 404，未作为证据。博弈和最优回应分别由实际核验的 Lowe、Lanctot 原文支撑。[不可访问的候选](https://www.cs.rutgers.edu/~mlittman/papers/ml94-final.pdf)

未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/multi-agent-rl.py` 用标准库精确分数和有限枚举打印并断言主例和 MAR-E01–E12。主例基线 3、优势 (−1,3)；E01 24 和 9；E02 转移概率增 1/2；E03 17/4；E04 最大 5；E05 最大 9；E06 顺序差 +1、−1；E07 基线 3/4；E08 两种梯度均 3/4；E09 两个纯均衡及组合增益 4；E10 NashConv 1/2 与 0；E11 对角 17/20、非对角 7/20；E12 增量 1/5。
