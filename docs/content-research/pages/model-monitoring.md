# 模型监控审核记录

本页为 L4 标准 v2 草稿。所有流水线事件、流量和标签均为本项目构造，阈值仅用于练习。

## 来源

2026-11-30（东京）打开以下原文。三套独立实施材料为 Stanford CS 329S、Google Cloud 官方模型监控文档和 AWS Prescriptive Guidance 及实现文档。三套均把线上观测置于参考数据、当前数据和可采取的检查之间。Stanford 强调分布的条件方向、标签延迟和告警，Google 展示如何定义输入和输出相对参考窗的距离，AWS 展示采集点、质量指标和解释标注连接的协议。另用概率教材核对总变差口径。

- [MM-S] Chip Huyen 的 Stanford CS 329S 讲义。核对 Natural Labels and Feedback Loop、Types of Data Distribution Shifts、Monitoring and Observability、ML-Specific Metrics 的 Predictions、Accuracy-Related Metrics、Features，以及 Alerts 的条件、通知与应对说明。[教师讲义](https://huyenchip.com/2022/02/07/data-distribution-shifts-and-monitoring.html) · [官方课表](https://stanford-cs329s.github.io/syllabus.html)
- [MM-G] Google Cloud 官方 Model Monitoring 文档。核对 Monitoring objectives、Input feature and output inference drift、Model Monitoring v1 overview 与 Calculate drift。其列表包括 L∞ 与 Jensen–Shannon 等，正文用另外核验的总变差完成手算。[Google Cloud 官方文档](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview)
- [MM-A] AWS Prescriptive Guidance 的 Monitoring。核对边缘切片、错率类指标、日志采样阶段、输入/输出比较及缺测率。[AWS 实践指南](https://docs.aws.amazon.com/prescriptive-guidance/latest/ml-operations-planning/monitoring.html)
- [MM-J] SageMaker 的 Ground Truth 连接文档。核对每条记录的唯一键、eventId/inferenceId 匹配和标签收集日期与推理日期可不同，并在质量页核对基线步骤。文档标注原服务的新客户可用性变化。本页只使用数据连接原则和本地回放。[连接标签的官方文档](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-merge.html) · [质量监控说明](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality.html)
- [MM-T] Levin、Peres 与 Wilmer 的教材，华盛顿大学课程站 PDF。核对 §4.1 的定义式 (4.1) 与 Proposition 4.2 的半绝对差和 (4.2)。[教材原文](https://courses.cs.washington.edu/courses/cse525/25sp/MarkovChains-MixingTimes.pdf)

## 出处核对

- 定义分别对应参考窗及特征阈值 [MM-G]、条件漂移与预测监控 [MM-S]、键与反馈较晚 [MM-J]、总变差 [MM-T]、告警组成 [MM-S]。
- 主推导与主例用 [MM-A] 的切片实践为背景。两项分解与反事实加权公式由本项目推导，两站点数据为本项目构造。加权系数只用于描述变化，识别原因需额外数据。
- [MM-S] 用标签及时性与特征异常说明应检查代理指标。本页补充按截止时间过滤、重复键冲突、标签选择界、两窗阈值状态机及多指标实验数值，均为教学协议。

## 复核

运行 `python -X utf8 docs/content-research/checks/model-monitoring.py`。用标准库 Fraction 计算分组权重、分布距离、监督错率、告警阈值及独立假警报；用明确窗口的纯函数重放事件。

| 项目 | 已复核结果 |
| --- | --- |
| 推导 | 38,416 对两切片窗口的整体计数与加权平均相合。逐对检查两项之和等于总体改变。 |
| 主例 | 总错率 9/100→3/20、反事实重权率 3/20。构成项 +3/50、组内合计 0，单组变化 +1/20、−1/20。 |
| MM-E01 | 缺失率 1/50→7/50，差 3/25，TV=3/20。 |
| MM-E02 | TV=3/20，阈值和样本量均通过，触发输入信号。 |
| MM-E03 | 在输入与预测固定时，错率仍从 3/20 至 7/20。 |
| MM-E04 | T=4 的覆盖与已标错率 2/5、1/2；T=7 为 4/5、1/4。 |
| MM-E05 | 已标错率 3/20；穷举剩余错误条目数，整体错率区间为 [3/50,33/50]。 |
| MM-E06 | v2 覆盖 1/2、已标错率 0、全表覆盖 1/3，重复折叠一次，冲突单独报错。 |
| MM-E07 | 旧率、重权、当前为 14%、12%、17%，构成 −2 和组内 +5 个百分点。 |
| MM-E08 | 九窗事件依次为 (2触发,3待测,6恢复,8触发)，截止仍告警；另核严格等号边界不触发。 |
| MM-E09 | 参考 3/10、当前及重权参考均 2/5，残差 0。 |
| MM-E10 | 独立时至少一次误报概率 0.1820930624，并集上界 1/5，等额单项预算 1/400。 |
| MM-E11 | 最近秩 p95=100 ms、p99=1,000 ms，无标签时覆盖 0、质量字段为缺失。 |
| MM-E12 | 等额样本错率 1/5，按全量加权 9/50。 |
| 项目样例 | 缺失类型漂移值 (0,17/100,17/100)，满足连续两窗规则后在第 3 窗触发。 |

## 待解决

- 已采用的来源均打开核验。Levin 作者站 PDF 初次提取超时，标作未采用入口。以已读的华盛顿大学课程站教材正文核对相同定义。[作者站候选 PDF](https://pages.uoregon.edu/dlevin/MARKOV/markovmixing.pdf)
- 必要前置为 MLOps 和 AI 评测，直接后续无。未发现图谱关系疑点。
