# 数值线性代数审核记录

本页为 L4 标准 v2 草稿。主例、线性系统、特征方向、精度试验与稀疏模式均由本项目构造。记录的是标准库可重复的算术与槽位口径。

## 来源

2026-11-30（东京）逐一打开所引原文。Cornell CS 3220、MIT 18.335J 和 Driscoll/Braun 的《Fundamentals of Numerical Computation》是三套独立实施。三套共同分析矩阵结构、误差及稳定计算的关系。Cornell 用薄 QR 与条件分析引出最小二乘的两个敏感因素。MIT 用不同教材阅读与讲次分别呈现分解、特征值迭代和共轭梯度。FNC 将条件数、稀疏存储、特征值方向和有限精度分别落到可运行算例。

- [NL-C] David Bindel 的 Cornell CS 3220 Spring 2012 Lecture 11。核对 Least squares: a geometric view 的正交投影与 QR 求解、Sensitivity and conditioning 的 κ(A)=κ(R₁)=√κ(AᵀA) 与所讨论的投影角度，以及 Ill-conditioned problems 的奇异值诊断。[Cornell 教师讲义](https://www.cs.cornell.edu/~bindel/class/cs3220-s12/notes/lec11.pdf)
- [NL-F] FNC 的 Conditioning of linear systems。核对 §2.8 Definition 2.8.1、§2.8.2 Definition 2.8.2 和式 (2.8.9)–(2.8.11) 对右端后向误差的陈述。[FNC 条件数](https://fncbook.com/condition-number/)
- [NL-L] MIT 18.335J Spring 2019 Week 5。核对 Lecture 13 Summary 的 PA=LU 以及部分选主元与有限精度限制，Lecture 14 Summary 的 Cholesky 正定条件与利用带状结构。[MIT Week 5](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-5/)
- [NL-Q] MIT 18.335J Week 6。核对 Lecture 16 的归一幂迭代、未移位 A→RQ 和相似改写，以及 Lecture 17 的移位与 Rayleigh 商。[MIT Week 6](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-6/)
- [NL-P] FNC 的 Power iteration。核对 §8.2.1 的特征展开、§8.2.2 Definition 8.2.2 的归一和 Rayleigh 商、§8.2.3 Theorem 8.2.1 的主方向假设。[FNC 幂迭代](https://fncbook.com/power/)
- [NL-S] FNC 的 Sparsity and structure。核对开头的结构零与非零三元组，§8.1.1 的存储、乘法、填充与矩阵幂示例。[FNC 稀疏结构](https://fncbook.com/structure-1/)
- [NL-G] FNC 的 MINRES and conjugate gradients。核对 §8.6.3 的 Hermitian 正定约束和条件数对界的影响。[FNC 共轭梯度](https://fncbook.com/minrescg/)
- [NL-I] MIT 18.335J Week 8。核对 Lecture 21 的 Hermitian 正定问题与迭代推导、Lecture 22 的三项递推和精确算术限制。[MIT Week 8](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-8/)
- 其余打开的材料用于对照。FNC 法方程 §3.2 Theorem 3.2.4，MIT 官方 Resource Index 和 Week 2 Lecture 5，以及 Shewchuk 入门讲义目录中 §8 和 Appendix B2。[FNC 法方程](https://fncbook.com/normaleqns/) · [MIT 目录](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/resource-index/) · [MIT Week 2](https://ocw.mit.edu/courses/18-335j-introduction-to-numerical-methods-spring-2019/pages/week-2/) · [Shewchuk 教师讲义](https://www.cs.cmu.edu/~quake-papers/painless-conjugate-gradient.pdf)

## 出处核对

- 定义和误区将固定方阵的右端后向误差 [NL-F] 与矩形最小二乘 [NL-C] 分开。主推导按薄 SVD 和 QR 的 Gram 等式推得条件数，二进制舍入用本项目选择的矩阵演示。
- 幂迭代要求初值在主特征方向存在非零分量，报告角度或商须明示算例环境。稀疏值、索引和偏移槽位分别计数。有限精度试验不测实际硬件吞吐。
- [NL-G] 与 [NL-I] 支撑共轭梯度适用范围和精确算术条件。NL-E10 的矩阵、轨迹与精确有理数比较为本项目构造。

## 复核

运行 `python -X utf8 docs/content-research/checks/numerical-linear-algebra.py`。使用 Fraction 确认精确算术、Decimal 算谱条件数、struct 将 Gram 的逐元素结果转换到 binary32，并通过 Python binary64 验证加法顺序。

| 项目 | 已复核结果 |
| --- | --- |
| 主例 | x=(1,1)，r=(0,0,3)，Aᵀr=0。精确 Gram 行列式 1/67,108,864，binary32 后各条目均 1，行列式 0。谱条件数约 16,384.00006104，平方约 268,435,458.0000。 |
| NL-E01 | 相对残差 1/1000，前向相对误差 1，条件数 1000，上界 1。 |
| NL-E02 | L 的消元乘子 1/4，U 对角 (4,5/2)，前代 y=(8,5)，解 (1,2)。 |
| NL-E03 | LLᵀ=[[9,6],[6,13]]，行列式 81，y=(7,6) 与 x=(1,2)。 |
| NL-E04 | 系数 5/9、1/9，残差 (2/9,−2/9,1/9)，平方范数 1/9，与两列正交。 |
| NL-E05 | 精确 (2,5)，截断 (2,0)，原矩阵残差 (0,1)，近似矩阵误差 1/5。 |
| NL-E06 | Gram 对角 (4,1/16)，κ₂(A)、κ₂(Gram)、κ₂(R) 分别 8、64、8。 |
| NL-E07 | 最小范数解 (3/5,6/5)，平方范数 9/5。 |
| NL-E08 | 精确和 3/4，两种 binary64 分组分别 0 和 3/4。 |
| NL-E09 | 两次幂乘 (25,4)，分量比 4/25，Rayleigh 商 3157/641，备选初值给 2。 |
| NL-E10 | α=1/4，x₁=(1/4,1/2)，r₁=(−1/2,1/4)，β=1/16；第二步解 (1/11,7/11) 并得零残差。 |
| NL-E11 | 新系数 (63/64,65/64)，无穷范数放大比 8192，残差保持。 |
| NL-E12 | 偏移 [0,2,5,8,11,14,16]，16 个非零，36 个稠密槽，稠密等于 CSR 的 (2,−3,4,−5,6,−3)。 |
| 项目样例 | ε 指数 8、11、12、13、16 的舍入 Gram 秩为 2、2、1、1、1。6 阶和 24 阶的值/列索引/行偏移槽数量分别 (16,16,7)、(70,70,25)。 |

## 待解决

- 采用来源均打开并核对位置，无待核验项。必要前置为线性代数与数值分析，直接后续为高性能计算与几何处理。未发现需要报告的图谱关系疑点。
