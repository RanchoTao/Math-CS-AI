# 世界模型

核验日期为 2026-12-01（JST）。

## 成熟实现

- Ha 与 Schmidhuber 以视觉编码、潜在循环模型和控制器展示由学习到的模拟转回环境。核对 §2.1 VAE、§2.2 MDN-RNN 和 §3.4 Car Racing Dreams。[World Models 原文](https://arxiv.org/pdf/1803.10122)
- PlaNet 用带确定与随机分量的 RSSM，并在每步作潜在空间规划。核对 §1 累积误差与分布外预测、§2 Planning algorithm、§3 和 Figure 2、Appendix B Algorithm 2、Figures 10–11。[PlaNet 原文](https://arxiv.org/pdf/1811.04551)
- Dreamer 从观测得到的潜状态开始，在学习出的转移、奖励和价值上优化策略。核对 §3 Learning Behaviors by Latent Imagination 与 Algorithm 1。[Dreamer 原文](https://arxiv.org/pdf/1912.01603)

共同核心包括动作条件预测、潜在表示和外部环境验证。World Models 将模拟用于控制器训练，PlaNet 在运行时对候选序列重规划，Dreamer 在模拟中学习可重复使用的行为。确定性误差界、合成棋盘和替代动作反例均为本站构造。替代动作解释限于已知模拟器或明确假设覆盖的场合。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/world-models.py` 使用标准库。主例两终点 11/16、17/16，误差 3/8；WM-E01 后验 3/5；WM-E02 覆盖 3/4；WM-E03 回报 4、7/2；WM-E04 最优点 0、风险 4；WM-E05 为 2/5、1、11/5；WM-E06 上界 7/16；WM-E07 KL 约 0.130812；WM-E08 后悔值 1；WM-E09 四动作序列为 0、1、3、4；WM-E10 未见输入预测不同；WM-E11 为 3、8/3；WM-E12 为 1/2、2、增加 3/2。
