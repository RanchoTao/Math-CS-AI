# 持续学习（continual-learning）

- 范围。L6，世界模型、智能体与数字生命。增量信息协议、遗忘与迁移、参数保持、有限样本回放、测试时适应。
- 共同核心。顺序变化时，必须固定能见到的任务与数据，量化旧能力、新能力和所用资源；训练目标与测试指标分开。
- 主要差异。van de Ven 与 Tolias 区分三种评估场景。Kirkpatrick 等限制旧参数漂移。Lopez-Paz 与 Ranzato 用记忆约束更新并给迁移指标。Rebuffi 等使用配额和类别原型。Wang 等考察推理期间的无标签适应。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [CL-S · Three Scenarios for Continual Learning](https://arxiv.org/pdf/1904.07734) | 2026-12-01 | Table 1 的三种设置，§2.1 与 Table 2 的测试权限 |
| [CL-E · Overcoming Catastrophic Forgetting in Neural Networks](https://arxiv.org/pdf/1612.00796) | 2026-12-01 | 式 (3) 锚点、Fisher 和 λ，§2.1 的顺序学习 |
| [CL-G · Gradient Episodic Memory for Continual Learning](https://arxiv.org/pdf/1706.08840) | 2026-12-01 | 式 (2)–(4) 的迁移矩阵指标，式 (6)–(8) 的记忆损失和梯度投影 |
| [CL-I · iCaRL](https://arxiv.org/pdf/1611.07725) | 2026-12-01 | §2.2 代表样本的均值原型，§2.4 总预算和缩减列表 |
| [CL-T · Tent](https://arxiv.org/pdf/2006.10726) | 2026-12-01 | §2 与 Table 1 的数据权限，§3.1–3.2 的测试熵和可更新参数 |

## 待核验

无。所引用条目已在正文对应位置逐一核对。

## 复核

运行 `python docs/content-research/checks/continual-learning.py`。用有理数、离散枚举和自然对数复算合成例子。脚本输出主例及每题结果。

| 项目 | 结果 |
| --- | --- |
| 主例 | 保持项令参数为 1，旧新测试损失 (1/2,2)；无保持为参数 3、损失 (9/2,0) |
| CL-E01–E04 | 三种场景；ACC 0.80、BWT −0.15、FWT 0.075；历史遗忘 0.20、相对变化 −0.10；最优 (5/3,3) |
| CL-E05–E08 | Fisher 14/3、惩罚 7/6；两种测试损失 9/2、1/2；新配额 2、空余 4；距离 4、2 选 B |
| CL-E09–E12 | 投影到 (0,2)，一阶内积为零；熵降而真值损失升；容量 8 和 5；严格到达时评估正确 2/4 |

## 图谱关系

必要前置是机器学习和表示学习，直接后续是智能体记忆系统与开放式学习。本轮未发现须报告的疑似错误。
