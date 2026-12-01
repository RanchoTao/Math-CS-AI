# 几何深度学习审核记录

## 来源

- [GD-B] 2026-11-30（JST）实开 《Geometric Deep Learning》作者站 Introduction，核对 §1.3 的域、群作用、不变任务及等变中间层。[教材导论](https://geometricdeeplearning.com/book/introduction.html)
- [GD-G] 同日实开作者站 Graphs，核对 §5.1.1–5.1.2、式 (5.48)–(5.53) 的邻接和特征重排、全图输出、节点等变及局部聚合。[图章节](https://geometricdeeplearning.com/book/graphs.html)
- [GD-S] 同日实开 NeurIPS 的 Deep Sets 原文，核对 Theorem 2 的可数宇宙范围和 §3.1 的求和式不变架构。正文采用充分构造，无连续多重集上的普适性主张。[Deep Sets 原文](https://papers.nips.cc/paper_files/paper/2017/file/f22e4747da1aa27e363d86d40ff442fe-Paper.pdf)
- [GD-K] 同日实开 Kipf、Welling 论文，核对 §2 式 (2) 的图卷积传播，与本文自拟的共享求和层对照。[GCN 原文](https://arxiv.org/pdf/1609.02907)
- [GD-D] 同日实开 Sharp 等 DiffusionNet 的 arXiv HTML，核对 §2 曲面工作、§3.2–3.3 热算子、质量矩阵和符号、§4 Invariance、§5.4 的重采样实验。[DiffusionNet 原文](https://arxiv.org/html/2012.00888)

教材先确定对称群与任务，再在图上给共享局部层。Deep Sets 展示集合聚合，GCN 以归一化图传播处理具体架构。DiffusionNet 把几何传播及面积放到曲面算子中，并在采样改变时对照。页面用这些独立实现组织可在小图、平面点和曲面上检验的共同方法。

## 出处核对

- 节点和图输出分别指定动作。一般证明同步重排边属性，主例与一个改变邻接矩阵的反例题都用自拟数值。
- 刚体例用人工点与相对向量。纯距离对于正交群保持，包括反射。连续群的结论来自代数关系，枚举的 16 种变换仅用来核对实现。
- DiffusionNet 用正半定的弱 Laplace 矩阵与质量矩阵。本页两点例令 M=I，直接核对零频、差分模式及守恒均值。面积题只比较特定细分的平均量。

## 复核

运行 `python docs/content-research/checks/geometric-deep-learning.py`。用标准库分数、矩阵乘法和精确整数旋转检查主例与 12 题。

- 主例原节点 (6,7,0)、交换两端后 (0,7,6)，两种求和为 13。
- GD-E01–E04 核对和差表示、改变邻接后的输出 (7,6,0)、四点的两种排列均值 9/8，以及求和与均值对重复邻居的差异。
- GD-E05–E07 核对距离平方 25、相对向量 2/5 的旋转、均值相同但二阶矩不同的输入。
- GD-E08–E10 核对 √2 与 π/2、两点扩散 (3,1) 和均值 2、重采样前后加权 5/3。
- GD-E11 的两种计算顺序差为 (2,0)。GD-E12 枚举 16 种刚体／置换变换，两两距离平方和偏差 0，对原点矩的最大偏差 7。

## 待解决

- Geometric Deep Learning 的初版 arXiv HTML 入口返回 404，DiffusionNet 的 CMU PDF 候选超时。正文采用作者教材站和可读的 DiffusionNet 归档正文。[初版 HTML 候选](https://arxiv.org/html/2104.13478) [CMU PDF 候选](https://www.cs.cmu.edu/~kmcrane/Projects/DiffusionNet/DiffusionNet.pdf)
- 未发现需要报告的图谱关系疑点。
