# 信息抽取审核记录

本页为 L4 标准 v2 草稿。维修短报、实体标签、条件阈值和分组计数均为本项目构造，输出与对应的证据定位一起核对。

## 来源

2026-11-30（东京）逐一打开三套独立实现的原文。Jurafsky 与 Martin 教材以 BIO 序列、关系模型与评估连接实体和结构化输出。Utah CS 6961 从应用倒推片段、类别、关系和事件槽。Montclair 的课件对照 ACE 的实体提及、关系论元和事件角色，明确区分人工实体输入与自动提及流水线。共同核心是给输出定义类型与位置、从文本找出结构内容、用一致的标注单位验收。

- [IE-N] Jurafsky 与 Martin 教材第 18 章，稿面日期 2026-08-19。核对 §18.3 的提及边界和类型、BIO 定义和 Figure 18.7，以及 §18.6 实体为计分单位、边界错误和 F1 调和平均。[第 18 章 PDF](https://web.stanford.edu/~jurafsky/slp3/18.pdf)
- [IE-R] 同一教材第 21 章，稿面日期 2026-08-19。核对 §21.1 关系的实体参数及 Figure 21.3，§21.2.1–2 规则与监督分类，§21.2.4 共现假设的噪声和 §21.2.5 开放谓词，§21.2.6 的人工标准、关系标签和提及/元组口径，§21.3 的事件提及和可能由名词表达。[第 21 章 PDF](https://web.stanford.edu/~jurafsky/slp3/21.pdf)
- [IE-U] Ellen Riloff 的 Utah CS 6961 课程讲义。核对课件的 Course Information、What is Information Extraction?、Named Entity Recognition、Relation Extraction、Event Extraction 与 Summary。[课程导论 PDF](https://my.eng.utah.edu/~cs6961/slides/intro-ie.4.pdf)
- [IE-M] Adam Meyers 的 Montclair State University Computational Linguistics Lecture 9，课件首页所列 2014。核对 ACE Entities、ACE Relations and Events 的触发和变长角色、ACE Relation Detection 的两种测试环境、ACE Event Example、ACE Event Detection 的状态属性与 TIMEX 的原文时间锚点。[第 9 讲 PDF](https://nlp.cs.nyu.edu/meyers/montclair-class/lecture9-more-IE.pdf)
- 同日检查了 SLP 作者章节目录，用于定位版本。[SLP 作者目录](https://web.stanford.edu/~jurafsky/slp3/)

## 出处核对

- 实体与 BIO 依据 [IE-N] §18.3。严格解码在前项缺失或换类时返回错误，错误策略是本页明示的约定。事件触发、角色以及可缺失的论元来自 [IE-M] ACE Relations and Events。
- [IE-M] ACE Relation Detection 给出两种实体输入的检测环境。正文用集合真例数推导覆盖上界与召回分解，条件乘法和归零分母处理为本项目补充。微平均计数公式基于 [IE-N] §18.6 真例分母与 [IE-R] §21.2.6 的标签匹配单位。
- 主例按 [IE-R] §21.1 与 §21.2.6 的关系输入和评估口径构造，按文档标识精确去重。考试题的日志、计数和阈值均为独立构造。
- 对分组泄漏、触发字符索引、空值处理、文档标识和精确去重给出本项目统一协议。关于源外事实的判断仍要看该文档是否表达它。

## 复核

运行 `python -X utf8 docs/content-research/checks/information-extraction.py`。用集合比较带类型、有序实体和文档标识的键，分数用标准库 Fraction 精算，文本位置用字符串游标与整行匹配，时间用日历运算。复核脚本的行匹配器以明确写出的合成句型为输入，能力限于这些句型。

| 项目 | 已复核结果 |
| --- | --- |
| 推导 | 五个标准项穷举 243 套候选与保留组合，分解漏出和召回乘法恒等成立。 |
| 主例 | 系统日志 5 行，去重 4。TP、FP、FN 为 3、1、2，P=3/4、R=3/5、F1=2/3；候选覆盖 4/5，已覆盖保留率 3/4。候选前 d3 漏，候选后 d2 方向错。 |
| IE-E01 | 实体跨度依次为 (0,2,LOC)、(2,3,DEVICE)、(4,5,PART)。 |
| IE-E02 | 首个非法索引 1；句首孤立 I 是索引 0；相邻同类型 B 返回两个跨度。 |
| IE-E03 | (1,2,2)，精确率、召回和 F1 均 1/3。 |
| IE-E04 | 两个设备生成 6 个候选，P1 的位置和材料各一条阳性，其余 4。 |
| IE-E05 | 两个触发的 Python 字符区间 [4,6)、[17,19)，分别为 P7 的计划与 P8 已完成，状态计数各 1。 |
| IE-E06 | 文档有时间输出 2032-04-17，无锚点时空值。另核闰年二月末。 |
| IE-E07 | 3 条提及归并为 2 个规范键，北馆键保存两份证据、南馆键保存一份。 |
| IE-E08 | 两类 F1 为 7/8 与 1/4，微平均 2/3，宏平均 9/16，空类约定 0。 |
| IE-E09 | 候选覆盖上界 2/3，覆盖内保留率 5/8，P=5/8、R=5/12、F1=1/2，两个漏出阶段各 4 与 3。 |
| IE-E10 | 直接与换序规则各输出 1 个事实，未确认与并列句无输出。 |
| IE-E11 | 0.8、0.6、0.5 三阈值分别得 F1=1/3、3/4、2/3，开发集选 0.6。 |
| IE-E12 | 来源 A、B 为 4/5、1/2，合并计数 (45,15,15)，F1=3/4，训练/留出事件组交集为空。 |
| 项目试验 | 小集合上严格规则计数 (2,0,2)，加入明确的二设备并列句型得到 (4,0,0)。这是抽取逻辑的局部检查，完整项目另需做跨文档组比较。 |

## 待解决

- 正文采用的原文均已核验。LMU 信息抽取 2014 课程页本次直接打开超时，列作未采用的待核验候选。[LMU 候选课程](https://www.cis.lmu.de/~fraser/information_extraction_2014_lecture/)
- 图谱必要前置为自然语言处理，无直接后续。未发现需要修改的图谱关系。
