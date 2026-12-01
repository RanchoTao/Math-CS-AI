# 计算几何审核记录

## 来源

本轮于 2026-11-30（东京时间）实际打开 Maryland CMSC 754、MIT 6.854 和 New Mexico CS 506 三套独立实施。共同核心是输出极点的平面凸包、从半平面构建 Voronoi 单元，再将结构用于查询。Maryland 给出坐标转向、线段事件和 k-d 树的具体步骤。MIT 讨论扫描的摊还代价、范围查询和点定位。New Mexico 强调凸包、Voronoi/Delaunay 和几何对偶。正文选择可用整数或有理数复算的二维任务，并明确近似和退化约定。

- [CG-H] UMD Lecture 2，核对 Basic Definitions、Convex Hull by Plane Sweep、Turning and orientations、Figure 5 以及出入栈分析。2026-11-30。[凸包讲义](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/lect02-hulls.pdf)
- [CG-S] UMD Lecture 4，核对 Plane Sweep 及 Events and Detecting Intersections 的端点、交点和相邻线段。2026-11-30。[线段相交讲义](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/lect04-intersection.pdf)
- [CG-V] UMD Lecture 10，核对第 1 页开单元与闭包、Figure 1 的半空间交、Figure 3 的最近站与顶点。2026-11-30。[Voronoi 讲义](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/lect10-vor.pdf)
- [CG-D] UMD Lecture 11，核对第 1 页 Voronoi 对偶、Circumcircle property、Empty circle property。讲义开头的一处一般位置文字写作 no four sites are collinear，正文的无四点共圆条件用 [CG-U] §1.3.1 核对。2026-11-30。[Delaunay 讲义](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/lect11-delaun-prop.pdf)
- [CG-K] UMD Lecture 14，核对第 2 页 Orthogonal Range Queries 与第 6 页 range-count 的不交、包含与递归三分支。2026-11-30。[k-d 树讲义](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/lect14-kd-tree.pdf)
- [CG-M] MIT 6.854，核对 Convex Hull by Sweep Line、Segment intersections 与 Voronoi Diagram 下的无界单元、点定位。2026-11-30。[讲义](https://courses.csail.mit.edu/6.854/20/Notes/n27-geometry.html)
- [CG-U] New Mexico CS 506，核对 §1.1 开半平面论证、§1.2 的查询、§1.3 Theorem 1 与 Theorem 3，以及 §1.3.1 的共圆条件。2026-11-30。[Voronoi 与 Delaunay 讲义](https://cs.unm.edu/~saia/classes/506-s26/lec/lec-VoronoiDelaunayandHulls.pdf)
- 另实际打开 UMD 课程讲义列表和合集开头、UNM 课程主题和作者的凸包讲义。位置引文采用单课版本。UNM 的 Voronoi PDF 标题页保留 S’ 2020 字样，2026 年课程页重新列出它。2026-11-30。[UMD 讲义列表](https://www.cs.umd.edu/class/fall2021/cmsc754/lectures.html) · [合集](https://www.cs.umd.edu/class/fall2021/cmsc754/Lects/cmsc754-fall-2021-lects.pdf) · [UNM 课程页](https://cs.unm.edu/~saia/classes/506-s26/) · [UNM 凸包讲义](https://cs.unm.edu/~saia/classes/506-s26/lec/lec-convex-hull.pdf)

## 出处核对

- 转向、凸包和点序误区均定位 [CG-H] 的 Basic Definitions、Turning and orientations 与 Figure 5。扫描规定在普通实现上补充重复点和全共线的处理。
- 闭单元定义与主例用 [CG-V] 开单元之后的闭包解释、Figure 1 和 Figure 3。主证明参考 [CG-U] §1.1，展开平方换成闭半平面，凸性用任意两点的凸组合直接说明。
- 两站等距误区对应 [CG-U] §1.3 Theorem 1 的第三站反例。无界单元对应 [CG-M] Voronoi Diagram 定义列表。
- Delaunay 空圆定位 [CG-D] 第 1 页并用 [CG-U] 修正一般位置的共圆条件。范围查询定义与部分相交误区对应 [CG-K] 第 2 页与第 6 页。

## 复核

运行 `python docs/content-research/checks/computational-geometry.py`。除明确的浮点实验外，所有算例均用整数或 Fraction。

- 主例 A 的两约束为 12x≤36、8y≤16。并列点 (3,2) 的三平方距离为 13，两查询最近站为 A、B。穷举 2,916 组站对和查询，平方距离与半平面比较完全一致。
- CG-E01 转向 9、−3、0，交换前两点后取负。CG-E02 双方转向为 (15,−21)、(−16,20)，精确交点 (8/3,7/3)。CG-E03 逆时针极点为 (−2,0)、(0,−1)、(3,0)、(2,2)、(0,3)，并穷举各边支撑性。CG-E04 两个极点且面积 0。CG-E05 粗上界 4096，由逐入栈和弹栈计数复核。
- CG-E06 A 的单元为 x≤1 且 y≤3，三站等距平方 13。CG-E07 检查射线端点 −3/2、上侧与下侧，最近索引集合符合证明。CG-E08 两条对角线的两种剖分均用同一半径平方 2 的空圆。
- CG-E09 盒策略依次剪枝、整棵、继续；后盒报告 (3,1)、(4,2)。CG-E10 距离平方下界 13、5、10，仅第一盒裁剪。CG-E11 三次查询分别保留 [A,B]、[C]、[A]。CG-E12 三种计算的转向为 1、0、1，向上浮点间距 2。
- 项目以独立支撑线枚举核对 511 个非空格点子集的凸包，并对 128 个固定种子查询逐项比较范围和最近站索引输出。

## 待核验

- 引用的讲义均可阅。UMD 教师旧目录 404，另有合集的搜索请求超时，正文定位均改用已读单课 PDF。[旧目录](https://www.cs.umd.edu/~mount/754/)
- Illinois 几何讲义目录停在浏览验证，另一个 MIT OCW 课程候选路由无法访问，均未引用。[Illinois 候选](https://jeffe.cs.illinois.edu/teaching/compgeom/) · [MIT OCW 候选](https://ocw.mit.edu/courses/6-850-geometric-computing-fall-2012/)

## 图谱与边界

- L4，必要前置为算法设计与分析和解析几何，无直接后续。二维算法使用精确符号、边界并列和明示的退化输入。未发现图谱关系疑点。
