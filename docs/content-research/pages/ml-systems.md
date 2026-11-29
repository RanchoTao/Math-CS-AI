# 机器学习系统审核记录

## 来源

- [MS1] Stanford CS 329S 冬季 2022 的官方课表。2026-11-30（JST）实开，核对 1 月 3 日生产系统、1 月 10 日数据、1 月 19 日训练、1 月 24 日离线评估、1 月 31 日部署，及 2 月的监控与实验版本讲次。同日打开课程主页核对范围与学期。[课程课表](https://stanford-cs329s.github.io/syllabus.html) [课程主页](https://stanford-cs329s.github.io/)
- [MS2] Vijay Janapa Reddi《Introduction to Machine Learning Systems》第 4 章 Data Engineering。2026-11-30（JST）实开，核对 §4.7.5 的时间点特征和晚到数据、§4.8.1–4.8.2 的转换血缘、环境与数据版本。[作者教材第 4 章](https://mlsysbook.ai/vol1/04_data_engineering/04_data_engineering.html)
- [MS3] 同教材第 7 章 ML Frameworks。2026-11-30（JST）实开，核对 §7.4.3 的训练调用、§7.6.2 模式与梯度开关和 §7.6.3 Listing 17 后的持久状态、优化器状态及恢复。[作者教材第 7 章](https://mlsysbook.ai/vol1/07_frameworks/07_frameworks.html)
- [MS4] 同教材第 8 章 Model Training。2026-11-30（JST）实开，核对 §8.4.2 Data pipeline 的稳态级间时间，§8.6.1 的追踪方法及 §8.6.2 的预取及重叠时间图。[作者教材第 8 章](https://mlsysbook.ai/vol1/08_training/08_training.html)
- [MS5] Full Stack Deep Learning 2022 Lab 4。2026-11-30（JST）打开官方讲义，核对 Outline 中 06:48 的运行记录、16:27 的制品版本。另打开课程总览和 Lecture 2，核对第 3 节框架与第 7 节 Experiment and Model Management。阅读的是网页讲义与大纲。[Lab 4](https://fullstackdeeplearning.com/course/2022/lab-4-experiment-management/) [FSDL 2022 总览](https://fullstackdeeplearning.com/course/2022/) [Lecture 2](https://fullstackdeeplearning.com/course/2022/lecture-2-development-infrastructure-and-tooling/)
- [MS6] Reddi 同教材第 13 章 Model Serving。2026-11-30（JST）实开，核对 §13.4.1 延迟预算、§13.5.3 尾部延迟、§13.6.2–13.6.4 的成批等待、分派条件与繁忙工作者额外等待。§13.6.4 的端到端评估要求同时考虑负载和超时。[作者教材第 13 章](https://mlsysbook.ai/vol1/13_model_serving/13_model_serving.html)
- [MS7] Full Stack Deep Learning 2022 Lab 8。2026-11-30（JST）打开官方讲义，核对 Outline 中 00:00–04:51 的反馈记录和 14:23–19:01 的分布、筛选及切片案例。阅读的是网页讲义与大纲。[Lab 8](https://fullstackdeeplearning.com/course/2022/lab-8-model-monitoring/)

三套独立实现都把训练放在数据、评估、发布和反馈相连的过程中。Stanford 用课序和项目串起设计取舍、离线评估与监控，FSDL 以一个应用的实验记录和反馈实验演练具体流程，Reddi 的教材进一步拆解单机训练和服务中的耗时与资源。本文把有限批时间线和服务回放写成可复算的教学模型。

## 出处核对

- 数据快照与血缘来自 [MS2] §4.8.1–4.8.2，时间点检查来自 §4.7.5。正文例子明定双时间条件并在合格记录中选最新事件时间。该选取规则用于题设指定的历史特征，保证晚到记录不会泄漏。
- [MS3] §7.4.3 将前向、梯度、更新作为分开的框架动作，§7.6.3 说明只保存权重缺少优化器状态。正文额外要求记录数据位置和影响后续训练的随机状态。MS-E03 的标量更新是本项目用来展示状态影响的模型。
- [MS4] §8.4.2、§8.6.2 用最慢并行阶段解释稳态间隔。正文从就绪关系推导 N 批结束时刻，证明覆盖准备较慢与计算较慢两种情况。案例里的阶段时间和批数由本项目编写。
- [MS2] 的版本和血缘及 [MS5] 的运行与制品案例支持实验记录。MS-E02、MS-E06 的对照均明确固定数据、种子组与评估口径，结论限于给定实验。
- [MS6] 区分端到端阶段、工作者等待、尾部分位数与成批吞吐。正文的最近秩分位数定义与全部请求含失败的达标率分母均在题目中声明。服务时长和请求轨迹为本项目原创。
- [MS7] 提供记录反馈与分切片调查的课程案例。正文要求待有可核查标签时才计算质量变化，公布的试验门槛是教学设定。

## 复核

运行 `python -X utf8 docs/content-research/checks/ml-systems.py`。脚本用标准库逐批生成训练时间，以及单工作者的批服务时间，分数和比例用 `Fraction`。

- 推导核对 768 组批数及准备、计算时长。正文原配置串行 235 ms、重叠 159 ms，准备加速后 109 ms。两组完成序列分别为 `[47,75,103,131,159]`、`[33,52,71,90,109]`。
- MS-E01。双时点筛查得到 `[21,None]`，仅用事件时点会误取 `[30,6]`。
- MS-E02。程序验证两次原运行差异是快照与学习率。控制样例固定快照后只剩学习率差异，实验指标留给实际重复运行。
- MS-E03。第一次为 `(8,2)`，正确第二步为 `(4,4)`，丢失累计量则为 `(5,3)`。
- MS-E04。串行 108 ms、重叠 73 ms，稳态与六批平均速率分别为 1000/11 和 6000/73 批每秒。
- MS-E05。逐批核对四条准备、计算开始和结束三元组，完工 27 ms，忙时 7/9，串行 42 ms。
- MS-E06。用时中位数 118 和 107 秒，下降 11/118，两组平均准确率为 137/150。
- MS-E07。克到千克并填补后为 `[2,3/2,0]`，在线不一致下标为 `[0,2]`。
- MS-E08。批上限 1 的延迟为 `[3,3,3]`，上限 2 的两次执行区间为 `(3,7)` 和 `(13,16)` ms，延迟为 `[7,4,8]`。
- MS-E09。成功样本 p95=10 ms、p99=80 ms，成功吞吐为 10 次每秒，按时成功达标率为 19/21。
- MS-E10。A 为 7/8，B 从 9/10 降到 3/4，总体从 22/25 降到 17/20。总降幅与 B 分别是 3 和 15 个百分点。
- MS-E11。突发轨迹按时成功数为 4、6，稀疏轨迹均为 3。两组轨迹中的每批时刻与请求延迟均逐项核对。
- MS-E12。A 的两项是 95% 与 90%，B 的是 97% 与 86%。逐门槛检查后两者均不放行。

## 待解决

- 正文无待核验条目。Stanford 初猜的目录式地址未返回正文，已实开官方 `syllabus.html`。旧教材第 4、8、13 章入口均返回带当前链接的重定向页，本轮已跟到并核验当前正文。[初猜课表地址](https://stanford-cs329s.github.io/syllabus/) [原数据章节入口](https://mlsysbook.ai/vol1/data_engineering/data_engineering.html) [原训练章节入口](https://mlsysbook.ai/vol1/training/training.html) [原服务章节入口](https://mlsysbook.ai/vol1/model_serving/model_serving.html)
- 图谱核对未见需更改的关系。入门自检用数据库与机器学习前置，训练进程和缓冲以操作系统为背景并在文内简述资源模型。集群训练、推理调度、模型部署、运行监控的完整实现交给后续或同群节点。页面保留 `draft`，待维护者审核。
