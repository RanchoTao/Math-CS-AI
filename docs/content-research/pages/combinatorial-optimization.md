# 组合优化审核记录

## 来源

- [CO-S] 2026-11-30（JST）实开 Schrijver 的《A Course in Combinatorial Optimization》教学 PDF。核对第 3 章二分匹配，第 4 章 §4.3 对流与割的定义、Proposition 1、Corollary 4.5b、§§4.4–4.5 的增广，§4.7 的固定流值最小费用定义，以及 §8.2 Theorem 8.1、§8.3 的二分关联矩阵与三角图对照。[教学版 PDF](https://www-users.cse.umn.edu/~reiner/Classes/Schrijver2004.pdf)
- [CO-M] 2026-11-30（JST）实开 Goemans 的 MIT 18.433 拟阵讲义，核对 §1 的独立公理、§4 Theorem 4.2 的加性权重贪心。另打开课程页、OCW 的资料目录与 Flow Duality and Algorithms PDF 作范围对照。[拟阵讲义](https://math.mit.edu/~goemans/18433S13/matroid-notes.pdf) [课程页](https://math.mit.edu/~goemans/18433S13/18433.html) [OCW 讲次目录](https://ocw.mit.edu/courses/18-433-combinatorial-optimization-fall-2003/pages/lecture-notes/) [流讲次资源页](https://ocw.mit.edu/courses/18-433-combinatorial-optimization-fall-2003/resources/l78/) [流讲义 PDF](https://ocw.mit.edu/courses/18-433-combinatorial-optimization-fall-2003/4b4c870ffce7acfcc3f1d1dc1e757e98_l78.pdf)
- [CO-C] 2026-11-30（JST）实开 Cornell ORIE 6334 第 23 讲，核对 §1 Definitions 1–2 的次模等价定义、§2 Algorithm 1、Lemma 2 和 Theorem 1 的差距缩减。[Cornell 讲义](https://people.orie.cornell.edu/dpw/orie6334/lecture23.pdf)
- [CO-V] 2026-11-30（JST）实开 Stanford CS369P Lecture 16，核对 §3.1 Theorem 2 与归纳证明，以及其前对加性拟阵贪心的说明。另打开 EPFL 的课程安排作横向对照。[Stanford 讲义](https://theory.stanford.edu/~jvondrak/CS369P/lec16.pdf) [EPFL 课程](https://www.epfl.ch/labs/disopt/teaching/page-135674-en-html/coopt16/)

Schrijver 用算法和多面体证明精确最优性。MIT 的实现组织了匹配、网络流与拟阵独立性。Cornell 与 Stanford 用次模函数说明有基数预算时的贪心下界。共同的学习动作是先核对约束和可行性，再选用割、对偶、交换或差距缩减建立保证。

## 出处核对

- [CO-S] 的割上界和增广算法支持可达集证明。主例用自拟小网络，让反向撤回成为最后一步的必要操作。其输出另外用原弧守恒和割容量检查。
- [CO-S] §8.2 的全幺模结论用的是整数右端和顶点；度松弛的三角反例保留半整数结果。CO-E07 用直接线性对偶证书。
- [CO-M] 的贪心定理用于加性权重和拟阵；[CO-C]、[CO-V] 的近似证明用于单调次模目标及基数预算。CO-E11 独立比较给定数据的比值和一般下界。

## 复核

运行 `python docs/content-research/checks/combinatorial-optimization.py`。标准库分数、图搜索、精确子集枚举和割枚举复核主例与全部题目。

- 主例增广量依次 2、1、1、1，最后一条通过反向残量，流值及割容量都是 5。
- CO-E01–E04 得整数 1 与松弛 3/2、守恒修补后的 3、末路瓶颈 1、四种割容量 5、6、6、5。
- CO-E05–E07 的最小费用为 16，最大二分匹配数为 3，最优指派与对偶值都为 5。
- CO-E08–E10 核对分组拟阵权重 20，反例贪心与最优 7、8，以及覆盖边际 2、1、1。
- CO-E11 的贪心值为 5、最优为 6，一般两步保证 3/4。CO-E12 的 64 个容量配置全部匹配独立的最小割，流值为 0、1、2 的配置数依次为 32、28、4。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
