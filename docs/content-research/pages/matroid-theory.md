# 拟阵理论（matroid-theory）

- 阶段与范围。L5，数论与组合。按图谱从线性代数、组合数学开始，处理有限独立系统、图与矩阵例子、秩、最大权基和简单拟阵变换。
- 三套以上实现。Goemans 的 18.433 从独立性公理与贪心进入次模秩和多面体；Oxley 的两份自著材料从回路、图和矩阵解释基本结构，并继续到对偶与次拟阵；Illinois 的 CS 598CSC 把对偶、删缩、加权独立集和基多面体并列。共同核心是先掌握可行子集的增广，再解释为什么线性成本可贪心。Edmonds 的出版方摘要补充秩与线性优化的历史原始材料。
- 主要差异。Goemans 的前缀式证明适合解释权重次序；Oxley 使回路和图操作可见；Illinois 为删缩给出独立性规则。页内选取有限玩具例子，拟阵交和多面体证明留给进阶。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [MD-G · Goemans, 18.433 Matroid Optimization](https://math.mit.edu/~goemans/18433S11/matroid-notes.pdf) | 2026-11-30 | §4.1 独立公理及典型拟阵，§4.2 Theorem 4.2，§4.3 Lemma 4.3、§4.3.1 Definition 4.1，§4.4 证明中的前缀秩 |
| [MD-O · Oxley, Briefly, What Is a Matroid?](https://www.math.lsu.edu/~oxley/matroid_intro_summ.pdf) | 2026-11-30 | Theorem 1.3、Definition 1.4、Definition 2.6、Theorem 3.3 |
| [MD-X · Oxley, What Is a Matroid?](https://www.math.lsu.edu/~oxley/survey4.pdf) | 2026-11-30 | §4 的 Theorem 4.8，§5 的基本回路定义与唯一性 |
| [MD-C · Illinois CS 598CSC Lecture 15](https://courses.grainger.illinois.edu/cs598csc/sp2010/Lectures/Lecture15.pdf) | 2026-11-30 | §1.2 的 Duality、Deletion 与 Contraction |
| [MD-E · Edmonds, Matroids and the Greedy Algorithm](https://link.springer.com/article/10.1007/BF01584082) | 2026-11-30 | 出版社实际可阅的 Abstract，用于秩和线性优化背景 |
| [Charles University NDMI065](https://iuuk.mff.cuni.cz/~pangrac/vyuka/matroid.html) | 2026-11-30 | 第一次打开时见独立集、基、秩和对偶大纲，复查请求超时，未用于正文定位 |
| [Northwestern EECS 495 Lecture 6](https://users.eecs.northwestern.edu/~nickle/combOpt/lec6.pdf) | 2026-11-30 | 实开核对均匀拟阵和向量拟阵的列表，图拟阵基的描述另用 Goemans 和 Oxley |
| [Johns Hopkins AMS 550.666 schedule](https://www.ams.jhu.edu/~abasu9/AMS_550-666/schedule-2015.html) | 2026-11-30 | 查看组合优化课安排，最终正文使用有可定位证明的课程讲义 |

## 待核验

- Edmonds 出版社页面所见为摘要，全文没有用于给定理编号。Charles University 复查原课程入口超时，对页面正文的数学结论没有引用其内容。

## 复核

在仓库根目录运行 `python docs/content-research/checks/matroid-theory.py`。脚本对图用独立的连通分量算法检查无环，对列使用有理数消元，枚举全部小子集。代码核对有限数值例子，公理与普遍定理使用页内证明。

| 项目 | 结果 |
| --- | --- |
| 主例 | 贪心与全量基枚举同为权重 14，前缀秩 (1,2,2,3,3,3) |
| MD-E01–E04 | 均匀拟阵有 11 个独立集、6 个基、4 个回路；列拟阵秩 3、三个基；图拟阵三个回路及八个基；次模严格例 4>2 |
| MD-E05–E08 | 划分基权重 19、子集秩 3；非拟阵贪心 4、最优 5；删除 cd 后只有 bd 可接回；替换三列所得秩 3、2、3 |
| MD-E09–E12 | 路径闭包三边；对偶秩 1、四个回路；负权例的两个最优分数 3、4；删后秩 3、缩后秩 2，各有四个基 |

## 图谱关系

本轮未发现须报告的疑似错误。页面只有示例中的图知识和同群拓展，未把图论写作新增前置。
