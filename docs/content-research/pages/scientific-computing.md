# 科学计算审核记录

## 来源

三套独立教学实现是 MIT 18.303、Driscoll 与 Braun 的 Fundamentals of Numerical Computation、Tyrone Rees 在 Oxford 的 Numerical Solution of Differential Equations。三者都把连续方程的导数替换为离散关系，再从实现和误差解释结果。MIT 从网格过渡到三对角离散拉普拉斯，FNC 同时计算差分精度和浮点误差，Rees 比较时间演化格式并用离散最大值原理检查边界和解值。另读 MIT 18.336 的显式扩散稳定分析、NASA Glenn 的网格和观测核验教程、Knupp 的制造解说明及 Wilson 等的科研计算实践。页面以一维边值问题和基础扩散为例，保留建模、离散、稳定、核验及复算记录的共同流程。

| 来源 | 打开日期（JST） | 核对位置 |
| --- | --- | --- |
| [SC1] [MIT 18.303 秋季 2014 第 3 讲](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-analysis-and-numerics-fall-2014/cb356fd55e96f5d879271582df709f55_MIT18_303F14_Lecture3.pdf) | 2026-11-30 | Lecture 3 开头，网格、样本、中心差分以及一维三对角离散拉普拉斯。 |
| [SC2] [FNC §5.5 Convergence of Finite Differences](https://fncbook.com/fd-converge/) | 2026-11-30 | §5.5.2 Stability，式 (5.5.8) 和例 5.5.4 的截断误差与舍入误差变化。 |
| [SC3] [Tyrone Rees，Oxford 第 15 讲](https://www.numerical.rl.ac.uk/media/people/tyrone-rees/nsde/notes/Lecture15.pdf) | 2026-11-30 | PDF 第 2–3 页 The discrete Maximum principle，从命题的 µ(1−θ)≤1/2 到重写权重，取 θ=0 得显式情形。 |
| [SC4] [NASA Glenn，Examining Spatial (Grid) Convergence](https://www.grc.nasa.gov/www/wind/valid/tutorial/spatconv.html) | 2026-11-30 | Order of Grid Convergence、Asymptotic Range of Convergence、Richardson Extrapolation，核对观测阶和单一误差主项假设。 |
| [SC5] [NASA Glenn，Validation Assessment](https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html) | 2026-11-30 | Validation 和 Validation Assessment Process 关于用途、独立实验比较及测量和模型不确定性。 |
| [SC6] [Wilson 等，Good Enough Practices in Scientific Computing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510) | 2026-11-30 | Software、Keeping track of changes，核对记录依赖、执行方式及可定位版本。 |
| [SC7] [MIT 18.336 春季 2009 第 14 讲](https://ocw.mit.edu/courses/18-336-numerical-methods-for-partial-differential-equations-spring-2009/c7c12accea163007923288875bb42604_MIT18_336S09_lec14.pdf) | 2026-11-30 | PDF 第 1 页 Ex.: Heat equation、FD Scheme、Growth factor 的更新、r 与稳定界。 |
| [SC8] [Patrick Knupp，Code Verification for Phenomenological Modeling and Simulation Software](https://www.nas.nasa.gov/assets/nas/pdf/papers/NASA-TP-2016-219422_and_JANNAF-GL-2016-0001.pdf) | 2026-11-30 | 该章 §§2–3，Code Verification Concepts 的用途边界及 Code Verification Testing Practices 的预定精确解、制造解、网格和阶数核验。 |
| [SC9] [FNC §10.3 Differentiation Matrices](https://fncbook.com/diffmats/) | 2026-11-30 | §10.3.2 Second derivative，定义 10.3.3 及式 (10.3.10) 内部点的三点权重。 |

同日也打开了 [MIT 18.303 课程大纲](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-analysis-and-numerics-fall-2014/pages/syllabus/)、[Rees 课程归档](https://www.numerical.rl.ac.uk/courses/numerical-solution-of-differential-equations/) 和 [第 12 讲推导](https://www.numerical.rl.ac.uk/media/people/tyrone-rees/nsde/notes/Lecture12.pdf)、[FNC §11.2 Method of Lines](https://fncbook.com/methodlines/)、[LeVeque 教材作者目录](https://faculty.washington.edu/rjl/fdmbook/) 与 [NASA Glenn Verification Assessment](https://www.grc.nasa.gov/WWW/wind/valid/tutorial/verassess.html)。这些用于核对讲次、选学边界和验证术语。

## 出处核对

- [SC1]、[SC9] 的离散算子说明支持空间网格、中心差分和三对角内部关系。本页直接指定两个边界值，差分模板只用于内部点。
- 制造解概念来自 [SC8] §3。选 u=x⁴−x、求出二阶差分的缺陷、构造误差校正并证明唯一性都是本项目编写。主例脚本只从网格、边值和右端项求解，再与解析答案逐点对照。
- 残差符号和最大范数采用页面约定。[SC4] 支持由误差与网格间距估计观测阶，在单一误差主项假设下做外推。SC-E05 的分数来自原创观测序列。
- [SC7] 给出显式欧拉的三点更新、r 和稳定界；[SC3] 最大值命题的显式特例给出非负权重。本页由两次数组相减、对各点应用三项加权和，得到相同边界时的最大范数控制。SC-E08 的四点周期序列用具体倍数复算。
- [SC2] §5.5.2 的式 (5.5.8) 及例 5.5.4 支持舍入与截断误差可在不同步长下主导。本页用 Python 双精度环境和精确有理数独立验证两个步长。
- [SC5] 与 [SC8] 分别说明独立观测和代码核验的用途。SC-E12 的观测、阈值与数值完全合成。[SC6] 支持记录版本、依赖和运行步骤。

## 复核

运行 `python -X utf8 docs/content-research/checks/scientific-computing.py`。Python 3.13.9 的本轮运行通过主例和全部 12 题。标准库 `fractions.Fraction` 处理有理数；浮点题另外确认基数 2、有效精度 53 位并用实际 `float` 运行。时间步进为合成一维数据，运算次数来自逐层计数。

| 项目 | 方法与结果 |
| --- | --- |
| 主例与主推导 | 递推加线性校正满足离散方程和两个边界。N=4、8、16 的全部逐点误差等于 h²x(1−x)，中点为 −27/64、−111/256、−447/1024，最大误差为 1/64、1/256、1/1024，两次误差比 4，p=2。 |
| SC-E01 | h=1/4，5 点、3 内点，r=1/4，最大步长 1/4。 |
| SC-E02 | 两步长均得 11/2，离连续二阶导数误差均为 0。 |
| SC-E03 | 边界移项后的右端 2/9、−25/9，内点 7/9、16/9；逐点与二次解及零残差核对。 |
| SC-E04 | N=5 的最大误差 6/625，在 2/5 与 3/5 处取得，小于 1/100。 |
| SC-E05 | 相邻差为 1/24、1/96，p=2，外推 3/4。三个粗细值相对外推值的差都等于 2/N²。 |
| SC-E06 | 离散解和连续样本的离散残差最大值分别 0、1/8，对连续样本误差分别 1/64、0。 |
| SC-E07 | 两次内部层分别 (7/4,7/4,5/4) 与 (21/16,13/8,17/16)，端值保持零，输入未改变。 |
| SC-E08 | 四点交替值的一步倍数为 0、−2，两步最大绝对值为 0、4。 |
| SC-E09 | 两网格的时间步为 1/64、1/256，步数 8、32，内点更新 24、224，工作量比 28/3。 |
| SC-E10 | 有理差分均为 2+h。较大 h 的浮点答等于 2+2⁻²⁶；较小 h 时 1+h 与 1 相同，差分为零，绝对误差为 2。 |
| SC-E11 | 正确版误差 1/8、1/32，比例 4。错误版值 25/32、97/256，对 3 的误差 71/32、671/256。 |
| SC-E12 | N=4、N=8 和连续解对同一合成观测的绝对差为 7/320、43/1280、3/80，均高于阈值 1/100；网格误差与此同时下降。 |

## 待核验与图谱

正式引文均已在本轮打开，位置见上表。候选 Salari、Knupp 2000 年 Sandia 报告的 [OSTI 全文端点](https://www.osti.gov/servlets/purl/759450) 返回 502，没有加入页面。制造解使用成功查读的 Knupp 章节 [SC8]。

必要前置是数值分析与程序设计基础。正文定义差分所需符号，用数列的一阶差恒定证明唯一性。数值线性代数同群的分解算法和矩阵条件数没有作为入门要求。完成门槛衔接图谱的计算科学与计算物理。本轮没有发现有证据支持的图谱关系疑点。
