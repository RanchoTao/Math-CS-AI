# 泛函分析审核记录

## 来源

- [FA-M] 2026-11-30（JST）实开 MIT OCW 18.102 的讲次目录和 Spring 2021 完整讲义。核对基本 Banach 空间、Theorems 36、37、40、Theorems 178、180 及 Riesz 的 Theorem 184。[课程讲次](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/resources/lecture-notes/index.html) [完整讲义](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2021/8fb8d5c170f1613151aca71de21027bc_MIT18_102s21_full_lec.pdf)
- [FA-G] 同日实开 IIT Guwahati 的 MA543 讲义，核对 Proposition 2.20 商范数、Definitions 5.9–5.10 两种弱拓扑、Remark 5.11 与 Theorem 8.8 的 Hilbert 对偶。[MA543 讲义](https://fac.iitg.ac.in/rksri/MA543%20Functinal%20Analysis%20lecture%20notes%202020.pdf)
- [FA-K] 同日实开 IIT Kanpur 教师讲义，核对 §8 Theorem 8.7 的保范延拓及 §10 的弱收敛定义和反例。[IIT Kanpur 讲义](https://home.iitk.ac.in/~chavan/fa_mth405_1.pdf)
- [FA-R] 同日实开 Richard Melrose 的 MIT 第一章，核对赋范、完备定义及 Theorems 1.3–1.4。[Banach 空间章](https://math.mit.edu/~rbm/18-102-S18/Chapter1.pdf)
- [FA-E] 同日实开 ETH Zürich 课程排程和弱拓扑段落，对照弱与弱星的使用位置。另实开 Teschl 教材目录、Johns Hopkins 讲义作为课程范围对照。[ETH 课程](https://metaphor.ethz.ch/x/2025/hs/401-3461-00L/) [Teschl 教材目录](https://www.mat.univie.ac.at/~gerald/ftp/book-fa/index.html) [Johns Hopkins 讲义](https://math.jhu.edu/~js/Math637/functionalanalysis.notes.pdf)

MIT 讲义从 Baire、完备性和最小化导出基本算子定理。IIT Guwahati 把商、对偶和弱拓扑连起来。IIT Kanpur 给相同的延拓与弱收敛工具，以及可对照的具体序列。ETH 排程进一步引入反身性。页面采用共同的完备、连续、正交和弱收敛，谱理论留在相关专题。

## 出处核对

- 最近点推导明确使用 Hilbert 完备性和线性子空间闭性。复空间采用内积在第一变量线性的约定，并以两个实方向检验正交。
- 弱收敛测试全部连续线性泛函。标准基和倍增标准基两题使用同一 Riesz 表示，分别证明弱收敛和反驳逐坐标收敛足以推出弱收敛。
- 开映射问题明确检查有界、满射和目标完备性。取继承范数到值域不能自动满足完备性。

## 复核

运行 `python docs/content-research/checks/functional-analysis.py`。用分数、矩阵乘法、正交投影及多项式积分计算主例和 12 道题。

- 主例投影系数 2/9，残差与方向内积 0，距离平方 122/9。
- FA-E01–E05 核对三种有限维范数、不完备例差平方 21/1024、两个算子范数及延拓范数 2 和 4。
- FA-E06–E08 核对三个固定输入读数、恒等嵌入的两种范数以及两个投影系数 5/2、−1/2 和距离 4。
- FA-E09–E11 核对弱测试读数、失效反例的常读数 1、最小商代表 (2,−2) 和商范数 2√2。
- FA-E12 直接用多项式积分构建 Gram 矩阵，解得 (−1/6,1)，两条残差内积均为零，误差平方 1/180。

## 待解决

- Virginia Tech 讲义和 Trinity 课程索引的正文定位超时，标为待核验，当前页面由可读讲义支撑。[Virginia Tech 候选](https://personal.math.vt.edu/adeuchert/LectureNotes/FunctionalAnalysis.pdf) [Trinity 候选](https://www.maths.tcd.ie/~richardt/321/index.php?file=notes)
- 未发现需要报告的图谱关系疑点。
