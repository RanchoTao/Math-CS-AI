# MLOps 审核记录

## 来源

五条登记 URL 均于 2026-11-30（JST）打开原文核验，终端再次读取均返回 HTTP 200。

| 标签 | 一手材料 | 当日打开后核对的位置 |
| --- | --- | --- |
| MO1 | [Google Cloud Architecture Center，MLOps: Continuous delivery and automation pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning) | MLOps level 1 的 Additional components 下 Data and model validation、Metadata management、ML pipeline triggers。核对版本、执行参数、产物和前一模型引用。Level 2 的 Characteristics 图 5、Continuous integration、Continuous delivery 区分流水线集成与交付、训练触发、模型交付和监测。 |
| MO2 | [Made With ML，Versioning Code, Data and Models](https://madewithml.com/courses/mlops/versioning/) | Goku Mohandas 的版本课程页。Intuition、Code、Artifacts 以及其中的 Data、Models。代码与产物分别保存，产物通过版本化位置取回。 |
| MO3 | [Full Stack Deep Learning 2022 第 6 讲 Continual Learning](https://fullstackdeeplearning.com/course/2022/lecture-6-continual-learning/) | §5 Retraining Strategy 的 Dataset Formation、Offline Testing、Online Testing，查固定数据、前后版本和重要切片的比较、逐步发布和回退。§6 The Continual Improvement Workflow 的规则、数据集及模型比较报告的版本化。 |
| MO4 | [Microsoft Learn，MLOps workflows on Azure Databricks](https://learn.microsoft.com/en-us/azure/databricks/machine-learning/mlops/mlops-workflow) | Access control and versioning、Staging stage 的 3. Integration tests (CI)、Production stage 的 1. Train model、2. Validate model 与 3. Deploy model。后两节核对模型格式、元数据、分片验证和升格至 Champion 的别名做法。 |
| MO5 | [Google Machine Learning Crash Course，Production ML systems: Deployment testing](https://developers.google.com/machine-learning/crash-course/production-ml-systems/deployment-testing) | Test model updates with reproducible training、Write integration tests for pipeline components、Validate model quality before serving 和 Validate model-infrastructure compatibility before serving。分别核对固定随机设置和顺序、端到端测试、相对及固定质量门槛、目标环境兼容性。 |

### 教学实现比较

Made With ML、Full Stack Deep Learning 和 Google Machine Learning Crash Course 来自三组独立教学组织。它们都要求保留变更依据，并在新的模型或流水线产生后检查能否复现或接受。Made With ML 以代码、数据和模型的存放与版本引用为切入点。Full Stack Deep Learning 把候选验收放进训练、数据选择与逐步发布的循环。Google 速成课从重复训练与服务集成测试出发，另说明模型质量和基础设施兼容性如何分别验收。Google Cloud 指南具体展开持续训练和交付，Databricks 指南独立给出开发、预发布和正式环境的发布流程。正文提取版本固定、可重跑训练、比较性验收、受控切换和回退，各平台命令与部署选型留在原资料。

## 出处核对

- 定义「版本与产物谱系」核对 MO1 的 Metadata management 中的版本、配置与产物引用条目。版本化数据和模型的阅读位置用 MO2 的 Artifacts → Data、Models 校对；运行开始时固定别名解析结果是本页模拟约定。
- 定义「可复现训练」核对 MO5 的 Test model updates with reproducible training 中的固定顺序、随机设置和版本记录。产物字节与预测结果可各自约定比较标准，MO-E05 复算一个数值容差通过而分类标签翻转的例子。
- 定义「持续训练」核对 MO1 的 ML pipeline triggers、Data and model validation 及 level 2 图 5。训练、验收、服务采用是独立事件。MO-E04 的去重键是本文给定的离线例。
- 定义「候选发布包与验收」核对 MO4 的 Production stage → 2. Validate model。格式、元数据与切片质量均见原文，本文另用四元组表达整包并绑定验收记录。
- 定义「灰度发布与回退」与主例教学依据核对 MO3 第 6 讲 §5 → Online Testing 的逐步上线和回退。MO1 Metadata management 保留前版模型引用。当前状态兼容性、灰度比例、观察门槛及主例计数是本页预先设定的模拟规则。
- 推导与「分别更改组件别名就等于换整包」误区核对 MO4 的 Production stage → 3. Deploy model 中的单模型别名切换。不可变整包、原子条件写和有限状态不变式由本文自定义和证明。只对模型定义下的正式引用作结论。
- 「只记模型文件版本」误区核对 MO1 的 Metadata management。「训练成功就自动升级」误区核对 MO4 的 Production stage → 2. Validate model。「总体提高意味着切片都提高」误区核对 MO3 第 6 讲 §5 → Offline Testing，另用 MO-E06 做有限反例。
- 确认读者可以用版本标识、预测和测试用例进入推导。早期回退窗口用给定的错误统计，监控指标设计、真实分布漂移与告警校准留给模型监控。

## 复核

在仓库根目录执行 `python docs/content-research/checks/mlops.py`。脚本使用标准库的整数、精确分数、JSON 规范化和有限事件序列枚举，逐项断言并输出。主例和练习使用自编数据。

| 项目 | 复核方法与结果 |
| --- | --- |
| 主例 | 离线比较 A 整体 92%、切片 85%，B 94%、90%。候选以 10% 份额灰度，错误 1/40=2.5%，满足最小样本 40 与 5% 错误率上限。全量首窗错误 3/40=7.5%，触发回退。正式引用 A → B → A，恢复 w1、f1、e1、s1。混搭 w1 和 f2 后得到未登记组合。 |
| MO-E01 | 对参数键排序并规范化序列化。甲乙相等，改变数据及种子的两个记录各自不同，共三个键。 |
| MO-E02 | 行检查通过 4，唯一性检查发现重复 ID n，共 1 个，整批拒绝。 |
| MO-E03 | 脚本沿依赖顺序传播版本变化。改 E 仅重跑 V，成本 3 分钟。改 D 重跑 X、T、V，成本 14 分钟。 |
| MO-E04 | 四项事件去重成三个训练意图及候选，活动引用仍为 A。 |
| MO-E05 | 三个绝对差都是 1/100，在数值容差内。第一次标签 (0,1,1)，第二次 (0,0,1)，标签不一致率 1/3。 |
| MO-E06 | 总体 9/10、37/40，重点切片 3/4、1/2，下降 1/4。其余样本 11/12、35/36。候选未通过重点切片门槛。 |
| MO-E07 | 正常特征为 164、171、150 厘米，预测 (0,1,0)。错误转换时得到 (1,1,1)，不一致的样本为 1、3，共 2 条。 |
| MO-E08 | 顺次重放三个提案。切换结果为接受、拒绝、接受，活动版本 B、B、C。 |
| MO-E09 | 两次累计请求数 20、40，错误率 1/20、3/40。第一次等待，第二次回退。 |
| MO-E10 | 旧及当前特征 9、10。完整旧包、完整当前包、只换旧权重时输出依次为 0、0、1。 |
| MO-E11 | 汇总正确率为 106/140、191/230，候选更高。固定等权后为 13/20、127/220，当前更高。单独比较两切片，也都是当前更高。 |
| MO-E12 | 穷举每个长度的全部序列并逐步复核活动引用，长度 1 至 3 的末状态计数依次为 (3,1)、(10,6)、(36,28)。长度 3 共 64 条。附加复核中，同一提升重复到达得到首次接受和再次拒绝，状态保持 B。 |

## 待解决

- 登记来源均已核验。另于同日打开了 [Full Stack Deep Learning 2022 课程提纲](https://fullstackdeeplearning.com/course/2022/)、[第 5 讲 Deployment](https://fullstackdeeplearning.com/course/2022/lecture-5-deployment/) 和 [Stanford CS 329S 课程提纲](https://stanford-cs329s.github.io/syllabus.html)，用于比较课程边界。它们未承担正文的事实出处。
- 图谱未见疑点。此页使用软件工程和机器学习系统的版本、流水线与接口测试基础，直接后续的模型监控承接信号设计及观察方法。
