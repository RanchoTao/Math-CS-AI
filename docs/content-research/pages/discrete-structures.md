# 基础离散结构审核记录

页面为 `content/pages/discrete-structures.json`，采用标准 v2，状态为 `draft`。本轮于 2026-11-29（东京）打开以下六个入页 URL，阅读编号处的原始正文，并独立复查 HTTPS GET，六个地址均返回 200。它们属于三套独立教材体系。

## 来源

- DSTR1，Oscar Levin《Discrete Mathematics: An Open Introduction》第 4 版 §2.6。核对定义 2.6.10、2.6.14、2.6.18、2.6.21，Example 2.6.23，从关系到划分及还原的定理 2.6.24。 [Relations and Graphs](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html)
- DSTR2，同书 §2.1。核对定义 2.1.2 对图、无向边及顶点的约定，以及图和度数的基本练习。 [Problems and Definitions](https://discrete.openmathbooks.org/dmoi4/sec_gt-intro.html)
- DSTR3，同书 §2.2。核对开头的 connected、acyclic 条件，唯一简单路径的命题 2.2.3、森林的推论 2.2.4，以及 Rooted Trees 小节对父点和换根的说明。 [Trees](https://discrete.openmathbooks.org/dmoi4/sec_trees.html)
- DSTR4，MIT 6.042J 课程版《Mathematics for Computer Science》。核对 §9.6.3 定义 9.6.12–9.6.13、§9.8 定义 9.8.1、§9.10 的等价类和定理 9.10.4。核对目录和正文中的 §11.1 Vertex Adjacency and Degrees、§11.8 Simple Walks、§11.9 Connectivity 及 §11.10 Forests & Trees。 [MIT OpenCourseWare 课程教材 PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf)
- DSTR5，Doerr–Levasseur《Applied Discrete Structures》§6.3。核对 §6.3.2 Partial Orderings 中的反对称、极值元和 Hasse 图，Figure 6.3.6–6.3.9 的图间转换，以及 §6.3.3 Equivalence Relations。 [Properties of Relations](https://faculty.uml.edu/klevasseur/ads/s-properties-of-relations.html)
- DSTR6，同书 §10.1。核对 §10.1.2、定义 10.1.8 Forest 和定理 10.1.11 的树的等价条件。 [What Is a Tree?](https://faculty.uml.edu/klevasseur/ads/s-what-is-a-tree.html)

另外打开了 Levin 的版本入口、Doerr–Levasseur 的作者门户与课程教材目录，用于交叉核对版本、署名和章节组织。 [Levin 第 4 版入口](https://discrete.openmathbooks.org/dmoi4.html) · [Applied Discrete Structures 作者门户](https://discretemath.org/index.html) · [UMass Lowell 教材目录](https://faculty.uml.edu/klevasseur/ads/ads.html)

### 三套实施体系的共同内容和取舍

- Levin 把无向图、树和关系放在同一章，通过例子、图示和待证明命题来回切换。尤其清楚地陈述等价关系和划分的往返关系。
- MIT 把偏序与有向关系编入第 9 章，把无向邻接、游走、连通性和树放在第 11 章。非严格偏序、严格偏序区分明确，等价类划分的结论留有单独练习。
- Doerr–Levasseur 以有序对性质解释各种关系，以哈斯图压缩偏序比较。树单独按连通性、无环与路径的等价条件整理。

共同核心是从关系的性质导出等价类或偏序，从图的邻接和路径导出连通性与树。本页保留有限小例子中的集合操作、图示与证明，选用非严格偏序约定。算法、谱图方法、数论例子和形式逻辑的系统处理均留到相应节点。

## 出处核对

| 教学部分 | 原文定位与核对结果 |
| --- | --- |
| 直觉 | DSTR1 §2.6 把关系性质、同类与同块联系起来；纸样、尺寸与走廊叙述为自编。 |
| 定义「等价关系」 | DSTR1 §2.6 定义 2.6.10 给出关系性质，定义 2.6.14 取自反、对称、传递。 |
| 定义「等价类与划分」 | DSTR1 §2.6 Equivalence Classes and Partitions 小节定义 2.6.18、2.6.21，核对类和非空、互不相交、覆盖的块。 |
| 定义「偏序」 | DSTR4 §9.6.3 定义 9.6.12–9.6.13 取反对称、传递、自反；§9.8 的定义 9.8.1 要求不同元素也可比才为全序。 |
| 定义「无向简单图」 | DSTR2 §2.1 Definition 2.1.2 的边是顶点集中的两个元素的子集。页面把有限、无环边、无重边写明。 |
| 定义「树」 | DSTR3 §2.2 的 connected、acyclic 条件及命题 2.2.3。页内明确限制为非空有限图。 |
| 推导「等价关系与划分可以相互还原」 | DSTR1 §2.6 Equivalence Classes and Partitions 定理 2.6.24 明示双向结论和来回恢复。页面补列共有元素、两次包含及同一块传递的推导。 |
| 纸样例子 | DSTR1 §2.6 Example 2.6.23 给出从块恢复关系，定理 2.6.24 给出反向。标签、分组计数和逐行核对均为本项目编写。 |
| 误区 1 | DSTR1 定理 2.6.24 保证共享元素的两等价类不能作为不同块保留。 |
| 误区 2、3 | DSTR5 §6.3.2 与 Figure 6.3.6–6.3.9 解释哈斯图省略自反对及能沿链恢复的边。 |
| 误区 4 | DSTR3 §2.2 的树的定义和命题 2.2.3 要求连通、无环；以三角形作自编反例。 |

## 复核

在仓库根目录运行 `python docs/content-research/checks/discrete-structures.py`。用 Python 标准库枚举有限有序对、覆盖关系与图上简单路径，不依赖浮点计算；各证明按声明条件独立检查。

| 部分 | 验证与结果 |
| --- | --- |
| 双向推导 | 检查有共有元的类双向包含及同块关系的传递性。额外枚举 3 元集合上的 512 个二元关系，得到 5 个等价关系，均由类构成划分、恢复后等于原关系。这是小规模抽查。 |
| 纸样例 | 逐对比较双标签，得到 acf、bd、e、g 四块。按原顺序的行计数为 3、2、3、2、1、3、1，合计 15。 |
| DSTR-E01 | 7 个对，自反、反对称、传递成立；缺 (v,u) 使对称失败。 |
| DSTR-E02 | 枚举原有及可补对，须同时加入 (p,r)、(r,p)，得到 9 对；单补任一对不能成为等价关系。 |
| DSTR-E03 | 由标签枚举得到 acf、be、dg 三类，组内有序对共 17。 |
| DSTR-E04 | 块内逐对展开，P 有 9 对，Q 共享 c 并使 a 与 b 的合成对缺失。 |
| DSTR-E05 | 由包含关系过滤所有含中间点的严格对，验证五条覆盖及极值元；{a} 与 {b,c} 互不可比。 |
| DSTR-E06 | 四个覆盖对添四个上行两步对和五个自反对，共 13。计算每点上下方集合，验证 p、q 极小、s、t 极大，无最小或最大。 |
| DSTR-E07 | 度序列 2、2、3、2、1、0，和 10，边数 5，F 孤立。 |
| DSTR-E08 | 枚举不重复顶点的 A 到 E 路径，仅 ACDE 和 ABCDE，边数 3、4；ABCA 为长 3 的环，ABACDE 为长 5 的游走。 |
| DSTR-E09 | 用任意点间简单路径复核可达关系，类为 ABCDE 和 F，全部 26 对。 |
| DSTR-E10 | 原图无环且连通，c 到 f 只能走 cbdf。直接加 cf 后得到 6 条边且有环；先删 bd 得 abc、def 两块，再加 cf 恢复五边树。 |
| DSTR-E11 | 检查 6 顶点 5 边的反例存在两个分量且有环，删 ac 后两分量都无环，共 4 边。 |
| DSTR-E12 | 对每个根枚举到各点的路径。根 a 深度 0、1、2、2、3、3，b 的父点为 a；根 e 深度 3、2、3、1、0、2，b 的父点为 d。 |

## 待解决

- 没有待核验的入页条目。MIT PDF 的一次直连遇到 TLS 握手中断，重试返回 200 且正文无误。
- 图谱仅列集合与映射为必要前置。本文由有序对、原像、包含关系起步，关系性质、图和树在页内定义，未采用算法或定理专项课程作为隐含前置。未发现需报告的图谱边疑点。
- M1–M5 的作者核对结果见上。M6 的维护者抽查待完成。
