# AI 评测审核记录

图谱节点 `ai-evaluation` 为 L3 练习节点，页面为 v2 草稿。以机器学习实验设计交付的比较协议、固定预测与保留样本为起点。

## 来源

每条地址均在 2026-11-30（JST）打开，核对以下正文位置。随后直接 HTTPS GET 均返回 200 和非空正文。

- [EV1] Purdue CS57800，Spring 2026，Bruno Ribeiro 的 `Evaluation: Supervised Learning`。核对 `Measuring Generalization Error in Classification Tasks`、`Measuring generalization error for two classes` 与 `Two classes: (AUC) Area under the ROC curve`。<https://www.cs.purdue.edu/homes/ribeirob/courses/Spring2026/lectures/01intro/Introduction.html>
- [EV2] MIT Introduction to Data-Centric AI，`Class Imbalance, Outliers, and Distribution Shift`。核对 `Evaluation metrics` 的类别比例与代价，以及 `Distribution shift`、`Types of distribution shift` 的总体变化与边缘、条件分布的区分。<https://dcai.csail.mit.edu/2024/imbalance-outliers-shift/>
- [EV3] CMU Machine Learning in Production，Sherry Wu 与 Christian Kaestner 的 `Model Testing beyond Accuracy`。核对 `Identify Important Inputs`、`Access to Important Inputs: Partitioning`、`Strategies for identifying capabilities`。原稿元数据为 Fall 2024，现由课程的 s2025 仓库提供。<https://raw.githubusercontent.com/mlip-cmu/s2025/main/lectures/07_modeltesting/modelquality2.md>
- [EV4] Google Machine Learning Crash Course，`Accuracy, recall, precision, and related metrics`。核对 `Accuracy`、`Recall`、`False positive rate`、`Precision`、`What does NaN mean in the metrics?`、`Choice of metric and tradeoffs` 与 `F1 score`。<https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall>
- [EV5] Koh 等，WILDS，ICML 2021。核对 Figure 1 和 §3 `Problem settings` 的域混合权重、未见域、子群偏移及最差组目标，另读 §5 的 `Fixed-train` 与其他 ID 对照设计。<https://proceedings.mlr.press/v139/koh21a/koh21a.pdf>
- [EV6] Ribeiro 等，ACL 2020，`Beyond Accuracy: Behavioral Testing of NLP Models with CheckList`。核对 §2.2 `Test Types` 的三类行为测试和 Figure 1 的对照。<https://aclanthology.org/2020.acl-main.442.pdf>
- [EV7] Stanford CRFM，`HELM Instruct`。核对 §2 `Methodology` 的 `Evaluation criteria`、Table 3 与 `Human & LM evaluators` 的多维量规与重复标注。页面仅采用量规设计作为参考。<https://crfm.stanford.edu/2024/02/18/helm-instruct.html>
- [EV8] scikit-learn，`Probability calibration`。核对 §1.16 的频率含义与布里尔损失的局限、§1.16.1 `Calibration curves` 的分箱与分母。<https://scikit-learn.org/stable/modules/calibration.html>
- [EV9] scikit-learn，`brier_score_loss`。核对定义与 Notes 中的二分类缩放，本文用二分类单正类概率的均方误差。<https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html>
- [EV10] scikit-learn，`cohen_kappa_score`。核对统计量公式、实际和机会一致的含义。<https://scikit-learn.org/stable/modules/generated/sklearn.metrics.cohen_kappa_score.html>
- [EV11] Google Machine Learning Crash Course，`ROC and AUC`。核对 `Area under the curve (AUC)` 的正负样本排序解释、`Precision-recall curve` 及阈值选择。习题的并列半分同时用同分一并更新的 ROC 梯形核对。<https://developers.google.com/machine-learning/crash-course/classification/roc-and-auc>
- [EV12] SciPy，`scipy.stats.bootstrap`。核对页面开头第 1–2 步的有放回重抽、`paired` 参数的同索引机制。习题只演示经验重抽结果的组成。<https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html>

## 成熟实现比较

- Purdue CS57800 用监督分类和部署误差说明指标的目标，比较固定阈值的判定与跨阈值的 ROC，并指出仅把二值标签当作一列排序分数会丢掉信息。
- MIT DCAI 从不平衡数据、代价和分布变化拆出评测问题，把部署样本构成与独立评测结果联系起来。
- CMU MLiP 从具体需求和使用情境选评测切片，以输入分组与定向行为测试检验平均指标遗漏的失败。
- 三套教学实现都要求明确预测任务与数据，并用不同指标或切片解释总体判断。Purdue 提供二分类指标和阈值，MIT 给出类别比例和分布偏移，CMU 补足切片与行为。WILDS、CheckList、HELM Instruct 分别提供真实域评测、定向反例和多维量规的原始实例。

## 出处核对

| 部件 | 已核验的位置和采用方式 |
| --- | --- |
| 二分类质量 | [EV4] 的各指标定义、零分母及代价选取；[EV1] 的监督评测课程与 ROC 说明。零分母统一标未定义是本页明确的报告约定。 |
| 校准与排序 | [EV8] §1.16、§1.16.1 分别说明概率频率与分箱；[EV11] AUC 部分区分排序与决策阈值。[EV9] 核对平方误差采用二分类口径。 |
| 切片与分布外测试 | [EV3] `Access to Important Inputs: Partitioning` 界定按条件切片；[EV5] Figure 1、§3 与 §5 给出未见域和权重变动的对照。 |
| 量规和一致性 | [EV7] §2 的评审条件与表 3；[EV10] 的 κ 及机会一致定义。独立评审与留下分歧的可追溯流程由本页说明。 |
| 推导和例题 | [EV5] §3 的混合权重和最差组指标提供背景，原论文的混合设定使用固定域分布。本文另外允许观测组内率有差，独立证明误差分解，不归为论文原有结论。 |
| 四条误区 | 分别核对 [EV4] `Choice of metric and tradeoffs`、[EV8] §1.16 及 §1.16.1、[EV5] §3 `Subpopulation shift`、[EV6] §2.2 的不变性与最小能力。 |
| 配对与抽样 | [EV12] 算法步骤和 paired 参数支持成对重抽。本页以独立设备为单位，三台设备示例不据此宣布置信区间或显著性。 |

## 复核

从仓库根目录运行 `python docs/content-research/checks/ai-evaluation.py`。标准库 `Fraction` 精确复算所有分数，运行混淆、阈值、分箱、标签聚合和排序检查，并穷举配对重抽。全部断言通过。

| 部件 | 复核结果 |
| --- | --- |
| 推导与例题 | ID 组内错率 1/10、2/5，合计 13/100；OOD 组内错率 1/5、2/5，合计 3/10。两边最大率 2/5。用 OOD 权重与 ID 组内率得 1/4，构成差 12 个百分点，组内差 5 个百分点，合计 17 个百分点。 |
| EV-E01 | 正确率、精确率、召回率、FPR、F1 依次为 22/25、3/5、3/4、2/21、2/3。 |
| EV-E02 | 阈值 0.75 和 0.5 的混淆计数为 (1,1,2,2) 与 (2,2,1,1)，成本 7、5。精确率均 1/2，召回率 1/3、2/3。 |
| EV-E03 | 含正例的全负预测，精确率未定义，召回率和 F1 为 0；没有正例也没有正预测的组，三项均未定义。 |
| EV-E04 | 六个正负对有五胜、一并列。逐阈值折线和对照枚举均得到 AUC 11/12。 |
| EV-E05 | A 的分箱概率 3/4、1/4，B 的为 3/5、2/5，实际高／低箱频率均 1／0，两种布里尔损失 1/16 与 4/25。 |
| EV-E06 | 另一套权重算出中间率 11/50，组内差 9 个百分点，构成差 8 个百分点，合计 17 个百分点。 |
| EV-E07 | M 总体与最差组为 5/6、2/5，X 为 103/120、3/4。M 中 B 组错 12 条，占总错 3/5。A 组正确率从 23/25 到 22/25。 |
| EV-E08 | 总体失败率 3/10，漏信息、单位、待核频数 3、3、1，失败内比例 1/2、1/2、1/6，共 7 个标签，5 条有确定错误类型。 |
| EV-E09 | 两种版本准确率与成对保留率均 1/2，变化对为第 2、4 对；第 3 对两次均错。 |
| EV-E10 | ID 7/10，OOD 14/25，OOD 相对 ID 低 7/50，即 14 个百分点。 |
| EV-E11 | 两评分通过比例为 1/2、1/3，实际一致 5/6、机会一致 1/2、κ 为 2/3。分歧在第 2 项。 |
| EV-E12 | 实际配对差 (1/5,−1/5,3/5)，均值 1/5。27 次有序重抽中 23 正、4 负、无 0。 |
| 项目 | 可用 EV-E02、EV-E07 或 EV-E10 做报告输入。脚本核对错报、分组、分母；EV-E09 提供可单独运行的行为通过率核对。 |

## 待核验与图谱

- 页面无待核验条目。UW–Madison CS760 的候选 PDF 在网页检索器可读，但直接请求返回空响应，采用可直接读取的 Purdue 官方讲义。CMU 的 GitHub 展示地址直接取回时返回 503，登记的是已打开的同一课程讲义原文地址。
- 必要前置为机器学习实验设计、数理统计，直接后续为推理模型、模型监控、AI 安全。本文保留指标、诊断与预设偏移的层次，不展开专项能力排行榜、对抗安全测试或线上时序告警。未发现图谱关系疑点。
