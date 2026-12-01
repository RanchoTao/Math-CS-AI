# 偏好优化

核验日期为 2026-12-01（JST）。

## 成熟实现

- InstructGPT 分开收集示范和回答排序，按同查询的奖励差拟合显式奖励，并以当前策略生成的回答开展 PPO 更新。核对 §3.5 Reward modeling 的 Eq. (1)、Reinforcement learning 的 Eq. (2) 及 §3.6 中事实性的独立评测。[InstructGPT 原文](https://arxiv.org/pdf/2203.02155)
- DPO 从参考策略的 KL 目标解出指数倾斜，再消去同提示的配分函数以训练隐式奖励。核对 §3 Eqs. (1)、(3)，§4 Eqs. (4)–(7)、What does the DPO update do? 和 DPO outline。[DPO 原文](https://arxiv.org/pdf/2305.18290)
- ΨPO 从比较概率定义正则目标，分析经验比较同向时的过拟合。其恒等映射的 IPO 有平方误差表述。核对 §4.2、§5 Eq. (8)、§5.1 Eqs. (9)–(13)。[ΨPO 原文](https://arxiv.org/pdf/2310.12036)

三篇共同采用同提示偏好信号与固定参考正则。InstructGPT 单独建模奖励并基于采样反馈更新策略。DPO 将 Bradley–Terry 对数似然直接写成相对策略概率。IPO 用恒等映射解释另一种训练目标。目录数据、置信度与长度对照为本站构造。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/preference-optimization.py` 使用标准库。主例 q=(3/4,1/4)，损失 0.287682；PO-E01 枚举 6 对；PO-E02 共同平移前后均为 5/7；PO-E03 最优值 ln(7/4)；PO-E04 目标为负无穷；PO-E05 损失 ln 4；PO-E06 中心差分约 −0.5 并通过 ±1000 的稳定性检查；PO-E07 损失 ln(5/4)；PO-E08 120 份生成和 240 次读取；PO-E09 驻点 ln(7/3) 且全胜损失随 logit 递减；PO-E10 13/20、7/20、3/5；PO-E11 2/3 与 11/20；PO-E12 3/4 与 3/10。
