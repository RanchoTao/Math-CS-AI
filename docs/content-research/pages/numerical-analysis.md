# 数值分析审核记录

## 来源

本轮实际打开日期为 2026-11-30（东京时间）。MIT 18.330、Patrick Walls 的 Mathematical Python 与 Driscoll、Braun 的《Fundamentals of Numerical Computation》是三套独立教学实现。共同核心是从函数及数据确定近似任务，并对数值步骤或误差做检查。MIT 将求根、插值、数值微积分列为同一课程主线，Walls 用可运行算法及绝对误差界讲二分，FNC 从条件与稳定性入手，再推导 Newton 和求积。正文的二分归纳、数值和习题自编。

- [NA-W] Mathematical Python 的 Bisection Method，读过逐轮 procedure、介值定理前提与 Absolute Error 的 Theorem。2026-11-30。[作者讲义](https://patrickwalls.github.io/mathematicalpython/root-finding/bisection/)
- [NA-M] MIT 18.330 课程原主页及 Syllabus，核对 root finding、interpolation、numerical calculus、integration 的课程范围。2026-11-30。[课纲](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/pages/syllabus/) · [课程主页](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/)
- [NA-C] FNC Problems and conditioning，核对绝对、相对变化定义及 (1.2.6) 的标量相对条件数。2026-11-30。[原文](https://fncbook.com/conditioning/)
- [NA-S] FNC Stability，核对首段与 Example 1.4.1 区分算法误差和问题敏感性。2026-11-30。[原文](https://fncbook.com/stability/)
- [NA-N] FNC Newton’s method，核对切线说明、更新及 Definition 4.3.2 后的局部条件讨论。2026-11-30。[原文](https://fncbook.com/newton/)
- [NA-I] FNC Numerical integration，核对 Definition 5.6.2、Truncation error、Simpson 式 (5.6.14) 与 Exercise 5.6.4 的二次插值说明。2026-11-30。[原文](https://fncbook.com/integration/)
- 另打开 FNC 作者总目录与 Cornell CS 4220 / MATH 4260 课程页作范围对照。2026-11-30。[FNC](https://fncbook.com/) · [Cornell](https://www.cs.cornell.edu/courses/cs4220/2025sp/)

## 出处核对

- 「绝对和相对误差」「条件数」与真值为零的误区对应 [NA-C] 的相对变化及 (1.2.6)。正文以真值误差代替扰动术语，分母约定一致。
- 「数值稳定性」和病态误区对应 [NA-S] 开头及 Example 1.4.1；本页改用平方根例子演示计算相消。
- 「二分法」、主推导与例题对应 [NA-W] Bisection Method 和 Absolute Error。正文区分做最后一次检测时的中点与缩完的区间中点，各数值自编。
- 小残差误区的位移反例用本页例子展示，与 [NA-W] 的区间界相比较。Newton 误区对应 [NA-N] 的迭代与局部条件，导数为零的反例自编。

## 复核

运行 `python docs/content-research/checks/numerical-analysis.py`。使用 Fraction 做精确计算，用 Decimal 的 75 位精度对照双精度舍入。

- 主例函数值依次为 15/8、13/64、−231/512、−565/4096，最终区间 [19/16,5/4]，中点 39/32，边界 1/32。另检查 24 种二分深度的宽度与反号条件。
- NA-E01 绝对误差 2/5，相对 1/40。NA-E02 直接结果为 0，改写约 5×10⁻¹⁷，并与高精度一致。
- NA-E03 输入与输出变化 1/200、1/101，有限放大比 200/101，条件数 2。NA-E04 位置误差 3，残差 −3×10⁻⁶。
- NA-E05 区间 [17/8,9/4]，中点 35/16，误差上界 1/16。NA-E06 迭代 9/4、161/72，末残差 1/5184。
- NA-E07 用 Lagrange 形式交叉复算 P=2x²+1，P(1)=3；NA-E08 三结点一致但 Q(1)=1。
- NA-E09 梯形、Simpson 各 3、8/3，误差 1/3、0；NA-E10 梯形结果 5/16、17/64，误差比 4。
- NA-E11 前向差商 21/10、201/100，中心差商均 2。NA-E12 八步界 1/256，Newton 在原点导数为 0。
- 项目额外实跑端点与中点恰好是根时的提前返回。

## 待核验

- 正文无待核验项。Walls 的旧 UBC 路由、FNC 两个猜测的地址、MIT calendar 候选打不开，正文改用上列可读的作者页与正式课纲。[UBC 旧候选](https://www.math.ubc.ca/~pwalls/math-python/roots-optimization/bisection/) · [FNC 求根候选](https://fncbook.com/rootfinding/) · [FNC 求积候选](https://fncbook.com/quadrature/) · [MIT Calendar 候选](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/pages/calendar/)

## 图谱与边界

- L3，必要前置微积分、线性代数、实分析 I。正文只要求介值定理、导数、积分及初等方程。
- 大规模数值线性代数、科学计算和应用专题留给后续。无疑似图谱关系错误。
