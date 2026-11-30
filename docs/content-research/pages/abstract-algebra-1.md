# 抽象代数 I：群论｜abstract-algebra-1

## 来源

下列一手内容于 2026-11-30（JST）在本轮实际打开并核对。MIT 课程、Milne 讲义与 Conrad 讲义是三套独立实现。Conrad 的两份讲义合计为同一套。

| 实现 | 链接与主要侧重 |
| --- | --- |
| [AAM] MIT 18.703 Modern Algebra（Spring 2013） | [讲义目录](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/pages/lecture-notes/)将群、子群、陪集、循环群、置换、同态和商群排在前半，后面分讲 Sylow 和群作用。重点核对第 8、9、13、23 讲。 |
| [AAJ] J. S. Milne《Group Theory》 | [作者版本页](https://www.jmilne.org/math/CourseNotes/gt.html)及[当前 PDF](https://www.jmilne.org/math/CourseNotes/GT.pdf)。原本用于较高阶段，适配时只取第 1 章的公理、子群、整除条件和同态，以及第 4–5 章的基本群作用和 Sylow 片段。强调把基本命题集中讲清再进入结构定理。 |
| [AAK]、[AAS] Keith Conrad 群论讲义 | [作者讲义目录](https://kconrad.math.uconn.edu/blurbs/)、[Group Actions](https://kconrad.math.uconn.edu/blurbs/grouptheory/gpaction.pdf)、[The Sylow Theorems](https://kconrad.math.uconn.edu/blurbs/grouptheory/sylowpf.pdf)。通过同一群对多种集合的作用组织例子，区分稳定子、作用核和共轭。Sylow 讲义单列存在、共轭和计数结果。 |

三套实现的共同主干是群与子群、陪集与正规性、同态与商、群作用和 Sylow 定理。MIT 的材料适合按主题找初学例子，Milne 给出紧凑的命题体系，Conrad 对同一个定理配多种作用。页面选择群作用的陪集双射为完整推导，并用矩阵、剩余类和有限置换分别检验其余主题。

## 出处核对

- “群与子群”核对 [AAJ] 第 1 章 Definition 1.1 与 Subgroups。结合律、两侧单位元及两侧逆元均保留。Lagrange 的误区核对 Theorem 1.26 与 1.30 的部分逆定理讨论。
- “左陪集、正规子群与商群”与第一条误区核对 MIT 第 9 讲的代表元问题和 Theorem 9.1。实际打开[第 9 讲资源页](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/resources/mit18_703s13_pra_l_9/)和[第 9 讲 PDF](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/ecdbd211f736b3ac92379dea05b34491_MIT18_703S13_pra_l_9.pdf)。
- “群同态、核与像”核对 [AAJ] Theorem 1.45 的核、像及诱导同构。也打开 MIT [第 8 讲资源页](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/resources/mit18_703s13_pra_l_8/)和[第 8 讲 PDF](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/fd33efba1e39ed8ca373aed383caa3e0_MIT18_703S13_pra_l_8.pdf)核对同态与核的术语。
- “左群作用、轨道与稳定子”、主讲推导、例子以及稳定子和轨道大小的两个误区，分别核对 [AAK] Definition 1.3、Theorems 1.7、3.16。Theorem 3.16(b)–(c) 明确包含稳定子为子群、左陪集与轨道点对应和轨道公式。例题改用有序对的作用，并自行检验非正规性。MIT [第 23 讲资源页](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/resources/mit18_703s13_pra_l_23/)及[第 23 讲 PDF](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/96221ce2d5b1077b3e5d3c5e08c88afe_MIT18_703S13_pra_l_23.pdf)的 Definitions 23.1–23.2 进一步核对作用和轨道。
- “Sylow p-子群”核对 [AAS] §1 Introduction 中 Theorems 1.7–1.9。MIT [第 13 讲资源页](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/resources/mit18_703s13_pra_l_13/)与[第 13 讲 PDF](https://ocw.mit.edu/courses/18-703-modern-algebra-spring-2013/4d34fe81d3457ac23f455f7d53360075_MIT18_703S13_pra_l_13.pdf)中 Theorem 13.3 和后续唯一性说明用于交叉核对，算例及 992 阶分支计数独立编写。

## 复核

运行 `python -X utf8 docs/content-research/checks/abstract-algebra-1.py`。矩阵和剩余类用整数计算，置换用每个点的像表示后穷举复合。群的普遍结论在正文给出证明，有限案例用程序复现。

| 项目 | 复核结果 |
| --- | --- |
| 主讲例 | 枚举 24 个置换，得到 12 个有序对，每对恰出现两次。稳定子为 {e,(24)}，且 (12) 将 (24) 共轭到稳定子之外的 (14)。 |
| AA1-E01 | 矩阵乘积 A₋₃A₅=A₂，四次幂 A₂⁴=A₈，A₅ 与 A₋₅ 相乘为单位矩阵。 |
| AA1-E02 | 模 18 的正倍数 12、6、0，阶为 3。生成子群 {0,6,12}，6x=0 的解为六个 3 的倍数剩余类。 |
| AA1-E03 | 逐坐标复合得到 (123) 与 (142)，逆置换是 (143)。 |
| AA1-E04 | 枚举得到 e、(23)、(13) 对应的三个左陪集，各有两个元素。H(23) 与 (23)H 不同。 |
| AA1-E05 | 穷举全部输入与输入对，验证代表元不变及保加法。核 {0,4,8}，像 {0,2,4,6}，四个陪集，剩余类 7 对应 6。 |
| AA1-E06 | 两组代表元都得到 {1,6,11}。模 15 的商有五个陪集。 |
| AA1-E07 | 枚举全部共轭，得到六个换位，四个置换固定 (14)。 |
| AA1-E08 | 遍历模 6 与模 3 的元素核对复合。三个点的轨道均为全体，稳定子与作用的核均为 {0,3}，5 将 2 送到 1。 |
| AA1-E09 | 用整除和余数筛选，153 阶群的两个所求 Sylow 子群数均为 1。 |
| AA1-E10 | 31-子群个数的候选为 1、32。第二种分支覆盖 960 个非单位元，其余 32 个元素构成唯一的 Sylow 2-子群。 |
| AA1-E11 | 枚举 S₅ 的 120 个置换，从 24 个阶 5 元素构造 6 个子群，枚举固定点及其余四点的配对得到 15 个不同的八阶稳定子。 |
| AA1-E12 | 枚举 S₃ 作用于三个陪集，(12) 对应 (BC)，(23) 对应 (AB)。全部乘积与复合一致，像有 6 个，核平凡。 |
| 项目 | 同一对号码的无序轨道大小为 6，稳定子阶为 4，乘积 24。(13) 固定无序对而移动有序对。 |

## 待解决

- 页面无待核验条目。候选 Judson 教材的[作者站首页](https://abstract.ups.edu/)和[在线目录](https://abstract.ups.edu/aata/aata.html)本次均返回 502，未引用。
- 未发现图谱关系疑点。矩阵群例子直接使用线性代数，双射和反例直接使用数学证明。正文以群论作界，涉及环与域、Galois 理论和表示论的句子仅说明已经存在的应用方向。
