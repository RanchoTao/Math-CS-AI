# 可信人工智能

核验日期为 2026-12-01（JST）。

## 成熟实现

- NIST AI RMF 1.0 以使用条件、信任特性与持续风险管理来组织证据。核对 §3.1、§5.3、Table 3 MEASURE 2.1–2.13、MEASURE 3.1，以及 Table 4 MANAGE 4.1–4.3。本站门槛为合成实验设定。[NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)
- Model Cards 说明用途和条件，按相关组及交集报告指标。核对 §4 Model Card Sections、Figure 1 与 §4.7 Quantitative Analyses。[Model Cards 原文](https://arxiv.org/pdf/1810.03993)
- Hardt、Price、Srebro 对真实二元标签分层，比较一层与两层约束。核对 §2 Definition 2.1 和 §2.1 Definition 2.2。[Equality of Opportunity 原文](https://arxiv.org/pdf/1610.02413)
- Chouldechova 比较分数校准、固定阈值处的预测平等和错误率平衡。核对 Definition 2 及 §2.3 Eq. (2.6)。页面使用零件检查的合成例重新推导。[Fair prediction 原文](https://arxiv.org/pdf/1703.00056)

共同核心是将指标约束到使用条件、标签和群组信息。NIST 覆盖全生命周期及证据交接，模型卡提供透明文档，Hardt 等定义两种条件率约束，Chouldechova 计算基率不同时的固有权衡。各用途、门槛、切片和时间序列均为本站示意数据。

待核验条目为空。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/trustworthy-ai.py` 使用标准库。主例得到 PPV 3/4 与 1/2；TA-E01 得 3/4、1/4、9/11、3/4；TA-E02 总体由 87/100 至 9/10 而等组值降至 61/90；TA-E03 两条件率 4/5、1/5；TA-E04 在零 FPR 时 PPV 为 1；TA-E05 校准误差 1/8；TA-E06 标准误约 0.1789、0.04；TA-E07 变化 1/5；TA-E08 为 3/4、5/6、5/8；TA-E09 记录未过和未知；TA-E10 发布 1 行；TA-E11 为 7/10、6/7、13/15；TA-E12 在第 3 窗触发。
