# 不确定性量化（uncertainty-quantification）

- 阶段与范围。L5，学习理论与概率推断。讨论预测方差、分类校准、概率评分、预测区间与分布偏移。
- 共同核心。四份实现把点预测和可量化的置信或覆盖分开，并要求对拟合以外的数据评估预测。页内用自拟分数、标签和域来练习。
- 主要差异。Kendall 与 Gal 用后验预测分离噪声与模型贡献，Guo 等用验证集选择温度及检验可靠性，Angelopoulos 与 Bates 给出独立校准的覆盖论证，Ovadia 等按偏移和域外情况测试指标。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [UQ-K · Kendall 与 Gal，NeurIPS 原稿](https://proceedings.neurips.cc/paper_files/paper/2017/file/2650d6089a6d640c5e85b2b88265dc2b-Paper.pdf) | 2026-11-30 | §2.1 预测方差，§2.2 异方差，§3.1 联合回归 |
| [UQ-G · Guo 等，PMLR 原稿](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf) | 2026-11-30 | §2 可靠性图与 ECE 式 (3)，Temperature scaling 段和式 (9) |
| [UQ-A · Angelopoulos 与 Bates 作者讲义](https://people.eecs.berkeley.edu/~angelopoulos/publications/downloads/gentle_intro_conformal_dfuq.pdf) | 2026-11-30 | Theorem 1 前的校准过程，Theorem 1，§2.3.2 不确定性尺度，§3.1 和 §3.2，§4.5，Appendix D 的秩与无穷阈值 |
| [UQ-O · Ovadia 等，NeurIPS 原稿](https://proceedings.neurips.cc/paper_files/paper/2019/file/8558cb408c1d76621371888657d2eb1d-Paper.pdf) | 2026-11-30 | §3 的 NLL、Brier 和域外定义，§4 实验计划，§5 偏移实验要点 |

## 待核验

无。页面使用上表已核对正文位置的来源。

## 复核

运行 `python docs/content-research/checks/uncertainty-quantification.py`。以分数算术复核后验加权、分箱、留出秩和覆盖，使用稳定 softmax 计算对数损失。主例和 12 题均有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | q=3，区间 [7,13]，枚举八个测试秩得到覆盖 6/8 |
| UQ-E01–E04 | 总方差为 6 和 10；ECE 0.15 而总体校准差为 0；NLL 约 0.366985，两个 Brier 口径为 0.1 与 0.2 |
| UQ-E05–E08 | 温度给出 0.9 与 0.75；验证 NLL 约 0.654667 与 0.562335；秩阈值 0.4；小样本和并列分别得到无穷阈值和 1 |
| UQ-E09–E12 | 组覆盖 7/8、1/2，总体 4/5；尺度区间宽 2、8；留用率和留用错误率都是 1/2；偏移覆盖减少 0.2，平均宽度增加 0.5 |

## 图谱关系

必要前置为 Bayesian 推断与数理统计，暂无直接后续。本轮未发现须报告的疑似错误。
