# 降维与流形学习审核记录

## 来源

2026-11-30（东京时间）打开 Toronto CSC311、Stanford CS229 和 MIT 18.065 三套独立课程实施。它们都从线性投影或低秩近似提取主方向。Toronto 以重构误差分解组织步骤，Stanford 将因子分析、数据预处理和 PCA 相连，MIT 从矩阵秩和 SVD 解释最佳近似。再用 scikit-learn 作者文档核对因子分析与 Isomap，直接打开 t-SNE 原论文定位其相似度和局限。正文保留线性方向、方差条件、独特噪声和邻域评价，论证以一维式重推，例题自编。

- [DR-T] Toronto CSC311 原讲义，核对 §2.1、§3 Learning a Good Subspace、§4 The PCA Algorithm、§5 Evaluating PCA and Choosing K、§6 数值例子。2026-11-30。[讲义](https://www.teach.cs.toronto.edu/~csc311notes/dimensionality_reduction/pca.html)
- [DR-S] Stanford CS229 原讲义 Principal components analysis，核对开头归一化及后续最大投影方差、经验协方差方向。2026-11-30。[讲义](https://cs229.stanford.edu/notes2020spring/cs229-notes10.pdf) · [Stanford Factor Analysis Model 讲次](https://see.stanford.edu/Course/CS229/48)
- [DR-M] MIT 18.065 Lecture 7: Eckart-Young，核对讲次的主成分与低秩矩阵理论说明。另对照 MIT 18.650 的 PCA 讲次。2026-11-30。[18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/resources/lecture-7-eckart-young-the-closest-rank-k-matrix-to-a/) · [18.650](https://ocw.mit.edu/courses/18-650-statistics-for-applications-fall-2016/resources/lecture-9-principal-component-analysis-pca/)
- [DR-F] scikit-learn §2.5.5 Factor Analysis，核对低秩公共协方差、逐维对角噪声、载荷无需正交。2026-11-30。[官方文档](https://scikit-learn.org/stable/modules/decomposition.html#factor-analysis)
- [DR-G] scikit-learn §2.2.2 Isomap，核对邻居、图最短路和嵌入三阶段。2026-11-30。[官方文档](https://scikit-learn.org/stable/modules/manifold.html)
- [DR-V] van der Maaten 与 Hinton 原论文，核对 §3.1 Symmetric SNE、§3.3 Mismatched Tails can Compensate for Mismatched Dimensionalities 及 Discussion。2026-11-30。[原文 PDF](https://jmlr.org/papers/volume9/vandermaaten08a/vandermaaten08a.pdf) · [论文入口](https://jmlr.org/papers/v9/vandermaaten08a.html)

## 出处核对

- 「主成分分析」「解释方差比例」和主推导对应 [DR-T] §3–5。正文选择分母 n 并从一维正交性和谱展开给出最优性。
- 「因子分析」及载荷应正交的误区对应 [DR-F] §2.5.5。正文只用零均值、不相关与载荷矩阵做协方差运算。
- 「邻域嵌入」对应 [DR-G] §2.2.2 中 Isomap 的步骤；t-SNE 误区对应 [DR-V] §3.1、§3.3 的成对相似度，图距比例并非该损失的保证。
- 主例对应 [DR-T] §6 的中心化、投影与重构步骤，数值自编。主轴符号误区对应 §2.1 投影式，标签误区由 §1、§5 的定义及本页反例检验。

## 复核

运行 `python docs/content-research/checks/dimensionality-reduction.py`。脚本使用 Fraction 和整数核对协方差、重构及邻居，两个平方根只用于脚本输出浮点显示。

- 主例 μ=(0,1)、C=diag(9,4)、(3,3) 重构为 (3,1)，解释比例 9/13、平均误差 4；四条单位方向满足重构误差恒等式。
- DR-E01 均值 (3,4)，两维方差 8/3、8；DR-E02 特征值 6、2，分数 √2，重构 (1,1)，误差 2。
- DR-E03 保留至少两项，解释比例 13/14，剩余方差 1；DR-E04 奇异值平方除以 4 得 9、4、1。
- DR-E05 第二维缩放后方差 400 使主轴切换，标准化后为 1、1；DR-E06 两均值 4、28，留出中心化值 96、72。
- DR-E07 模型协方差两行为 (5,2)、(2,4)；DR-E08 双重变号保持 (7,1) 及共享协方差。
- DR-E09 图距离 4 与 ∞，直线距离 √10；DR-E10 邻居保留率 1/2 与 0。
- DR-E11 方差比例 25/26 与 1/26，精确标签结果 2/4 与 4/4；DR-E12 两组重构误差 3、1，保留率 5/6、1/6。
- 项目样例逐点重构的两轴误差为 4、9，将第二坐标乘二后新协方差 diag(9,16)。

## 待核验

- 正文无待核验。Stanford Fall 2020 一条推测文件路径无法读取，采用实开的 Stanford 正式讲义；Penn State 因子分析入口超时，未用；MIT 18.650 一条候选 PDF 资源路径也打不开，改用实际课程页面。[Stanford 候选](https://cs229.stanford.edu/notes2020fall/notes2020fall/lecture16.pdf) · [Penn State 候选](https://online.stat.psu.edu/stat505/lesson/12) · [MIT 候选](https://ocw.mit.edu/courses/18-650-statistics-for-applications-fall-2016/resources/mit18_650f16_lec19-20/)

## 图谱与边界

- L3，必要前置只有线性代数与机器学习，协方差和嵌入评价在此页给出。邻接图用简单路径定义。
- 图谱没有直接后续。表示学习与可视分析是相邻学习建议，无图谱关系疑点。
