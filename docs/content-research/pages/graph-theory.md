# 图论审核记录

## 来源

- [GT1] Lehman、Leighton、Meyer 的 MIT 6.042J 教材《Mathematics for Computer Science》。2026-11-30（JST）实开，核对 §11.1–11.2 的度数与 Lemma 11.2.1、§11.5 Definition 11.5.3 与 Hall 定理 11.5.4、§11.7 Theorem 11.7.3 的最大度上界、§11.8–11.9 的路和分量、Theorem 11.9.3 的奇圈判据与 Lemma 11.9.6 的桥判据、§11.10 的树和生成树、Problem 11.44 的连通图欧拉回路。[MIT 教材](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf)
- [GT2] Oscar Levin《Discrete Mathematics: An Open Introduction》第 4 版。2026-11-30（JST）实开作者版 PDF、章节索引与相应 HTML。核对 §2.1 图与诱导子图、§2.2 Definitions 2.2.1、2.2.6、Proposition 2.2.2 与 Theorem 2.2.7、§2.4 基于度数奇偶的欧拉迹、§2.5 色数和 Theorem 2.5.4、§2.7 的匹配与 Hall。[PDF](https://discrete.openmathbooks.org/pdfs/dmoi4.pdf) [作者发布页](https://discrete.openmathbooks.org/dmoi4.html) [第 2 章索引](https://discrete.openmathbooks.org/dmoi4/ch_graphtheory.html) [基本定义](https://discrete.openmathbooks.org/dmoi4/sec_gt-intro.html) [树](https://discrete.openmathbooks.org/dmoi4/sec_trees.html) [欧拉迹](https://discrete.openmathbooks.org/dmoi4/sec_gt-paths.html) [染色](https://discrete.openmathbooks.org/dmoi4/sec_coloring.html) [匹配](https://discrete.openmathbooks.org/dmoi4/sec_matchings.html)
- [GT3] Keller、Trotter《Applied Combinatorics》。2026-11-30（JST）实开作者站及书中 §14.2，核对最大匹配问题、Figure 14.6 前的增广及 Theorem 14.7 Hall’s Theorem。这里只用图与配对内容。[作者站](https://appliedcombinatorics.org/appcomb/) [第 14.2 节](https://www.appliedcombinatorics.org/book/s_flowapplications_bip-match.html)
- [GT4] Cornell CS 5220 秋季 2024 课件。2026-11-30（JST）实开 Maximal matching 小节，核对极大匹配不能直接再加入边的定义。[Cornell 课件](https://www.cs.cornell.edu/courses/cs5220/2024fa/slides/18-partition.html)

MIT、Levin 与 Keller、Trotter 三套独立教学实现都用有限顶点与边建模、以匹配讨论共享候选限制。MIT 侧重定理和证明，Levin 从图定义、树、欧拉迹推进到染色和匹配，Keller、Trotter 在配对中展示增广作为构造方法并给出 Hall 判据。本页保持有限简单无向图，沿连通与树、二部匹配、颜色分配安排证明练习。

## 出处核对

- 简单图、诱导子图和度数核对 [GT2] §2.1 和 [GT1] §11.1–11.2。连接及分量核对 [GT1] Definitions 11.9.1–11.9.2。割边核对 Lemma 11.9.6，独立用删顶点后分量数增多定义割点。
- 树和生成树核对 [GT2] Definitions 2.2.1、2.2.6 与 Theorem 2.2.7。树的唯一路核对 Proposition 2.2.2。森林边数把每个分量的 nᵢ−1 相加。二染色充要条件核对 [GT1] Theorem 11.9.3，GT-E04 另写奇圈反例。
- [GT1] Definition 11.5.3 确认匹配、覆盖与完美匹配。极大与最大采用 [GT4] 及 [GT3] 对应的术语，GT-E05 给出不能单加一条边、却可经增广变大的匹配。增广实例在 [GT3] Figure 14.6 前。
- Hall 定理核对 [GT1] Theorem 11.5.4、[GT3] Theorem 14.7。单点删除判据由正文双向推出，逆向明确 R 非空，并先得 N(S) 非空再选择删除点。展示工具的邻集与四个重新分配方案为本项目编写。
- 色数下界、上界分别核对 [GT2] Theorem 2.5.4 与 [GT1] Theorem 11.7.3。GT-E09 对每个点直接验证已着色邻居的颜色；GT-E08 与 GT-E10 的图及计数由本项目编写。
- 欧拉迹核对 [GT2] §2.4.2。[GT1] Problem 11.44 明确陈述连通条件，正文在给判据时同时要求连通且有边。逐边复核 GT-E11 的闭迹与开迹。

## 复核

运行 `python -X utf8 docs/content-research/checks/graph-theory.py`。以顶点和无序端点对存图，分别使用遍历、真值枚举、候选积和逐边回查复核。

- 推导与正文例题。枚举左右各有 3、4 个固定顶点的 4096 个二部边集。逐个比较所有非空左子集有余量与分别删去四个右点后都能覆盖左部，1009 图满足两条件，其余均不满足。另核对空左部情况。例题的非空左子集余量依序为 1、1、1、1、2、1、1。四次删除的全部覆盖方案依序为 `(2,3,4)`、`(1,3,4)`、`(1,2,4)`、`(1,2,3)`。
- GT-E01。输出度数 3、2、4、2、2、1，和 14，七条边。诱导边 ac、ce、ef，构成三边的 a-c-e-f 路。
- GT-E02。逐边删除找不到桥。逐点删除只有 c 使图分成 ab 与 def 两部。
- GT-E03。原生成树和换边后的图都有六点、五边、一个分量。b 至 e 最短路线分别为 b-a-c-e 和 b-c-e，添加 bc 闭合 b-a-c。
- GT-E04。二色两部为 aceh 与 bdfg。补边后枚举所有二色尝试都失败，同时逐边验证 c-d-e-h-g-c 为五边圈。
- GT-E05。初匹配不能直接添边。增广核对 cq、aq、ap 的交替次序，结果为 ap、br、cq，最大边数 3。
- GT-E06。S={a,b,c} 的邻集余量为 −1，完整覆盖数 0，穷举最大匹配值 3。
- GT-E07。三种原覆盖为 `(1,2,3)`、`(1,2,4)`、`(1,3,4)`，只有删 1 后无覆盖。
- GT-E08。枚举确认 χ=4、Δ=6、最大团大小 3，并逐边核实纸面四色。
- GT-E09。运行两种贪心顺序，依次得 `(1,1,2,2,3,3,1)`、`(1,1,1,2,2,2,2)`。一色不成立且二色可行。
- GT-E10。枚举共 18 个正常点染色。固定 a、b、c 为 1、2、3 时，(d,e) 可取 `(1,2)`、`(1,3)`、`(2,3)`。
- GT-E11。两条迹的边数为 7 与 6，逐边匹配原图与删边图，删边后奇度点仅 a、b。
- GT-E12。森林七边三分量，逐个尝试单边证实不够。指定两条边令十点九边连通，额外一边形成 2-3-4-9-2 四边圈。

## 待解决

- 页面所列出处均已实开，待维护者抽查。同日查看作者 Diestel 的电子版预览及 Keller、Trotter 的教材导言用于备选。另开 Applied Combinatorics 染色一节时得到访问检查页，正文采用实开核对的 MIT §11.7 和 Levin §2.5。[Diestel 预览](https://diestel-graph-theory.com/basic.html) [Applied Combinatorics 导言](https://www.appliedcombinatorics.org/book/s_intro_intro.html) [染色候选地址](https://appliedcombinatorics.org/book/s_graphs_color.html)
- 图谱未见须报告的关系疑点。必要前置为基础离散结构与数学证明。正文覆盖小图结构、匹配和染色，不向极值图论、带权优化及图学习引入额外要求。
