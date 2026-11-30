# 深度学习泛化理论（generalization-theory）

- 范围。L6，学习理论与概率推断。拟合与总体风险、稳定性、隐式偏置、归一化间隔与双下降。
- 共同核心。解释泛化时要同时考察数据、优化选择和有效规模。零训练风险仍可能对应不同测试风险。
- 主要差异。Zhang 等用随机标签验证拟合能力；Hardt 等由邻接稳定性控制期望；Soudry 等证明特定可分分类的方向偏置；Bartlett 等把谱尺度和间隔引入界；Belkin 等观察插值区两侧的风险曲线。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [GG-Z · Zhang 等](https://arxiv.org/pdf/1611.03530) | 2026-12-01 | §2.1 Fitting Random Labels and Pixels 与 Figure 1a 所述实验 |
| [GG-H · Hardt、Recht、Singer](https://proceedings.mlr.press/v48/hardt16.pdf) | 2026-12-01 | 式 (2.1)–(2.2)，Definition 2.1，Theorem 2.2，§2.1 和 §3 的更新分析 |
| [GG-S · Soudry 等，JMLR](https://jmlr.org/papers/volume19/18-188/18-188.pdf) | 2026-12-01 | Theorem 3 证明概述，Theorem 5 的归一化方向和学习曲线说明 |
| [GG-M · Bartlett、Foster、Telgarsky，NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2017/file/b22b257ad0519d4500539da3c8bcf4dd-Paper.pdf) | 2026-12-01 | 式 (1.2)，Theorem 1.1，§2 间隔归一及分布 |
| [GG-D · Belkin 等](https://arxiv.org/pdf/1812.11118) | 2026-12-01 | Figure 1 的插值阈值、Figure 4 的神经网络结果 |

## 待核验

无。所有标为已核验的 URL 都打开到上表相应的位置。

## 复核

运行 `python docs/content-research/checks/generalization-theory.py`。用穷举、分数及有限梯度迭代重算页内各例。模型和数值均自拟。

| 项目 | 结果 |
| --- | --- |
| 主例 | 16 样本组，期望差 1/8，单替换稳定性 1/4 |
| GG-E01–E04 | 留出差 1/5；随机测试准确率 1/3；替换损失差 1/4；两步期望偏差 7/80 |
| GG-E05–E08 | 两插值解的范数平方 9/5、34/5；正齐次缩放保持乘积 6；尺度化间隔 1/2 |
| GG-E09–E12 | 阈值在 8、峰后降 0.24；低间隔率 1/2 与 3/4；配对平均进步 1/75；域移风险差 1/2 |

## 图谱关系

必要前置为统计学习理论与深度学习，暂无直接后续。本轮未发现须报告的疑似错误。
