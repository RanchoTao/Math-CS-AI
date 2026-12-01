# AI 数据工程审核记录

## 来源

本轮打开和核对日期为 2026-11-30（东京时间）。三套独立的教学实现是一门面向小组开发的数据管理课程、一门数据中心 AI 的课程和一套机器学习入门训练。它们都先界定数据的来源或划分，再解释哪些数据可以用于学习与评估。FSDL 把流程贯通到版本，MIT 细讲选择偏差和标注，Google 重点演示三集合工作流与重复泄漏。进一步用教材的质量边界和工具作者的 API 核对模式、组隔离及训练专用预处理。主线保留采集、逐条检查、划分、质量计数和版本。本页所用 Python 策略、组映射证明和数值均自编。

- [DE-F] FSDL 2022 Lecture 4，读过 2 - Data Sources、3 - Data Exploration、4 - Data Processing、6 - Datasets、7 - Data Labeling、8 - Data Versioning。2026-11-30。[原文](https://fullstackdeeplearning.com/course/2022/lecture-4-data-management/)
- [DE-M] MIT Introduction to Data-Centric AI，读过 Dataset Creation and Curation 的选择偏差段落、Labeling data with crowdsourced workers 与 Majority Vote and Inter-Annotator Agreement。2026-11-30。[原文](https://dcai.csail.mit.edu/2024/dataset-creation-curation/)
- [DE-G] Google ML Crash Course，读过 Figure 9、Figure 10、相邻自测与重复记录说明。2026-11-30。[原文](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets)
- [DE-K] scikit-learn GroupKFold，读过开头对不重叠组的性质及 Examples 的测试和训练组输出。2026-11-30。[原文](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html)
- [DE-S] scikit-learn Common pitfalls and recommended practices，读过 §12.2 Data leakage 中的均值例子及 §12.2.1。2026-11-30。[原文](https://scikit-learn.org/stable/common_pitfalls.html)
- [DE-Q] Introduction to Machine Learning Systems，读过 §4.5.3 Quality through validation and monitoring 中的模式验证、增益和缺失率示例。2026-11-30。[原文](https://mlsysbook.ai/vol1/04_data_engineering/04_data_engineering.html)

补充定位与比对

- MIT 课程首页用于核对讲次名称并进入讲义。2026-11-30。[课程首页](https://dcai.csail.mit.edu/)
- scikit-learn GroupShuffleSplit 用于比较随机多轮分组与本页固定的一轮划分。本页例题使用明确映射表。2026-11-30。[官方文档](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupShuffleSplit.html)
- DVC 官方场景用于对照数据快照和代码版本；读过 Versioning Data and Models 主标题下的说明。2026-11-30。[官方文档](https://doc.dvc.org/example-scenarios/versioning-data-and-models)

## 出处核对

- 定义「数据模式」对应 [DE-Q] §4.5.3，作者区分模式、数值范围和存在性约束。隔离并记原因是本页用例的政策。
- 定义「训练集、验证集与测试集」对应 [DE-G] Figure 9–10 的集合用途与工作流。
- 定义「分组划分」和推导对应 [DE-K] GroupKFold 开头的组互斥及 Examples。本页用确定映射直接证明组键互斥。
- 定义「数据泄漏」和均值误区对应 [DE-S] §12.2 的定义及均值说明与 §12.2.1 的训练拟合规则。
- 定义「数据版本」和最终文件误区对应 [DE-F] Lecture 4 第 8 节的数据版本动机。本页版本清单和摘要计算是自编实现。
- 主例和逐行抽签误区对应 [DE-G] Figure 9–10 的集合设置及其后重复条目影响评估的说明。例题组、记录、过滤规则和计数均为原创。
- 模式约束通过即质量合格的误区对应 [DE-Q] §4.5.3 的麦克风增益与缺失率说明。教材明确展示结构检查通过仍可能发生批级异常。

## 复核

运行 `python docs/content-research/checks/data-engineering-ai.py`。脚本用标准库执行过滤、分组、SHA-256、精确分数及断言；逐题编号输出结果。

- 主推导完整枚举 4 个组分到三集合的 81 种固定映射，再检查三对组集合无交集。
- 主例 8→7→6，隔离 r8、重复 r5；训练 4 条、验证 1 条、测试 1 条。脚本比对最终编号及所有原因构成完整分区。
- DE-E01 运行类型校验，依次得到合法、缺组、负值、类型错误。零合法。
- DE-E02 精确变换为 2000、750、1250 ms，合计 4000 ms，并核对未知单位失败。
- DE-E03 按键聚合，保留第 1、5 条，重复第 2 条，冲突第 3、4 条。
- DE-E04 组交集先为 {s2}，重赋整组后为空。
- DE-E05 三组 7、2、1 条，70%、20%、10%，15% 的目标需要 3/2 条。
- DE-E06 字节指纹为 f2e9291c… 与 d7b29046…，长度 64，重复输入完全一致。脚本核对并打印完整指纹。
- DE-E07 均值 4 与 214/5，变换结果 96 与 286/5。
- DE-E08 缺失率 2%、15%、约 4.17%，只有第二批超过 5%。等权均值为 8.5%。
- DE-E09 分歧位置为 2、4，一致率 3/5。
- DE-E10 两批比例 60%、35%，下降 25 个百分点。
- DE-E11 日终可用筛选仅保留 e2；只检查发生时间会保留 e1、e2。
- DE-E12 初测下降 20 个百分点；解析以同一留出集合、训练配置与评分规则做配对比较。
- 项目样例两次清洗产物完全相同。再加入跨组同内容行时触发内容交叉告警。

## 待核验

- 正文无待核验来源。曾尝试的 FSDL 旧候选路径无法访问；原课程导航实际列为 Lecture 4，已用上文讲次链接。[不可访问的候选路径](https://fullstackdeeplearning.com/course/2022/lecture-3-data-management/)
- MIT 年份入口候选无法访问；已从可访问的官方主页进入 2024 年实际讲义，不使用旧候选引用。[不可访问的候选路径](https://dcai.csail.mit.edu/2022/)

## 图谱与边界

- L1，必要前置为程序设计基础。正文用 Python 小表，数据库系统仅是推荐关联。
- 数据治理与合规、大规模数据流水线都留给后续专题。本轮无疑似图谱关系错误。
