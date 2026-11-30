# 微积分（calculus）v2 审核

- 节点为 L2 一元微积分，必要前置为初等代数、三角学。正文处理极限与连续、求导、定积分与级数入门。多变量求导和积分由多元微积分页处理。
- 2026-11-29（日本时间）逐个打开下列官方资料，核对正文引用的位置。UBC CLP-2 的网页抓取曾超时，随后从同一 UBC URL 下载完整 PDF，用 pdftotext 阅读原书标题页、目录和 §1.1 正文。

## 来源对照

| 教学实现 | 本次实际阅读的位置与取舍 |
| --- | --- |
| MIT OpenCourseWare，David Jerison，18.01SC（2010 年秋） | 课程菜单按微分、微分应用、定积分、积分技巧、无穷过程递进。单元 1A 的第 1–12 讲可交叉核对极限与求导的次序，单元 5B 第 94、95、97–99 讲分别进到无穷级数、比较、幂级数和泰勒级数。MIT 还安排牛顿法、应用概率和极坐标，本页的练习聚焦一元微积分核心。[课程主页](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/) |
| OpenStax，Gilbert Strang、Edwin “Jed” Herman，《Calculus》卷 1–2 | 卷 1 第 2–5 章从极限到积分，卷 2 第 5–6 章分别组织数列、级数与幂级数。卷 1 §5.2–5.3 给出从黎曼和到定积分和基本定理的证明链。该实现还涉及导数与积分的应用和微分方程，可按需要选读。[卷 1 序言](https://openstax.org/books/calculus-volume-1/pages/preface) [卷 2 序言](https://openstax.org/books/calculus-volume-2/pages/preface) |
| UBC，Joel Feldman、Andrew Rechnitzer 和 Elyse Yeager，《CLP-1》《CLP-2》 | UBC 以独立微分卷和积分卷组织。CLP-1 官方入口确认微分卷范围，CLP-2 合订 PDF 的目录确认 §1.1–1.3 的积分定义、性质与基本定理，§1.4 换元、§1.5 曲线面积、§1.7 分部积分、§1.12 广义积分，以及 §3.5–3.6 的幂级数与泰勒级数。CLP-2 还单列求积和应用，页面采用其基本定理与积分技巧的学习次序。[CLP-1 项目目录](https://personal.math.ubc.ca/~CLP/CLP1/) [CLP-2 项目目录](https://personal.math.ubc.ca/~CLP/CLP2/) [CLP-2 原书 PDF](https://personal.math.ubc.ca/~CLP/CLP2/combined_clp_2.pdf) |

三套教学实现相互补充。微分部分采用极限、连续、差商和导数应用的次序。积分部分先建立区间累加，再处理基本定理、换元、分部和端点奇异。级数部分区分部分和、收敛判别和带误差的多项式近似。MIT 的应用讲次、OpenStax 的专题扩展和 UBC 的多余积分技巧作为选读。

## 开过的原文与逐条定位

下表均在 2026-11-29 打开并阅读。参考来源中的课程、教材入口链接也在上一节逐个列出。

| 页面 | 实际核对 |
| --- | --- |
| [OpenStax 卷 1 §5.2](https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral) | Definition and Notation 的式 (5.8) 定义等分黎曼和的极限，Theorem 5.1 给连续性条件，Properties of the Definite Integral 的式 (5.10) 写出反向取限的符号。有限矩形误区引用式 (5.8)，数值出自项目 CAL-E07。 |
| [OpenStax 卷 1 §5.3](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus) | Part 1 式 (5.16) 定义累积函数，Proof 把差商写成积分平均值并取极限。Theorem 5.5 给定积分端点公式。Example 5.18 的解答将基本定理和链式法则合用，Example 5.20 的 Analysis 对照有符号积分和几何面积。页面例子与反例的数据为项目编写。 |
| [OpenStax 卷 2 §5.4](https://openstax.org/books/calculus-volume-2/pages/5-4-comparison-tests) | Comparison Test 区分收敛上界和发散下界，供 CAL-E11 阅读。 |
| [OpenStax 卷 2 §6.3](https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series) | Taylor and Maclaurin Series 下核对多项式系数定义以及余项学习目标，供 CAL-E12 阅读。 |
| [MIT 单元 1A](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/1.-differentiation/part-a-definition-and-basic-rules/) | 逐条看到第 1–3、6–12 讲，另见第 4 讲 Limits and Continuity 与第 5 讲 Discontinuity。 |
| [MIT 单元 4B](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-4-techniques-of-integration/part-b-partial-fractions-integration-by-parts-arc-length-and-surface-area/) | 第 76 讲明确为 Integration by Parts。 |
| [MIT 单元 5B](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-5-exploring-the-infinite/part-b-taylor-series/) | 列表明确第 94 讲 Infinite Series，第 95 讲 Series Comparison，供 CAL-E11 阅读。 |
| [MIT 第 102 讲](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/final-exam/) | Exam Materials 区提供 Final Exam 与 Solutions to Final Exam 两个入口。 |

### 待核验

- [CAL-UBC1 合订 PDF](https://personal.math.ubc.ca/~CLP/CLP1/combined_clp_1.pdf) 与 [CLP-1 分卷教材 PDF](https://personal.math.ubc.ca/~CLP/CLP1/clp_1_dc_text.pdf) 在网页抓取时超时。保留合订 PDF 为待核验条目，无核验日期、具体章号或正文引用。课程建议用已核验的 OpenStax 卷 1 第 2 章。
- [CLP-2 合订 HTML](https://personal.math.ubc.ca/~CLP/CLP2/clp_2_ic/index.html) 未返回可读正文。正文和资源引用的是已核对目录及正文的合订 PDF。

## 复核

运行 python docs/content-research/checks/calculus.py。脚本只用 Python 标准库。分数、求和和多项式结果用精确算术，含根式或超越函数的题同时用中心差分、独立原函数或 Simpson 求积交叉检查。证明题的程序只复核具体值和例子，普遍结论由正文证明。

| 项目 | 结果 |
| --- | --- |
| 讲解例题 | F(2)=55，F′(2)=164，二项展开一次项分别为 192、−32、4。用 Simpson 法交叉核对积分值。 |
| CAL-E01–E04 | 两侧极限为 5，δ=1/20，两次差商分别趋于 0 和出现 (−2,2) 的单侧差异，切线截距 1、斜率 −1。 |
| CAL-E05–E08 | √17−4≈0.1231056256，在 0.1212678125 与 1/8 之间，反例割线斜率为 1/3。极值候选四值为 (1,5,1,5)。黎曼和 n=2 为 13，极限为 6。H(1)=0，H′(1)=√2。 |
| CAL-E09–E12 | 换元分部积分为 1/2，独立 Simpson 值约为 0.5000000011。广义积分为 −1/2，正、负区的几何面积分别为 1/8、5/8，总面积 3/4。望远镜和为 11/6，有限部分和及尾和逐个核对。x=1/8 时三次截断为 51/64，精确函数值为 4/5，误差 1/320。 |
| 两个项目 | 右端点和为 37/4、121/16、433/64、1633/256，误差比依次 25/52、49/100、97/196。m=9 的截断误差统一上界 1/1024，两个检验点的实际误差为 1/1310720 与 1/1536。 |

## 图谱一致性

节点简报给出的两个必要前置覆盖分式化简与弧度三角函数。数列极限、部分和与积分平均值在页内定义或推导，初等代数、三角学以外的内容可由正文引入。未发现具体图谱关系疑点。
