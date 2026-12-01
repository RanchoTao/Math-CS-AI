# 常微分方程审核记录

## 来源

本轮实际打开日期 2026-11-30（东京时间）。比较 MIT 18.03SC、Paul Dawkins 的 Differential Equations 课程讲义和 Jiří Lebl 的独立教材。三者均从一阶方程进入，给出积分因子、常系数二阶方程和线性系统。MIT 以几何法、工程模型和相图分单元，Dawkins 以解法和例题组织课堂，Lebl 在一阶就分开叙述局部存在性、有限发散与欧拉步进。本页保留初值、显式解、相图与误差对照，边界留给后续节点。主推导基于教材定积分公式按给定初值重新推导，例题数值与练习原创。

- [OD-M] MIT 18.03SC Differential Equations，核对 Unit I 的 Geometric Methods、Numerical Methods、Integrating Factors，Unit II 的 Characteristic Equation 和 Unit IV 的 Matrix Methods、Phase Portraits。2026-11-30。[课程原页](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/) · [积分因子讲次](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/solution-by-integrating-factors/)
- [OD-P] Paul Dawkins 本人课程讲义目录，核对一阶、二阶和系统的讲义主题及 Euler’s Method、Phase Plane 的目录说明。另打开欧拉法讲义的直达页。2026-11-30。[课程原页](https://tutorial.math.lamar.edu/Classes/DE/DE.aspx) · [欧拉法讲义](https://tutorial.math.lamar.edu/Classes/DE/EulersMethod.aspx)
- [OD-L] Lebl 教材总目录，核对 §0.2–0.3、§1.3、§1.6–1.7、§2.2、§3.1.3、§3.4.2；另实开自治方程和前向欧拉两节。2026-11-30。[作者教材](https://www.jirka.org/diffyqs/html/diffyqs.html) · [§1.6](https://www.jirka.org/diffyqs/html/auteq_section.html) · [§1.7](https://www.jirka.org/diffyqs/html/numer_section.html)
- [OD-I] Lebl §1.4，核对式 (1.3) 的形式、乘积导数、Example 1.4.1、式 (1.4) 和 Remark 1.4.1。2026-11-30。[原文](https://www.jirka.org/diffyqs/html/intfactor_section.html)
- [OD-U] Lebl §1.2，核对斜率场、§1.2.2 的 Theorem 1.2.1、其前的非唯一示例和其后的有限时间发散。2026-11-30。[原文](https://www.jirka.org/diffyqs/html/slopefields_section.html)
- [OD-V] Lebl §3.5，核对二维向量场中的 solution curve、状态轨道和时间方向。2026-11-30。[原文](https://www.jirka.org/diffyqs/html/sec_twodimaut.html)

## 出处核对

- 定义「初值问题」「局部存在唯一性」及两项局部唯一性误区，对应 [OD-U] §1.2.2 Theorem 1.2.1 及前后例子。
- 定义「积分因子」对应 [OD-I] §1.4 式 (1.3) 后的乘积导数。完整推导对应定积分公式 (1.4) 和 Remark 1.4.1。正文取特定的 μ(t₀)=1 形式，并分别说明解的构造和唯一性。
- 主例和初值误区对应 [OD-I] Example 1.4.1 与 Remark 1.4.1，例题的衰减、输入和时刻均另造。
- 定义「相平面」和时间坐标误区对应 [OD-V] §3.5 开头的向量场与 Figure 3.5–3.7 的轨迹及方向。状态常值条件由 x′=F(x) 直接代回。

## 复核

运行 `python docs/content-research/checks/ode.py`。脚本用 Fraction 检查有理值、用指数项求导和矩阵乘法检查方程，并在三角函数和绝对误差处用标准库浮点复核。

- 主例 y(0)=3、y′(0)=−5、y(ln 2)=1。用 eᵗ 的 5 个有理正值复核微分方程残差。
- OD-E01 阶数为 2、1、2；第一式线性非齐次，第二式非线性，第三式线性齐次。
- OD-E02 值为 4，另查零分支；OD-E03 值为 9/5，代回四个有理时刻。
- OD-E04 用 11 个整数时刻检查零解与立方解，确认相同初值和不同曲线；证明确切用 |t³|²ᐟ³=t²。
- OD-E05 极点 1/2，值 y(1/4)=2；OD-E06 平衡点 0、3，三段方向负、正、负。
- OD-E07 两指数系数 2、1，终值 65/4；OD-E08 在 t=π/4 时 y=3，相变量不变量为 36。
- OD-E09 速度 (−1,−1)；OD-E10 矩阵复算特征对及初值，终点 (17/4,7/2)。
- OD-E11 位置 (1/2,1/4)，验证 v=2x³ 和两个状态坐标均递减。
- OD-E12 前向欧拉估值 1/4、81/256，误差约 0.117879、0.051473。
- 项目精确轨迹的三个点为 (3,0)、(17/4,7/2)、(129/16,63/8)，四档数值误差依次下降，脚本打印误差商。

## 待核验

- 正文无待核验项。Dawkins 相平面直达讲义首次只返回外围目录，重试超时。本页引用可读取的课程目录作交叉比对，精确的相平面定义与例证转用已实开教材 §3.5。[直达候选](https://tutorial.math.lamar.edu/Classes/DE/PhasePlane.aspx)

## 图谱与边界

- L2，依赖微积分和线性代数。只用一元微积分、初等线性代数及程序中明确给出的步进公式。
- 状态轨道与初值延续可作为动力系统、控制理论、神经微分方程和随机微分方程的基础。正文仅处理确定性模型，没有调整前置或后续。无疑似图谱关系错误。
