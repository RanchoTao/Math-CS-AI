# 变分法审核记录

## 来源

- [CV-L] 2026-11-30（JST）实开 Liberzon 教材 §2.3.1，核对式 (2.14)–(2.18)、Lemma 2.1、extremals 条件。也打开目录定位相关章。[正文章节](https://liberzon.csl.illinois.edu/teaching/cvoc/node28.html) [教材目录](https://liberzon.csl.illinois.edu/teaching/cvoc/)
- [CV-B] 2026-11-30（JST）实开 Liberzon §2.3.5，核对固定横坐标、端点高度自由时的边界项。[可变端点](https://liberzon.csl.illinois.edu/teaching/cvoc/node32.html)
- [CV-I] 2026-11-30（JST）实开 Liberzon §2.5.1，核对积分等式约束及乘子引入。练习另明确本页使用的乘子符号。[积分约束](https://liberzon.csl.illinois.edu/teaching/cvoc/node38.html)
- [CV-S] 2026-11-30（JST）实开 Thomas Schmidt《Calculus of Variations》。核对 §2.1 直接法、§2.2 凸梯度例、§2.3 零边界 Poincaré 估计、§2.4 唯一性和 §3.1 的一阶变分命题、凸情形充分性与 Euler 方程弱表达。[Hamburg 讲义](https://www.math.uni-hamburg.de/home/schmidt/lectures/CalcVar.pdf)
- [CV-R] 2026-11-30（JST）实开 Filip Rindler 的 Warwick MA4G6 讲义。核对 §2.1 Theorems 2.1、2.3 的强制性与弱下半连续性。[Warwick 讲义](https://warwick.ac.uk/fac/sci/maths/people/staff/filip_rindler/cov_ln.pdf)
- 2026-11-30（JST）实开 Jeff Calder《The Calculus of Variations》作额外课程范围对照，页面精确出处使用上述独立材料。[UMN 教师讲义](https://www-users.cse.umn.edu/~jwcalder/CalculusOfVariations.pdf)

Liberzon 用经典变分法推出微分方程、自然条件与乘子。Schmidt 将充分性和存在性拓展到 Sobolev 允许类，Rindler 将弱紧性与弱下半连续性的角色抽象化。本页以一维二次泛函连接三套实现，再用边界层和分段导数检验条件。

## 出处核对

- [CV-L] 的固定端推导用了紧支撑测试，右端自由时独立检查边界项，分别给出两种允许方向。
- 主例由 [CV-S] §3.1 支持弱驻点形式，能量展开和具体荷载由本页独立给出。CV-E07 另用 [CV-R] 的直接法验证同一问题的存在性。
- CV-E09 用强制性失效的序列说明边界约束为何在只控 L² 时不能保留。CV-E12 用分段积分检验全区间弱式。正文保留了相关定理的函数空间条件。

## 复核

运行 `python docs/content-research/checks/calculus-of-variations.py`。标准库 Fractions 逐项计算多项式、分段积分和三对角系统。

- 主例两种积分均得 61/180，能量 −61/360，端点及方程合格。
- CV-E01–E05 分别得 11/60、4、−3/2、−2/3 和 6，CV-E05 的积分与乘子为 1 和 12。
- CV-E06–E09 核对二阶变分 −1/15、荷载平方范数 13/3、Poincaré 常数 1/4 和代表比 1/10，以及多组 n 的边界层值 1/(3n)。
- CV-E10 对驻点、帐篷和半幅帐篷的能量分别得到 1、0、9/16。CV-E11 解得三个内部节点 3/16、1/4、3/16，三行残差均为零，离散和连续能量差 1/96。CV-E12 两半的弱式量合计 1/2。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
