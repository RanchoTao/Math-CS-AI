# 实分析 II｜real-analysis-2

## 来源

下列一手链接于 2026-11-30（JST）实际打开。教材的网页各章归为同一套，课程讲次也按课程归并。

| 实现 | 打开的链接与侧重 |
| --- | --- |
| [RAL]、[RAD] Jiří Lebl《Basic Analysis II》 | [作者主页](https://www.jirka.org/ra/)、[在线卷次目录](https://www.jirka.org/ra/html/ra.html)、[§7.1 Metric spaces](https://www.jirka.org/ra/html/sec_metric.html)、[§7.2 Open and closed sets](https://www.jirka.org/ra/html/sec_mettop.html)、[§7.4 Completeness and compactness](https://www.jirka.org/ra/html/sec_metcompact.html)、[§7.5 Continuous functions](https://www.jirka.org/ra/html/sec_metcont.html)、[§8.5 Inverse and implicit function theorems](https://www.jirka.org/ra/html/sec_svinvfuncthm.html)。由度量空间进入多变量分析，用收缩原理证明局部反函数，再从反函数引出隐函数。 |
| [RAM] MIT 18.101 Analysis II | [官方讲义目录](https://ocw.mit.edu/courses/18-101-analysis-ii-fall-2005/pages/lecture-notes/)、[第 2 讲资源页](https://ocw.mit.edu/courses/18-101-analysis-ii-fall-2005/resources/lecture2/)和[PDF](https://ocw.mit.edu/courses/18-101-analysis-ii-fall-2005/9fbab1cdcf1891806edaeb361c5976c3_lecture2.pdf)、[第 6 讲资源页](https://ocw.mit.edu/courses/18-101-analysis-ii-fall-2005/resources/lecture6/)和[PDF](https://ocw.mit.edu/courses/18-101-analysis-ii-fall-2005/d2c8fc5fe57cd59efc99caa048983d4c_lecture6.pdf)。课程从度量、紧致与连通接到多元微分和反函数。OCW 说明所附讲义是课堂记录。 |
| [RAC] University of Cambridge《Analysis and Topology》2024/2025 | [官方大纲](https://www.dpmms.cam.ac.uk/study/IB/AnalysisandTopology/Syllabus.pdf)。大纲 A 编排度量、收敛、完备、收缩与紧致，B.6 放入连通和道路连通，C.1 比较反函数与隐函数。 |

共同主干是用度量定义局部与极限，区分紧致和连通所给的结论，再用导数研究多元局部可逆。Lebl 把收缩原理嵌入反函数证明，MIT 讲次把拓扑基础与多元微分接在一起，Cambridge 显式划分度量、一般拓扑和 ℝⁿ 的分析。本文保留度量空间中的论证，以收缩映射的误差界连接有限维隐式分支。

## 出处核对

- 度量及开球核对 [RAL] §7.1 Definition 7.1.1 及 §7.2.1 Topology 开头。Cauchy 列和完备性核对 §7.4.1 Definitions 7.4.1、7.4.3。范数比较和相对开闭的练习选用本页实例。
- 紧致性核对 [RAL] §7.4.2 Theorem 7.4.11 的序列及开覆盖刻画、Theorem 7.4.14 Heine–Borel，以及 [RAM] 第 2 讲 Definition 1.23。闭有界误区使用离散度量构造，例子的单点覆盖是本页直接论证。
- 连通的分离定义核对 [RAL] §7.2.2 Definition 7.2.13 及后文的等价描述，限定非空子集。连通、连续像和极值的区别核对 §7.5.2–7.5.3 与 [RAM] 第 2 讲 Theorems 1.24、1.25、1.29。紧致域上一致连续定位在 [RAL] §7.5.4 Theorem 7.5.11。
- 收缩定义和完备自映射定理核对 [RAD] §8.5 Theorem 8.5.1 的证明开头。原文在反函数证明中陈述并应用 contraction mapping principle。本页从相邻距离、三角不等式、Cauchy 性推到存在唯一，并给出两个误差界。RA2-E09、RA2-E10 中的系数、区间和迭代值由本项目编写。
- 主例核对 [RAD] §8.5 反函数证明中建立闭球上的自映射、用闭球完备性应用收缩定理的位置，以及 §8.5.1 Theorem 8.5.6 的隐式求解。例子用闭区间直接证各参数有唯一合法根，并在给定基点用隐函数定理算斜率。主例的二次式及数值由本项目编写。
- 局部反函数核对 [RAD] Theorem 8.5.1 和 [RAM] 第 6 讲 Inverse Function Theorem。局部唯一性、块映射 H(x,y)=(x,F(x,y)) 与解分支核对 [RAD] Theorem 8.5.6 及证明。导数式由把恒等式 F(x,g(x))=0 逐块求导并左乘逆矩阵得到。多个根和奇异导数的反例是本页选取的直接比较。

## 复核

运行 python -X utf8 docs/content-research/checks/real-analysis-2.py。精确计算使用 Python 标准库 Fraction。对普遍命题的证明逐行检查条件及结论，脚本仅复核数值、有限见证和具体表达式。

| 对应项 | 复核方法与结果 |
| --- | --- |
| 主推导 | 逐次验证自映射、相邻差与几何级数估界。满足 Cauchy 条件后由完备性取极限，连续性给不动点，收缩不等式给唯一性。后验界以倒数第二次迭代重启同一估界。 |
| 主例 | 自映射上界 5/16，收缩常数 1/4。两步为 21/100、7959/40000。后验界 147/40000，实际差 41/40000，根 1/5 和斜率 10/11 精确核对。 |
| RA2-E01 | 枚举三点三角式，6 不通过，半单位网格与 [1,5] 一致。完整的实数范围由解析三条不等式给出。 |
| RA2-E02 | ‖(3,−4)‖₁=7、‖(3,−4)‖∞=4，有限格点核对球包含，一般式按两范数的显式定义证明。 |
| RA2-E03 | 取分数样点核对相对开集关系，核对 2/n 的首项与排除端点 0。开闭的一般证明使用交集、极限和任意半径。 |
| RA2-E04 | 三种确切 ε 检查尾项距离，任意 ε 的结论使用 N>1/ε。闭区间的完备性用实数完备和闭性逐步推出。 |
| RA2-E05 | 第 3 项索引的值 1/7 在球外，第 4 项 1/9 在球内，尾项界解析成立。紧致证明构造有限子覆盖，移除 0 的失效用所有子列的极限给出。 |
| RA2-E06 | 精确核对极值 2、10 和取值点，格点上检验 Lipschitz 上界 6。全域上界用平方差和横坐标范围证明。 |
| RA2-E07 | 两条原线段交点 (0,1)，其映射端点给区间 [−1,3] 与 [1,3]。路径由原线段片段连续拼接。 |
| RA2-E08 | 两区间跨距至少 2，在 −1、1 取等，最小 Lipschitz 常数 1/2。紧致与不连通分别由 Heine–Borel 和相对开分离证明。 |
| RA2-E09 | 不动点 1/3，两步为 3/5、11/25，先验界和实际误差同为 8/75。 |
| RA2-E10 | 核对迭代前七项为 2⁻ⁿ。第二映射中 S(1)=3/2 且 S(2)=2，验证了越界和唯一候选。一般结论由代数方程与定义推出。 |
| RA2-E11 | 导数块行列式 −5。隐式导数 (−1/5,3/5) 满足两条线性式，显式解在三个有理点回代通过。 |
| RA2-E12 | x=1/4 的两个平方根 ±1/2 代回为零，负 x 的无实根由平方非负推出。三次方程的分支由严格单调性保证唯一，逐点代入样本复核。 |
| 项目 | 两种 λ 各取三个有理根生成输入，共六组在后验误差不超过 10⁻⁵ 时停止。真根差和残差分别满足所声称的界。 |

## 待解决

- 正文无待核验条目。Tavily 返回用量上限 432，随后通过课程与教材的原始网页完成核验。尝试打开的 [University of Pennsylvania 课程入口](https://www2.math.upenn.edu/~gressman/analysis/)、[反函数讲义](https://www2.math.upenn.edu/~gressman/analysis/12-inversefuncthm.html)返回 403，[Cambridge 目录入口](https://www.dpmms.cam.ac.uk/study/IB/AnalysisandTopology/)超时。它们未用于内容；Cambridge 的官方 PDF 大纲本轮可读。
- 未发现图谱关系疑点。实分析 I 的实数完备与极限、多元微积分的全导数和链式法则足以进入教材限定的证明。抽象点集拓扑、Lebesgue 积分及具体的偏微分方程理论保留给其节点。
