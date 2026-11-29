# 可视分析审核记录

## 来源

下列六条 URL 于 2026-11-30（JST）逐条实际打开，阅读所列原文。三套成熟教学实现分别为科隆大学、UBC 与 NYU Tandon 的教师材料。Heer 与 Shneiderman 的作者稿、Berkeley 教材和评价研究提供交互、聚合及评价的补充。

| 来源 | 本轮打开的 URL | 日期（JST） | 实际核阅位置 |
| --- | --- | --- | --- |
| VA1 · 科隆大学，Tatiana von Landesberger，Visual Analytics | [课程官方页](https://visva.cs.uni-koeln.de/en/teaching/lecture-visual-analytics) | 2026-11-30 | Contents 说明人的分析推理、交互和计算分析。Exercises 说明从数据选择到交互视图、视图联动、结果解释与项目展示。 |
| VA2 · UBC，Tamara Munzner，DSCI 532: Data Visualization II | [教师课程页](https://www.cs.ubc.ca/~tmm/courses/532-17/) | 2026-11-30 | Schedule 第 2–5、7 讲，Labs 2–4，Learning Outcomes 和相同讲次的 Lecture Learning Objectives。核阅了导航、多视图、交互式过滤和聚合、设计验证及用户测试。 |
| VA3 · NYU Tandon，Claudio Silva，CS-GY 6313 | [教师课堂讲义](https://ctsilva.github.io/2026-InfoVis-CSE/slides/week7-interaction.html) | 2026-11-30 | Part 1 的 Beyond Static Pictures 和 The Information Visualization Pipeline，Part 2 的 The Visual Information Seeking Mantra，Part 3 的 7. Coordinate、9. Record 和 10. Annotate。核对选择、高亮或过滤、可重放记录。 |
| VA4 · Jeffrey Heer、Ben Shneiderman，Interactive Dynamics for Visual Analysis | [作者 PDF](https://homes.cs.washington.edu/~jheer/files/interactive-dynamics.pdf) | 2026-11-30 | §2.2 Filter、§3.1 Select、§3.3 Coordinate、§4.1 Record。核对动态筛选，选择区分记录与范围，刷选联动，以及语义分析历史。 |
| VA5 · Berkeley SticiGui，Does Treatment Have an Effect? | [开放教材章节](https://www.stat.berkeley.edu/~stark/SticiGui/Text/experiments.htm) | 2026-11-30 | Simpson's Paradox 小节的总体和分层录取率、Weighted Mean Graduate Admission Rates 表及随后关于总权重的段落。 |
| VA6 · Lam 等，Seven Guiding Scenarios for Information Visualization Evaluation，技术报告 2011-992-04 | [作者 PDF](https://petra.isenberg.cc/publications/papers/Lam_2011_SGS.pdf) | 2026-11-30 | §6.2.1 VDAR: Goals and Outputs 与 §6.5.1 UP: Goals and Outputs，区分完整分析流程的洞见、可行动知识与可计时可评分的任务表现。 |

三套教学实现共同把分析问题、数据变化和交互串起来，并通过练习检查视图能否支持真实任务。科隆的项目大纲强调人工推理与计算分析配合，从选数据到解释结果。UBC 的第 2–5、7 讲把导航、协调、过滤、聚合与用户验证拆为独立训练。NYU 的交互讲义从用户的操作到视图反馈讲清选择和重放，呈现 Heer 与 Shneiderman 的分类在课堂中的实现。页面将共同主题落在明确范围、解释跨视图结果、复查和评价上。共同权重与缺失率界作为可复核例题，将数据计算接入上述步骤。

## 出处核对

| 页面位置 | 实际原文定位与支撑 |
| --- | --- |
| 定义「可视分析任务」 | VA1 Contents 与 Exercises。原文写交互和计算支持分析推理，项目要求从数据到解释。页面给出任务可验收的本地写法。 |
| 定义「协调多视图与刷选联动」 | VA4 §3.3 Coordinate 定义 Brushing and Linking 段。一处选择能驱动其他视图的高亮或隐藏。 |
| 定义「条件比例与比较基准」 | VA2 Lecture Learning Objectives 5: Data reduction: filtering and aggregation of items。课程明确区分过滤和聚合，并说明动态聚合与互动选择。三种比例的具体分母由本页给出。 |
| 定义「共同权重比较」 | VA5 Simpson's Paradox 的 Weighted Mean Graduate Admission Rates 表及说明。教材例子用同一套部门权重比较两组。 |
| 定义「分析溯源」 | VA4 §4.1 Record 的 high-level semantic actions 和 branching histories 段。查读了排序、过滤、缩放等操作的记录，以及撤销与分支。 |
| 主推导「从筛选分母推导总体构成效应」 | VA5 Simpson's Paradox 的加权平均说明与表。正权重下的排序保持及五步证明为本页推导。 |
| 主例「两城道路维修的总览、分层和同构成比较」 | VA5 Simpson's Paradox 中从总体率转向分层与加权比较的示例段落。两城、全部计数、三视图和交互日志均为本项目自编。 |
| 误区「刷选一定重算各视图」 | VA3 Part 3 → Category 2: View Manipulation → 7. Coordinate，联动反应可以是突出、过滤或两者。 |
| 误区「整体领先意味着至少一层领先」 | VA5 Simpson's Paradox 的分层表与随后比较段。组内和总体的方向可以不同。 |
| 误区「保存图片即可重做」 | VA4 §4.1 Record 的 semantic actions 与分析历史示例。留存操作和参数能支持返回与复做。 |
| 误区「更快必然带来更好决定」 | VA6 §6.2.1 VDAR: Goals and Outputs 与 §6.5.1 UP: Goals and Outputs，分析过程结果与受限任务中的正确、速度各有观察指标。 |

## 复核

在仓库根执行 `python docs/content-research/checks/visual-analytics.py`，Python 3.10+ 标准库用分数精确计算并逐条断言。主推导逐步核对由不重叠分层相加、代入和正权重差得到的结论，另用两种分组数据验证实际聚合与共同权重。联动、左连接和状态历史都用原始合成记录重新计算。评价数据亦为合成夹具。

| 项目 | 方法与实际结果 |
| --- | --- |
| 主例 | 按城市与类型汇总，松城、柳城总览为 45/100、75/100，普通为 9/10、72/90，复杂为 36/90、3/10。分层权重还原总览，用共权重 1/2 得 13/20 与 11/20。松城减柳城依次为总体 −3/10、普通 +1/10、复杂 +1/10、共权重 +1/10。 |
| VA-E01 | 检查 ID、条件集合和分母。交集 r2、r4 为 1/2。并集 r1、r2、r3、r4 为 3/4。全体 3/5。 |
| VA-E02 | 分别除以对应分母，29/40、3/4、3/20。 |
| VA-E03 | 逐行分辨状态，2 按时、3 已知、2 未知。已知率 2/3，边界 2/5 至 4/5，分母为零返回空值。 |
| VA-E04 | 数据坐标映射到屏幕范围 23≤x′<33、10≤y′≤24。分别测试两个范围，结果均为 b、c、e。 |
| VA-E05 | 展开工单标签再比唯一工单。左连接得到 a、a、b、c，行率 3/4，原工单率 2/3。 |
| VA-E06 | 合并比例 17/24，等权平均 5/8，差 1/12。 |
| VA-E07 | 原总比率 5/6、4/5。共权重 7/10、4/5。 |
| VA-E08 | 依定义点乘层内差及构成差，1/10 加 −2/5 等于 −3/10，与总体计数差一致。 |
| VA-E09 | 重放筛选与撤销，工单数 5、3、2、3、2，比例 3/5、2/3、1/2、2/3、1/2，最后为 r2、r4。 |
| VA-E10 | 增加单件逾时后，9/10、9/10 变为 90/101、9/11，相差 81/1111。 |
| VA-E11 | A/B 中位用时 59/2、45/2 秒，正确率均 3/4，仅正确任务中位时长 28、22 秒，逐人差 9、1、11、8 秒的中位数为 17/2 秒。 |
| VA-E12 | 用确切分数跑两个谓词，候选分别为 Z 和 X、Y、Z，宽松条件下未按时数为 6、3、20，复查首选 Z。 |

## 待解决

- 页面采用的六个来源无待核验项。发现阶段试开的 UBC 全套合并讲义超过网页提取体积限制，正式引用选用已读的 DSCI 532 课程页及精确的讲次目标。
- 图谱疑点：无。简报只列数据可视化、人机交互为必要前置，未列直接后续。页面承接基础图表编码与单步联动，深入多阶段分析、共同口径校验、溯源和任务证据，不要求其他节点预备知识。
- 数值验证到离线合成数据为止。真实用户的分析质量、界面效果和实际业务决策收益须分别通过适当任务与数据核查。
