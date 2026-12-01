# 解析数论审核记录

## 来源

- [AN1] 2026-11-30（JST）实开 MIT 18.785 讲义，核对 Lecture 16 §16.1 的 ζ 定义、Theorem 16.2 欧拉乘积和 Theorem 16.3 延拓，并核对 §16.2 的加权计数和 Theorem 16.6。[MIT OCW 讲义](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_full_lec.pdf)
- [AN2] 2026-11-30（JST）实开 Harvard Math 229 的欧拉乘积讲义 PDF，核对开头 Theorem、式 (1)–(2) 及证明里的绝对收敛与几何展开。[Harvard 讲义](https://abel.math.harvard.edu/~elkies/M229.26/euler.pdf)
- [AN3] 2026-11-30（JST）实开 Harvard Math 229 的特征标讲义 PDF，核对第 1 页 χ₄ 的分段定义、完全乘性式 (2) 与 L 级数欧拉乘积式 (3)，以及第 2 页的成对分组。[Harvard 讲义](https://abel.math.harvard.edu/~elkies/M229.26/dirichlet.pdf)
- [AN4] 2026-11-30（JST）实开 Terence Tao 的 254A Notes 1，核对 §1 卷积定义、§2 式 (20)、§3 的 μ∗1=ε、式 (30) 与 Remark 22。[教师讲义](https://terrytao.wordpress.com/2014/11/23/254a-notes-1-elementary-multiplicative-number-theory/comment-page-2/)
- [AN5] 2026-11-30（JST）实开 254A Notes 4，核对 §1 式 (3) 的精确筛、筛余定义和 Exercise 9 的截断权。[教师讲义](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)
- [AN6] 2026-11-30（JST）实开 Kiran Kedlaya 的 MIT 18.785 L 函数讲义，核对 §§1–2 的特征标和乘积、Theorem 2 的非主特征标证明。[教师讲义](https://kskedlaya.org/18.785/lfunc.pdf)
- [AN7] 2026-11-30（JST）实开 Kedlaya 的素数定理讲义，核对 §2 Theorem 1 证明中的 Abel 分部求和与 ζ 延拓。[教师讲义](https://kskedlaya.org/18.785/pnt.pdf)

三套独立课程实现都借助算术函数或素数乘积连接整数数据与分析。Harvard 先用生成函数从素分解走向模 4 的特征标，MIT 从复域收敛和加权计数进入素数定理，Tao 的 254A 聚焦卷积恒等式和筛的权重。本页交汇于绝对收敛、有限筛计数与可核算的素数幂权重，保留延拓的证明边界。

## 出处核对

- 用 [AN1] §16.1 和 [AN2] 的欧拉乘积定理审查 Re s>1 内的极限操作。[AN2] 式 (2) 展开素数乘积，主例把同一几何展开限制在三素数。
- [AN4] 式 (20)、(30) 和得到反演的卷积恒等式构成对数导数推导。对任意紧子集单独控制逐项求导。算术系数还在 1 至 200 上逐项交叉验证。
- [AN6] 澄清主与非主特征标的边界。[AN3] 支持模 4 的具体算例。[AN5] 精确筛保留 1，本页另外剔除筛余合数并加回被筛素数。
- [AN7] Theorem 1 的证明明确使用 Abel 分部求和。AN-E05 的级数差延拓由 [AN1] Theorem 16.3 校正，解析给出紧子集一致收敛的论证。

## 复核

运行 `python docs/content-research/checks/analytic-number-theory.py`。使用标准库整数、分数、合同类穷举与对数积分计算。对数和值优先用乘积中的整数复核。

- 主例为 25/16，最小遗漏整数 7，上界 83/48，180 处系数为 log 180。
- AN-E01–E05 分别确认算术四元组、φ(105)=48、加权和 2、尾界 1/16 与约 0.235786795、延拓级数头两项 7/12。
- AN-E06–E07 核对 χ₄ 的模 4 乘法表与部分和 1、1、0，局部积 15/16，交错误差区间 76/105 至 263/315。
- AN-E08–E09 枚举得到筛余 17 与 23，前者的 1、49 需剔除，后者的两阶容斥界分别是 3、24。
- AN-E10–E12 核对素数计数 9，权重的整数积 223092870 和 120，阶乘恒等式，以及 x=16 的分段积分与边界项相加等于 6。

## 待解决

待核验条目无。未发现需要报告的图谱关系疑点。
