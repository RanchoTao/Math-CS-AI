# 机器学习实验设计审核记录

图谱节点 `ml-experiment-design` 为 L2 练习节点，页面为 v2 草稿。《AI 评测》是直接后续，本文使用固定的基本评分函数练习实验协议。

## 来源

以下七条地址均在 2026-11-30（JST）打开并核对所列位置，直接 HTTPS GET 均返回 200。

- [XD1] Cornell CS578《Experimental Design》。核对页首 A1、A2、B 的用途，`EXAMPLE 1` 中先在验证集为各候选选择设置再对照，以及 `EXAMPLE 2` 的 B2 独立测试要求。<https://www.cs.cornell.edu/courses/cs578/2006fa/design.html>
- [XD2] University of Toronto CSC311《Supervised Learning》。核对 §6.3 `Training, Validation and Test Sets` 的流程与 Figure 7，以及 §7 `Data Splitting and Data Leakage` 中同树、同用户重复和未来预测的讨论。<https://www.teach.cs.toronto.edu/~csc311notes/supervised_learning/supervised.html>
- [XD3] Stanford CS221《Machine learning: best practices》。核对 `Hyperparameters`、`Validation set` 的 K-fold 段、`Model development strategy`，以及 `Tips` 中的 `Start simple`、`Log everything`、`Report your results`。<https://stanford-cs221.github.io/autumn2023-extra/modules/machine-learning/best-practices-6pp.pdf>
- [XD4] Stanford CS231n 2021 项目指南。核对 `Project Proposal` 的预先设定数据与评价方案，以及 `Final Report` 的 `Experiments` 对候选对照、组件消融和实验结果记录的说明。未采用课程的评分规则。<https://cs231n.stanford.edu/2021/project.html>
- [XD5] scikit-learn《Common pitfalls and recommended practices》。核对 §12.2 `Data leakage`、§12.2.1 `How to avoid data leakage` 的拟合边界和管道，以及 §12.3.3.1 `Getting reproducible results across multiple executions` 的随机源记录。<https://scikit-learn.org/stable/common_pitfalls.html>
- [XD6] Cawley 与 Talbot，JMLR 11（2010），《On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation》。核对 §4.1 的有限样本估计与选择波动，以及 §6 的选择偏差和隔离。<https://jmlr.org/papers/volume11/cawley10a/cawley10a.pdf>
- [XD7] NeurIPS 官方 `Paper Checklist`。核对第 4 项 `Experimental Result Reproducibility`、第 5 项的复跑命令和环境、第 6 项的数据划分与超参数、第 7 项的误差条类型和变异来源、第 8 项的实验计算资源。<https://neurips.cc/public/guides/PaperChecklist>

## 成熟实现比较

- Cornell CS578 用算法对照和调参情境讲实验设计，特别说明在测试集观察到的结果改变了下一轮设定时，怎样保留新的独立数据。
- Toronto CSC311 从监督学习流程进入实验实践，指出什么时候随机分行合理，什么时候同对象或未来信息会破坏部署问题对应的划分。
- Stanford CS221 从超参数与验证集出发，到简单基线、运行日志和多次随机重复；同校 CS231n 项目另提供基线比较与消融报告的教学实现。
- 三个独立课程的共同核心是训练用于拟合、验证用于选择、保留数据用于最后评估。Cornell 更强调选择与比较的时序，Toronto 更强调数据依赖结构，Stanford 把对照与重复运行放进开发过程。scikit-learn 补足折内预处理与随机性控制，论文与官方清单分别补足选择偏差和报告口径。

## 出处核对

| 部件 | 已核验的位置和采用方式 |
| --- | --- |
| 训练、验证与保留测试 | [XD1] 页首及 EXAMPLE 1–2 区分训练、选择、最终比较，允许按原计划对照多方法；新选择使用原保留结果后要换新测试。与 [XD2] §6.3 互证。 |
| 信息泄漏 | [XD5] §12.2–12.2.1 说明不应在测试数据上拟合预处理；[XD2] §7 说明重复对象和时间带来的分割错误。标签延迟日期例是原创。 |
| 基线 | [XD3] Tips 的 Start simple 建议先建简单基线，[XD1] EXAMPLE 1 要为所有方法在验证集确定配置。本页把共用样本、指标和预先声明的预算作为控制条件。 |
| 消融 | [XD4] Final Report 的 Experiments 指明检验组件的贡献。四格实验及条件边际差值是本页编写。 |
| 推导 | [XD6] §4.1 与 §6 解释估计波动与模型选择引起的偏差。独立二值的 3/4、1/2 推导与三候选扩展均为原创。 |
| 例题 | [XD1] EXAMPLE 1 的验证选择、最终测试流程；[XD2] §6.3 Figure 7 可互证。阈值、标签、基线规则与结果为原创。 |
| 误区 | [XD1] EXAMPLE 2 提供测试后再改设置的反例；[XD5] §12.2.1 支撑训练拟合与独立变换；[XD4] 的 Experiments 支撑比较组件；[XD3] Tips 与 [XD7] 第 6–7 项区分种子、协议和误差条的作用。 |
| 复跑和聚合 | [XD3] Tips、[XD5] §12.3.3.1、[XD7] 第 4–8 项用于定位记录要求。按批／按样本聚合的算例与缺失记录检查均为原创。 |

## 复核

从仓库根目录运行 `python docs/content-research/checks/ml-experiment-design.py`。脚本使用 Python 标准库，用整数组合穷举和 `Fraction` 核对分数、期望及样本数量，并执行阈值、分组、标签时间、预处理与运行记录检查。全部断言通过。

| 部件 | 独立复核结果 |
| --- | --- |
| 推导 | 枚举两候选各自的选择观测与新观测。重用得分的期望 3/4、独立保留观测期望 1/2，差 1/4。 |
| 例题 | 训练多数类平手取 0。验证预测 (0,1,1,1)、(0,0,1,1)，正确率各 1、3/4，冻结阈值 3。最终保留样本两方案正确率 1/2、3/4，差 −1/4。 |
| XD-E01 | 训练多数类 0 与错误的测试多数类 1，正确率 2/5 与 3/5。 |
| XD-E02 | 原始三组成对交叠 (A)、(B,C)、(D)。按设备划分后交集全空、保留 8 行，三组行数 (4,2,2)。 |
| XD-E03 | 可用训练日期 (1,2,3,4)，验证 (7,8)。测试日期 (11,12) 的标签到 (13,14) 日结束可见。 |
| XD-E04 | 训练中心 5，三组输出 (−3,3)、(5)、(15)。错误全表中心 10，对应 (−8,−2)、(0)、(10)。测试改为 36 后训练中心仍为 5，错误中心变为 14。 |
| XD-E05 | 三折中心 31/2、23/2、6，留出折变换后均值为 −27/2、−3/2、15。整表均值 11。 |
| XD-E06 | 三候选的重用、独立得分期望为 7/8、1/2，差 3/8；选择样本全零的概率为 1/8。 |
| XD-E07 | 逐项不等式推出一般结论。完全相关二值例中两列均值和逐项最大值均值都是 1/2。 |
| XD-E08 | 组件 A 在 B 关／开时少错 4／6 条，仅开 B 少错 2 条。联合少错 8 条，比全关出发两单项之和 6 多 2 条。 |
| XD-E09 | 四组差值为 (3,3,2,0)，均值 2，样本方差 2，标准差 √2，近似 1.414214。 |
| XD-E10 | 唯一缺失键 (full,22)，重复键 (full,11) 有 2 条。 |
| XD-E11 | 按批等权为 2/3，按样本等权为 3/5。 |
| XD-E12 | 两个固定规则在同一验证组各答对 3/5，逐行正确性差 (−1,1,0,0,0)。 |
| 项目 | 项目复用脚本的冻结阈值 3、保留分数 1/2 和 3/4、预处理扰动对照与重复运行键检查。 |

## 待核验与图谱

- 待核验条目无。
- 图谱必要前置为数理统计、机器学习，直接后续为 AI 评测、指令微调、自主科研系统。示例只用二分类、均值方差和简单期望；没有引入指标体系、分布外测试、模型安全或研究自治系统的机制。未发现图谱关系疑点。
