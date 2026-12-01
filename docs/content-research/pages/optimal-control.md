# 最优控制｜optimal-control

## 来源

下列三套独立教学实现的课程目录、教材与正文均于 2026-11-30（JST）实际打开核对。

| 实现 | 实开地址与侧重 |
| --- | --- |
| Stanford EE363，Stephen Boyd | [课程讲次目录](https://ee363.stanford.edu/archive/lectures.html)、[OCS Lecture 1: Linear quadratic regulator, Discrete-time finite horizon](https://ee363.stanford.edu/archive/lectures/dlqr.pdf)、[OCN Lecture 2: LQR via Lagrange multipliers](https://ee363.stanford.edu/archive/lectures/lqr-lagrange.pdf)。从离散系统及阶段、终端二次代价进入动态规划与矩阵递推，并用不同求解方式对照。 |
| Daniel Liberzon，University of Illinois | [作者教材目录](https://liberzon.csl.illinois.edu/teaching/cvoc/node1.html)与 [OCL Calculus of Variations and Optimal Control Theory 正文](https://liberzon.csl.illinois.edu/teaching/cvoc.pdf)。先把连续最优控制表述为动力学和代价，再分开讲 Pontryagin 原理、HJB 及光滑验证。 |
| MIT，Russ Tedrake | [OCD Underactuated Robotics 第 7 章 Dynamic Programming](https://underactuated.mit.edu/dp.html)与 [OCT 第 8 章 Linear Quadratic Regulators](https://underactuated.mit.edu/lqr.html)。从值函数进入线性二次调节，区分离散与连续时域，再标出输入及状态约束带来的变化。 |

三套实现都从已知动力学和累积代价出发，借后续最优代价把当前决策与未来连起来。Boyd 集中展开离散有限时域的计算，Liberzon 对比连续问题的必要性和充分验证，Tedrake 把离散递推、HJB 与有约束情形放在相邻章节。本页据此保留 Bellman、有限时域 LQR、HJB 和协态条件的共同入门线索。案例只使用数学积分模型、库存与无量纲温差。

## 出处核对

- [OCS] PDF 讲义页 1–2 至 1–5 核对离散动力学、代价三项及两种终点方案，1–14 核对 Value function，1–16 至 1–17 核对剩余代价的递推。[OCL] §3.3.1–3.3.3 区分控制系统、代价泛函和目标集，§5.1.1 从离散问题介绍动态规划。本页以 +∞ 记不可行状态，OC-E01 的库存条件和 OC-E09 的代价由本页编写。
- [OCS] 讲义页 1–20 至 1–23 核对 HJ equation for LQR、Riccati 递推和 linear state feedback。[OCN] 的 LQR as constrained minimization problem 核对整体优化的另一种写法。[OCT] Discrete-time Riccati Equations 的同类公式以零终端权重为例。本页用一般半正定终端权重，约定 K 不吸收反馈负号，逐项证明配方和正定性。
- [OCT] LQR with input and state constraints 核对输入、状态不等式和无约束问题的区别。OC-E04 的温差偏移和 OC-E06 的最后一步边界均为本页设计，分别用一步剩余代价及固定最后输入后的精确最小化核对。
- [OCL] §5.1.2 式 (5.4) 和 §5.1.3 式 (5.10) 给连续 Bellman、HJB；§5.1.4 式 (5.20)–(5.22) 给光滑候选及实现极小的充分性条件。[OCD] The Hamilton-Jacobi-Bellman Equation 对照稳态版本，正文使用依赖时刻的有限时域式。OC-E07 的终端代价和初态为本页编写。
- [OCL] §3.4.2 式 (3.29)、(3.36)–(3.39)、§4.1 及 §5.2 的 (5.25)–(5.27) 核对协态、终点和 Hamilton 条件。原书用最大化记号，本页对协态取负并统一写成最小化 H=ℓ+pᵀf。OC-E08 先解必要条件，再独立用平方差建立全局结论，范围限于所给一维凸问题。
- [OCS] 讲义页 1–6 至 1–7 明分输入与输出成本。OC-E10 给共同评分尺度，OC-E11 证明统一缩放，OC-E12 的矩阵、初态和二维验算由本页编写。

## 复核

运行 python -X utf8 docs/content-research/checks/optimal-control.py。标准库 Fraction 精确运行标量 Riccati、状态转移和代价直算，枚举库存动作、核对约束边界及连续算例的导数和边界值。一般矩阵配方、约束极小值和 HJB 的充分性由正文的代数与积分论证支撑。拟登记的 C01–C11 预检及单页 JSON schema 均通过。

| 项目 | 实跑结果 |
| --- | --- |
| 主推导与例子 | 从 p₂=2 反推 p₁=7/6、p₀=59/52，两个增益为 7/26、1/3。终点温差 2/13，总代价 236/13，对照零输入 22。 |
| OC-E01 | 末步值为 +∞、4、1，枚举出两条成本 5 的序列 (1,2)、(2,1)。 |
| OC-E02 | 单步输入 −4/3，终点 2/3，成本 56/3。 |
| OC-E03 | 消元的 Hessian 行列式为 26，求出的驻点与两步 Riccati 结果完全相同。 |
| OC-E04 | 扰动后温差 37/26，开环、反馈末端分别 21/52、37/156，追加代价 1/12。 |
| OC-E05 | 三步 p₀=503/444，输入和状态逐项复算，末端 4/111，代价 2012/111。 |
| OC-E06 | 最优输入 (−7/5,−1/4)，最优代价 201/80。单纯裁剪多出 529/405；有限有理网格和解析消元同判。 |
| OC-E07 | P(0)=2/3，多个有理时刻上逐项复核 P′=P² 及 HJB 等号。最优输入 −2、末端 1、代价 6。 |
| OC-E08 | p=−3，输入和末端同为 3/2，总代价 3，配方下界在该点达到。 |
| OC-E09 | 软罚结果为 (−2,1,12)，硬端点结果为 (−3,0,18)。 |
| OC-E10 | 两套输入能量 4、1，终端平方误差 1、4。各自目标值 15、21，共同评分 15、18。 |
| OC-E11 | 同倍放大后 k 不变，p₀=177/52，总代价 708/13。 |
| OC-E12 | H=4，K=(1/4,1/2)，调节输入 −1，末端 (1,0)，矩阵与直接代价均为 2。 |

## 待解决

- 正文无待核验项。Tavily 返回 432 后改用上述作者和大学入口直接阅读原文。
- 未发现图谱疑点。控制理论提供动态模型与反馈，最优化提供二次目标和约束；模型预测控制承接有限时域优化，进一步处理滚动求解与在线可行性。连续内容限定在基本方程和可精确计算的小模型。
