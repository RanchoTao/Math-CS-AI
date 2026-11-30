# 鲁棒机器学习（robustness）

- 阶段与范围。L5，安全、可信与 AI for Science。处理部署组变化、单输入保证、鲁棒风险、学习算法稳定性和合成压力测试。
- 共同核心。WILDS、Sagawa 等与 Madry 等先明确变化模型和评价风险，再按其适用范围测量或优化。Cohen 等为平滑分类器给可认证证据，Hendrycks 与 Dietterich 在独立协议下考查预设自然损坏。
- 主要差异。子群偏移改变组权重，范数球改变单输入，一致稳定性改变训练样本。三类结论约束不同量。真实域基准、合成压力测试与可证下界均要明确样本量、输入范围及置信假设。本页验证仅使用数学模型和合成数据。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [RB-W · WILDS](https://proceedings.mlr.press/v139/koh21a/koh21a.pdf) | 2026-11-30 | Figure 1 与 §3 Problem settings 的域泛化、子群混合和支持 |
| [RB-G · Distributionally Robust Neural Networks for Group Shifts](https://arxiv.org/pdf/1911.08731) | 2026-11-30 | §2 Setup 式 (1)–(4)，及 §3 的训练与测试最坏组差异 |
| [RB-M · Towards Deep Learning Models Resistant to Adversarial Attacks](https://arxiv.org/pdf/1706.06083) | 2026-11-30 | §2 式 (2.1)，输入不确定集下的期望最大损失目标 |
| [RB-C · Certified Adversarial Robustness via Randomized Smoothing](https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf) | 2026-11-30 | §3.1 Theorem 1 二类情形，§3.2.2 的分类概率界和认证 |
| [RB-B · Stability and Generalization](https://jmlr.csail.mit.edu/papers/volume2/bousquet02a/bousquet02a.pdf) | 2026-11-30 | Definition 6 式 (7) 与其后的替换样本不等式 |
| [RB-H · Benchmarking Neural Network Robustness to Common Corruptions and Perturbations](https://arxiv.org/pdf/1903.12261) | 2026-11-30 | §3 的损坏严重度、Corruption Error 与归约，§5.1 Table 1 的干净/损坏指标 |

## 待核验

- 无。所列一手来源均读到对应正文。页内数值、阈值和小型算例由本项目设置。

## 复核

运行 `python docs/content-research/checks/robustness.py`。脚本枚举合成线性盒角点和抽样支持，按有理数计算分组风险、预处理缩放、凸组合及区间传播。正态分位数和二项零失败上界用标准库复算，并打印主例和全部 12 道题。

| 项目 | 结果 |
| --- | --- |
| 主例 | L∞ 最坏裕量 1/2，临界 2/3；L² 临界 2/√5 |
| RB-E01–E04 | 训练与部署 0.16、0.28；重加权得到 7/20；原坐标临界 12/55；充分 L∞ 半径 3/8 |
| RB-E05–E08 | 干净、认证、固定测试准确率 4/5、2/5、3/5；最坏组混合 4/11；鲁棒 hinge 为 4/5；平滑半径 0.4 或约 0.336648 |
| RB-E09–E12 | 损失稳定界 1/6；损坏平均 74%、最弱 55%；零失败上界约 0.139108、0.029513；区间外包和真范围分别为 [−0.8,1.2] 和 {0.2} |

## 图谱关系

必要前置为机器学习与最优化，直接后续为对抗机器学习和可信人工智能。本轮未发现须报告的疑似错误。
