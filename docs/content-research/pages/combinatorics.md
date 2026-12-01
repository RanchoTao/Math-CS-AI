# 组合数学｜combinatorics

## 来源

以下一手页面和位置均于 2026-11-30（JST）实际打开。三套独立教学实现涵盖整门组合数学、枚举和递推，以及设计专题。

| 来源 | 链接与侧重 |
| --- | --- |
| [CMM] Joy Morris《Combinatorics》 | [作者主页与章目](https://www.cs.uleth.ca/~morris/Combinatorics/Combinatorics.html)、[University of Lethbridge 开放教材 PDF](https://opentext.uleth.ca/PDF/Combinatorics.pdf)。从双射、递推和生成函数到一般容斥，设计篇则给出区组的定义、双重计数和必要条件。 |
| [CMK] Mitch Keller、William T. Trotter《Applied Combinatorics》 | [作者网站](https://appliedcombinatorics.org/appcomb/)、[教材目录](https://appliedcombinatorics.org/book/app-comb.html)、[§7.2 一般容斥](https://appliedcombinatorics.org/book/s_inclusion-exclusion_statement.html)、[§8.2 分配问题](https://appliedcombinatorics.org/book/s_genfunction_distributions.html)、[§9.6 递推](https://appliedcombinatorics.org/book/s_recurrence_genfunction.html)。教材源于 Georgia Tech 的 MATH 3012，侧重用各因子描述个别约束，并对比直接计数。 |
| [CMH] Harvard Math 165 | [Combinatorial Designs and Groups 讲义](https://people.math.harvard.edu/~elkies/M165.24/notes.html)。按点、区组和覆盖数量定义设计，再用双重计数得到必满足的整除和关联等式。课程会继续进入更高阶的设计结构，本文采用定义与基本参数部分。 |

另对照 MIT 18.314 Combinatorial Analysis（Fall 2014）的[课程首页](https://ocw.mit.edu/courses/18-314-combinatorial-analysis-fall-2014/)、[大纲](https://ocw.mit.edu/courses/18-314-combinatorial-analysis-fall-2014/pages/syllabus/)和[课表](https://ocw.mit.edu/courses/18-314-combinatorial-analysis-fall-2014/pages/calendar/)。课表第 12–14 次课列出筛法接普通生成函数的教学安排。四份材料都用可核对的结果对象组织不同数法。Morris 同时覆盖枚举与区组，Keller、Trotter 强调受限分配与递推，Harvard 专门研究区组中的成对条件。

## 出处核对

- “普通生成函数与取系数”与形式变量的误区核对 [CMM] §7.1、Definition 7.1.1 及后面乘以 1−x 的逐项运算。运算使用系数，无需给变量赋实数。
- “乘积卷积”与相同次数的误区核对 [CMK] §8.2 Example 8.4 中乘积的系数，以及多个因子选择贡献同一个指数的演示。
- “一般容斥”核对 [CMM] §10.2 Theorem 10.2.5 的有限集合公式及其补集应用。另读 [CMK] §7.2 对应公式。
- “平衡不完全区组设计”核对 [CMH] Definition 1.1、Proposition 1.4、Corollary 1.6。单点和点对条件的误区对应 Definition 1.1 后的对比段。点–区组计数同时对照 [CMM] §17.1 Definition 17.1.5、Theorem 17.1.7。
- 主讲推导对照 [CMK] §8.2 Examples 8.4–8.5 的因子法、有限几何和与第 7 章容斥的联系。本文独立推导一般不同上限的带符号系数表达。四个上限与总量均独立编写，参照 [CMM] §7.3 的选量建模。
- 必要条件的误区核对 [CMM] §17.1 Theorem 17.1.9 和 Example 17.1.10，后者给出满足整数条件却不存在的例子。本页另用区组相交证明给出 CM-E09。递推与恒等式章节的课外阅读位置核过 [CMK] §9.6、[CMM] §8.3 和 Theorem 4.2.1。

## 复核

运行 `python -X utf8 docs/content-research/checks/combinatorics.py`。程序使用整数或有理数，将取系数、容斥和直接枚举互相对照，并逐点、逐对核验区组。

| 项目 | 复核结果 |
| --- | --- |
| 主讲 | 无上限为 120，四个单条件贡献 35、35、20、1，两条件的非零贡献 4、1、1。总数 35，乘积卷积与四元组直接枚举也得 35。 |
| CM-E01 | 下界位移后余量 4。直接筛选三元组与二项系数均得 15。 |
| CM-E02 | 三类选择恰得三个三元组，分别是 (1,4,0)、(2,0,3)、(0,2,3)。 |
| CM-E03 | 对有限结果检验一次或多次违例的带符号相消。串的分层贡献为 1024、729、96、1，交替和与直接枚举均为 390。 |
| CM-E04 | 容斥计数 21−10−3−1=7，按第一容器拆开是 3+4。总量 9 时为 0。 |
| CM-E05 | 递推前七项 1、2、5、12、29、70、169。乘以生成函数分母后，只留下常数 1。按长片个数拆开得 64、80、24、1。 |
| CM-E06 | 卷积五项 15、80、90、24、1，和为 210，与直接组合数相同。 |
| CM-E07 | 多个 n 的两种计法一致。n=6 的五项 30、120、180、120、30，总计 480。 |
| CM-E08 | 第一组参数要求 r=6、b=15，点对关联总数 90。第二组要求 r=8/3，违反整数条件。 |
| CM-E09 | 整数候选 r=3、b=8，点对总数均为 120。结构条件却要求 12≤7，由此排除。 |
| CM-E10 | 模 3 网格有 12 条互异的线，每点计数 4，任意点对计数 1。两个指定区组的第三点分别为 (1,0) 和 (1,1)。 |
| CM-E11 | 每点计数 3，点对次数 0、1、2 各有 7 对，合计 21。所选两对的计数为 2 和 0。 |
| CM-E12 | 系数列表 [1,3,5,6,5,3,1]，和为 24。次数 7 无可行向量。 |
| 项目 | 删除 y=0 区组后剩 11 块。三点各出现 3 次，其余六点各出现 4 次，恰好删除块内三对不再出现，其余 33 对计数 1。 |

## 待解决

- 页面无待核验条目。Morris 的[同版网页入口](https://www.cs.uleth.ca/~morris/Combinatorics/html/)与 Keller、Trotter 的[导航入口](https://appliedcombinatorics.org/book/)未提取到正文，改用可直接读取的 PDF 或教材章节。另尝试 [Georgia Tech 托管 PDF](https://people.math.gatech.edu/~trotter/book.pdf)和 [MIT lecture-notes 路径](https://ocw.mit.edu/courses/18-314-combinatorial-analysis-fall-2014/pages/lecture-notes/)，前者超出工具容量，后者无法访问。上述地址未纳入正文。
- [CMK] §8.1 的[章节页面](https://appliedcombinatorics.org/book/s_genfunction_intro.html)能载入页面元数据，进一步定位时出现安全检查。乘积公式的出处使用已经读取正文的 §8.2。
- 未发现图谱疑点。初等组合计数和数学证明支撑入口题以及后续容斥、双射和构造。模 3 算术在题内给出，区组参数从双重计数推导，二者均不引入新的必要前置。
