# 算法设计与分析｜algorithm-design

## 来源

实际打开并核对日期为 2026-11-30（JST）。四套独立实现为下表中的 MIT 课程、Stanford 课程、Erickson 教材与 Dasgupta、Papadimitriou、Vazirani 教材。Berkeley 的 CS 170 课表交叉检查了后一本教材的教学安排，同一本书的两章与 Berkeley 书目不重复计数。

| 实现 | 本次打开的页面 | 稳定核心和实现侧重 |
| --- | --- | --- |
| MIT 6.006 Introduction to Algorithms，Spring 2020 | [课程首页](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)、[讲义目录](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/) | 从基础结构进入排序、无权图与带权路径，再把递归方案视作子问题依赖图。第 9、13、15 讲分别支持 BFS、Dijkstra 和动态规划及 DAG 路径。 |
| Stanford CS 161 Design and Analysis of Algorithms，Summer 2020 | [课程讲次](https://web.stanford.edu/class/archive/cs/cs161/cs161.1208/lectures.html)、[Greedy Algorithms](https://web.stanford.edu/class/archive/cs/cs161/cs161.1208/Handouts/lecture12-greedy.pdf) | 讲次包括图路径、动态规划、贪心和生成树。活动安排的例子先说明目标和相容性，再证明最早结束的选择可以保留最优性。课程网站列在 Lecture 12，PDF 却沿用 Lecture 14 页眉，因此文章用 PDF 章标题和 Claim 1 定位。 |
| Jeff Erickson《Algorithms》 | [作者教材首页](https://jeffe.cs.illinois.edu/teaching/algorithms/)、[第 3 章](https://jeffe.cs.illinois.edu/teaching/algorithms/book/03-dynprog.pdf) | 开放教材围绕递归、动态规划、贪心和图算法组织。§3.4 先明确递归子问题，再安排存储、依赖顺序和代价，适合核对状态定义和递推。 |
| Dasgupta、Papadimitriou、Vazirani《Algorithms》 | [第 2 章](https://people.eecs.berkeley.edu/~vazirani/algorithms/chap2.pdf)、[第 5 章](https://people.eecs.berkeley.edu/~vazirani/algorithms/chap5.pdf)、[UC Berkeley CS 170 Fall 2025 课表](https://fa25.cs170.org/) | 教材归并节示范分治合并并计代价，贪心章以割性质串起生成树算法。CS 170 课表把分治、图路径、贪心与动态规划排为分开的几个单元。 |

共识可归结为明确规格和代价、拆分可证明的子问题、证明局部选择的安全性、按依赖组合子解，并利用图的权重和拓扑条件选择算法。本页采用分治、交换证明、动态规划、路径和生成树作为大纲。各课程还分别覆盖不同的高级主题，本页把边界收在基础的确定性算法设计。

## 出处核对

- [MIT] 目录确认 Lectures 9、13、15 的入口。另打开三份原讲义，依次是 [Lecture 9](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/)、[Lecture 13](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec13/)、[Lecture 15](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec15/) 的资源页面，以及 [Lecture 9 PDF](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/196a95604877d326c6586e60477b59d4_MIT6_006S20_lec9.pdf)、[Lecture 13 PDF](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/d819e7f4568aced8d5b59e03db6c7b67_MIT6_006S20_lec13.pdf)、[Lecture 15 PDF](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/9eb3e9a51a7b5b60b0f67c2277f8b0ee_MIT6_006S20_lec15.pdf)。Lecture 9 第 3–4 页核对前驱树、不可达约定及分层归纳；Lecture 13 第 1–3 页核对非负边权、松弛流程与固定顶点的正确性；Lecture 15 的 How to Solve a Problem Recursively 和 DAG Shortest Paths 核对状态、转移、求值顺序与拓扑松弛。
- [SCG] PDF §1 第 1–2 页核对活动相容约束、最大数量目标、局部选择的全局保证、Claim 1 的交换和 Greedy-AS 的处理流程。页面定义、推导和例子三个引用分别指向规格、通法与安全首步；等宽区间覆盖命题、数字及见证点证明为本文推导。
- [JEA] §3.4 The Pattern: Smart Recursion 的两阶段流程明确区分递归规格与存储求值，并要求识别依赖和合法的求值顺序，与定义及误区条目逐项相符。
- [DPV2] §2.3 Mergesort 的规格、合并与线性代价支持分治读法。逆序计数的输入和比较次数题是本页的独立扩展。
- [DPV5] §5.1.2 给出割性质及换边论证，§5.1.3 和 §5.1.5 分别说明 Kruskal 与 Prim 如何利用安全边选取。最短路径树的另一目标也对照了 [MIT] Lecture 9 第 3 页。
- 还打开 [Cornell CS 4820 Spring 2024 首页](https://www.cs.cornell.edu/courses/cs4820/2024sp/) 和 [Spring 2019 首页](https://www.cs.cornell.edu/courses/cs4820/2019sp/) 初步比较课程范围。Berkeley 当期站点的 [分治笔记](https://fa25.cs170.org/assets/lec/lec-4.pdf) 与 [贪心笔记](https://fa25.cs170.org/assets/lec/lec-8.pdf) 打开为 PDF，但本次浏览工具未提取文字；这两份笔记没有承担页面中的事实引用。

## 复核

执行 `python -X utf8 docs/content-research/checks/algorithm-design.py`。区间覆盖用左端点子集的穷举作独立判定，逆序对用直接计数，路径和生成树用小规模枚举交叉复核。

| 项目 | 复核结果 |
| --- | --- |
| 主讲示例 | 贪心与穷举均为 3 段，三个起点为 0、5、12。 |
| AG-E01–AG-E03 | 样例 2 段、空输入 0；四个起点相邻距为 4、4、5；第三题样例及零宽边界分别为 3、0、2。 |
| AG-E04–AG-E05 | 左、右、跨段逆序数为 1、2、4，合计 7；平手例有 2 对。归并比较上界 n=8 为 17，递推与闭式在 10 个 2 的幂上相符。 |
| AG-E06–AG-E07 | 贪心 14，穷举最优 18；表为 0、8、13、16、18、22，选下标 0、2、4，空输入为 0 及空下标。 |
| AG-E08–AG-E10 | DAG 距离 0、4、2、−1、2，路径 S→A→C→T；BFS 出队 S,B,A,C,D,T，去 T 的长度为 2，深搜首次为 3，U 不可达；负边反例固定值 2 与真值 1 不同，非负对照得 3。 |
| AG-E11 | 穷举最小生成树总权 8；根 A 的最短路径树总权 9，A、B、C、D 的距离为 0、2、4、7。 |
| AG-E12 与项目 | 严格比较版 3 段，闭区间版 2 段；256 个子集与宽度组合全部通过。项目样例输出 4 段及对应四个起点。 |

## 待解决

- 正文和资源清单没有待核验条目。候选 [Princeton Algorithms, 4th Edition 首页](https://algs4.cs.princeton.edu/home/) 在本次打开时返回 403；Erickson 的[贪心章节](https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf)曾返回 PDF 目录信息，但后续定位访问遇到安全检查页。二者均未纳入资源或出处。
- 没有发现图谱关系疑点。邻接表、计数与归纳均由现有前置支持；本页在正文中交代了递归、复杂度分析及后续算法的教学边界。
