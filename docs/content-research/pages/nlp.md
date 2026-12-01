# 自然语言处理（nlp）v2 审核

2026-11-30（日本时间）打开课程与原文。L4 标准页从词元和概率基线走到序列标注、信息抽取、文本生成和留出评测。讲解以有限状态的维特比递推为主，例题数据自编。

## 三套独立课程

- CMU 11-411/611 官方页面标题写 Fall 2026，下方公开主题表明确标为 S'25、尚可能调整。用已见的主题表确认 Words and Tokens、N-Gram Language Models、Naive Bayes and Text Classification、Logistic Regression and Text Classification、Sequence Labelling、Machine Translation。该实现也涉及模型应用和自主项目。本页不为 Fall 2026 编造每周顺序。[课程主页](https://www.cs.cmu.edu/~ehn/11-611/)
- MIT 6.864（2005 年秋）官方讲义安排中第 3 讲是平滑与语言建模，第 10 讲是标注与基于历史的模型，第 15–17 讲为机器翻译。它突出离散概率、句法和统计方法，支撑本页的可手算基线。[课程](https://ocw.mit.edu/courses/6-864-advanced-natural-language-processing-fall-2005/) [讲义表](https://ocw.mit.edu/courses/6-864-advanced-natural-language-processing-fall-2005/pages/lecture-notes/)
- Stanford CS224N 的官方页面以深度学习模型与任务项目为主。日程中实际核对 Language Models and RNNs、Benchmarking and Evaluation、Tokenization and Multilinguality。用它对照文本表示、模型、解码和评估的现代课程安排。[课程主页](https://web.stanford.edu/class/cs224n/)

共同核心是把文本变为可计算的序列，对预测或标注定义模型和目标，并在相同输入上比较输出。MIT 侧重统计训练与语法，CMU 兼顾多种基线和下游任务，Stanford 把神经语言模型和评测放在课程主线上。正文把模型与度量化成可复查的小题，专门翻译、检索和大语言模型各有节点。

## 本轮打开的网址与正文定位

以下均在 2026-11-30 打开。课程入口链接也在上一节。

| 标签 | 读到的位置与取舍 |
| --- | --- |
| NLP-S | Jurafsky 与 Martin 的教材官网注明 2026 年 8 月 19 日稿，目录实见第 2 章 Words and Tokens、第 3 章 N-gram Language Models、第 13 章 Machine Translation、第 18 章 Sequence Labeling for Parts of Speech and Named Entities，及附录 A/B。采用该版定位。[作者目录](https://web.stanford.edu/~jurafsky/slp3/) |
| NLP-H | 附录 A §A.2 的式 (A.4)、(A.5) 给一阶及观测独立假设。§A.3 式 (A.11)、(A.12) 定义前向概率与求和，§A.4 式 (A.14) 和 Figure A.8 显示最大前缀分数，Figure A.9、A.10 显示递推及回溯。讲解定义、推导、例题与前两个误区在这些位置核对。[附录 A](https://web.stanford.edu/~jurafsky/slp3/A.pdf) |
| NLP-L | §18.3 的 Figure 18.7 及前文解释 BIO 标签。§18.6 定义评测，Figure 18.16 后举截短实体的错误计数，分别支撑定义与严格匹配误区。页内中文实体示例为原创。[第 18 章](https://web.stanford.edu/~jurafsky/slp3/18.pdf) |
| NLP-3 | 第 3 章式 (3.14) 前的正文说明普通测试概率随词元数改变，困惑度按词元数归一。平滑和语言模型的读法供 NLP-E02、E03。[第 3 章](https://web.stanford.edu/~jurafsky/slp3/3.pdf) |
| NLP-B | 附录 B §B.1 Naive Bayes Classifiers 显示按类别先验和词条件概率计分，供 NLP-E04 阅读。[附录 B](https://web.stanford.edu/~jurafsky/slp3/B.pdf) |
| NLP-M | 第 3 讲的讲义资源页已打开，正文引用的是课程讲义表的正式讲次。[第 3 讲资源页](https://ocw.mit.edu/courses/6-864-advanced-natural-language-processing-fall-2005/resources/lec3/) |

## 复核

从仓库根目录运行 python docs/content-research/checks/nlp.py。用标准库 Fraction 计算似然、实体和分类度量，整数位置与分组以离散程序复现。边界检查包括单词元路径、非法起始 I 标签与文档族分离。

| 对象 | 复核及结果 |
| --- | --- |
| 讲解例题 | 三列分别是 (9/20,1/10)、(9/400,27/100)、(81/800,27/800)。回溯路径 A,B,A，总分 81/800。八条路径穷举一致，另枚举长度一至四的 30 组观测。 |
| NLP-E01 | 按顺序验证半开区间 (0,2)、(2,3)、(4,5)、(5,6)，四段回切与词元一致。 |
| NLP-E02 | 两行加一概率分母为 6 和 5，两步联合得 3/10。 |
| NLP-E03 | 联合概率 1/64，损失 2、1、3 比特，平均 2，比特底困惑度 4。 |
| NLP-E04 | 两类未归一分数 9/128、3/128，后验 3/4、1/4。 |
| NLP-E05 | AA、AB、BA、BB 依次为 3/40、3/40、1/200、19/200，后者高于局部 A 路线。 |
| NLP-E06 | 第二、第三列前驱分别 (A,A)、(B,B)。长度为一时返回 A 且无前驱。 |
| NLP-E07 | 金标和预测各两跨度，共一项匹配，精确率、召回率、F1 都是 1/2。孤立 I 输入触发错误。 |
| NLP-E08 | 准确率 3/4，S、N 的 F1 分别 1/2、5/6，宏平均 2/3。 |
| NLP-E09 | 含停止词元的完成分数 27/100、9/25，选 B。 |
| NLP-E10 | 检测 R2 的重复族泄漏，改为 R1–R3 训练，R4–R5 测试，组标识无交集。 |
| NLP-E11 | 两候选原文全匹配均为 0，应用预先约定的日期规范化后逐列分数分别为 1 和 2/3。 |
| NLP-E12 | A 的整体、常见、未见、等权是 0.76、0.90、0.20、0.55。B 对应 0.80、0.85、0.60、0.725。 |

## 待核验与图谱

- 本轮采用的链接均已实际打开。另打开 CMU 一般机器学习课程日程作快速比对，未作为 NLP 实现使用。无待核验条目。[初筛入口](https://www.cs.cmu.edu/~mgormley/courses/10601-s20/schedule.html)
- 必要前置为序列模型、概率建模、NLP 语言学基础。页内介绍所有具体计分和跨度规则，未发现图谱关系疑点。
