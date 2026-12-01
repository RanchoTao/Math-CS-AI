# 调和分析（harmonic-analysis）

- 阶段与范围。L5，分析与微分方程学科群。本页集中在圆周、实线、经典傅里叶工具与主值入门，保持既有前置和后续关系。
- 共同核心。Moore 与 MIT 都从部分和及其核进入收敛，使用变平滑的频率权重和近似恒等。Tao 的两份讲义强调从 Fourier 系列到实线酉延拓，再到主值与频率乘子。Krantz 则直接将周期 Hilbert 变换写为离散乘子，让练习能用有限频率核对符号。
- 实现差异。Moore 的 Fejér 平均用 n+1 项，MIT 与 Moore 使用角周期 2π；本页用 𝕋=ℝ/ℤ 和 N 项。Tao 讲义还有局部紧交换群的一般表述和奇异积分的进一步有界性理论，本页只在圆周和一维实线上使用其中的基础工具。Krantz 从复分析与调和共轭延伸周期 Hilbert 变换，本页停在有限频率计算。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [HA-MO · Charles Moore, Lecture Notes in Harmonic Analysis](https://bpb-us-w2.wpmucdn.com/faculty.umaine.edu/dist/1/19/files/2022/08/harmonicanalysis.pdf) | 2026-11-30 | Lecture 8 §8.1 的 Dirichlet 核、频率计数、平方及正弦比公式，Lemma 8.1.3、Theorem 8.1.5 |
| [HA-MIT · MIT 18.103 Fourier Series, part 2](https://ocw.mit.edu/courses/18-103-fourier-analysis-fall-2013/103cd3a958675d9b5c4e405ad8ea77fd_MIT18_103F13_fseries2.pdf) | 2026-11-30 | Lemma 1 Approximate Identity Lemma，近处和远处的误差估计 |
| [HA-FT · Terence Tao, 245C Notes 2](https://terrytao.wordpress.com/2009/04/06/the-fourier-transform/) | 2026-11-30 | Exercise 14 式 (5)，§2 的基和 Parseval 恒等式，§3 式 (8)、(11)、Exercise 41、Theorem 43、Exercise 44 |
| [HA-SI · Terence Tao, 247A Notes 3](https://terrytao.wordpress.com/2026/10/27/247a-notes-3-singular-integral-operators/) | 2026-11-30 | §1 式 (1) 及其后的局部抵消，Proposition 4 与式 (3) |
| [HA-K · Steven G. Krantz, Explorations in Harmonic Analysis](https://www.math.wustl.edu/~sk/books/harmonic.pdf) | 2026-11-30 | §2.1 The Notion of the Hilbert Transform 的圆周乘子展开 |

## 待核验

- 候选教材 Stein 与 Shakarchi 的出版社页面本轮访问超时，未写入页面，也没有据此标注章节。MIT 的旧候选目录路径无法打开，已改用实际核验过的官方讲义正文。 [出版社候选页](https://press.princeton.edu/books/hardcover/9780691113845/fourier-analysis)

## 复核

在仓库根目录运行 `python docs/content-research/checks/harmonic-analysis.py`。脚本用等距一周期求和核对有限傅里叶系数、卷积和范数，用 Simpson 积分独立核对实线变换与局部截断，逐项断言并打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 输入与滤波后在原点分别为 12、13/2，能量 32、81/8，64 个点的核卷积与闭式一致 |
| HA-E01–E03 | 五个非零系数与能量 15/2；全周期 0、短积分 (1+i)/(2π)；圆周卷积和点乘在 0 分别为 10、30 |
| HA-E04–E05 | 核值 4、0、1+√2/2，积分 1；Dirichlet 核负值 −1、积分 1，绝对值积分大于 1 |
| HA-E06–E09 | 矩形频谱 2、4/π、0；支集 [5/2,7/2] 与频谱 −2/π；三角卷积 2、3/2、0、质量 4；高斯零频 1/2 与双侧能量 1/√8 |
| HA-E10–E12 | Hilbert 结果均值 0、能量 25/2；局部截断 −3/(2π)、极限 −2/π；三个平方误差 5/8、5/16、5/64 |

## 图谱关系

本轮未发现须报告的疑似错误。微局部分析和 Langlands 纲领仅用来说明后续范围。
