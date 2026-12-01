# 遍历理论审核记录

## 来源

- [ET-B] 2026-11-30（JST）实开 Lewis Bowen 的 UT Austin 讲义，核对 §12 Theorem 12.1 和 Definitions 5–6，§13 Theorem 13.1，§23 前的联合分割熵率定义，以及 Theorem 24.1。[UT Austin 讲义](https://web.ma.utexas.edu/users/lpbowen/m393c/lecture-notes.pdf)
- [ET-P] 同日实开 Terence Tao 的 UCLA 第 9 讲，核对 Theorem 2 的不变条件期望和 Theorem 3 的遍历刻画。另读第 8 讲的回归交集及第 12 讲的混合说明。[第 9 讲](https://terrytao.wordpress.com/2008/02/04/254a-lecture-9-ergodicity/) [第 8 讲](https://terrytao.wordpress.com/2008/01/30/254a-lecture-8-the-mean-ergodic-theorem/) [第 12 讲](https://terrytao.wordpress.com/2008/02/21/254a-lecture-12-weakly-mixing-systems/)
- [ET-R] 同日实开 Michael Hochman 的 Hebrew University 讲义，核对 §2.2 Theorem 2.2.2 的几乎处处反复返回。对照 Imperial 讲义 Theorem 25。[回归讲义](https://math.huji.ac.il/~mhochman/courses/ergodic-theory-2017/notes.pdf) [Imperial 对照](https://www.ma.imperial.ac.uk/~mrasmuss/ergodictheory/ErgodicTheoryNotes.pdf)
- [ET-C] 同日实开 Caltech 的课程讲义，核对 §24、Theorem 24.1 的逐点遍历定理和讨论。[Caltech 讲义](https://tamuz.caltech.edu/teaching/ma144a/lectures.pdf)
- [ET-E] 同日实开 ETH Zürich 课程排程，核对第 6 周的保测、回归与倍增，第 8 周逐点定理和 Bernoulli 移位，以及第 12–13 周的熵。另实开 Leipzig 大纲及 Bar-Ilan 的熵讲义作横向对照。[ETH 课程](https://metaphor.ethz.ch/x/2025/fs/401-2374-24L/) [Leipzig 课程](https://www.math.uni-leipzig.de/~eisner/Ergodic-Theory-SS2026.html) [Bar-Ilan 熵讲义](https://u.math.biu.ac.il/~solomyb/GRAD/15/ET/Lec6.pdf)

UT Austin 从抽象保测系统推向混合和熵；UCLA 与 Caltech 把逐点收敛和不变事件连接。Hebrew University 明确比较首次回归和无限回归。ETH 把圆周旋转、倍增和移位放在同一课程中。本页用可枚举的置换和符号过程落地这些共同点。

## 出处核对

- 定义中 T⁻¹A 始终指原像，倍增例不假设 T 有逆。整数模加法主例为自行构造，有限证明明确写出同循环的保测质量和尾项界。
- Birkhoff 的一般极限是对不变 σ-代数的条件期望，遍历时成为常数。题中有限置换的结论经过逐循环证明。
- 有限分割熵用共同细化，系统熵另对分割取上确界。习题约定底数 2，有限置换的通用熵上界与独立过程精确块熵分别处理。

## 复核

运行 `python docs/content-research/checks/ergodic-theory.py`。用分数枚举轨道、子集、联合事件和分割，多处对照理论式。

- 主例前八项均值 7/4、11/4，轨道极限 2、3，整体均值 5/2。
- ET-E01–E05 核对非保测反例、倍增原像、12 周期、枚举得到的四个不变集，以及从 4 出发的七项平均 16/7。
- ET-E06–E08 核对圆周周期、访问频率 1/4、非平凡不变集质量 1/2、两个首次返回时间 4、交集的周期振荡。
- ET-E09 枚举二元长度五的所有块，核对单事件 3/16 和两种联合事件 9/256、0。
- ET-E10–E12 复算 1.5、4.5 bit，分别验证有限分割的常数块熵和两种二元过程的三段熵 2.433834、0.811278 bit。

## 待解决

- Cambridge 概率讲义及 Manchester 的熵页超时，PNAS 原文返回 403，Sarig 的讲义入口首次返回文档目录但正文的定位读取与直接下载均失败。这些入口标为待核验，本页采用已读的原文讲义与课表。[Cambridge 候选](https://www.dpmms.cam.ac.uk/study/II/Probability%2BMeasure/2019-2020/lecture-notes-PM-1-21.pdf) [Manchester 候选](https://personalpages.manchester.ac.uk/staff/charles.walkden/magic/lecture07.pdf) [PNAS 候选](https://www.pnas.org/doi/10.1073/pnas.17.2.656) [Weizmann 课程](https://www.weizmann.ac.il/math/sarigo/ergodic-theory-course) [Sarig 讲义候选](https://www.weizmann.ac.il/math/sarigo/sites/math.sarigo/files/uploads/ergodicnotes.pdf)
- 未发现需要报告的图谱关系疑点。
