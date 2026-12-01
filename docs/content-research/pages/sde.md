# 随机微分方程

核验日期为 2026-12-01（JST）。

## 成熟实现

- Eberle 讲义明确给定概率空间与给定驱动的含义，再证明强解的存在和唯一性。核对 §3.1 Theorem 3.4 与线性增长说明、第 4 章 Eq. (4.1) 后的强弱解定义。[Bonn 讲义](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Andreas_Eberle/StoAn1213/StochasticAnalysisNotes1213.pdf)
- Särkkä 与 Solin 从线性扩散得到解析转移并用伴随算子推导密度方程。核对 §4.5、Example 4.5、Theorem 5.4、Eq. (5.35) 及 Examples 5.7、5.8、5.14。[Aalto 作者版教材](https://users.aalto.fi/~asolin/sde-book/sde-book.pdf)
- Higham 从积分式得到 Euler–Maruyama，并用共享 Brownian 增量衡量强误差。核对 §4 Eq. (4.3)、粗细网格增量段、§5 强弱收敛定义和 Fig. 4。[SIAM Review 作者版](https://webhomes.maths.ed.ac.uk/~dhigham/Publications/P42.pdf)

三套来源共享 Itô 积分型方程。Eberle 展开存在性和弱解概念，Särkkä 与 Solin 强调解析边缘和概率密度，Higham 侧重模拟与误差定义。本页用平移的 OU 方程做主例，强解的构造和强数值误差单独定义。

待核验候选是 Berkeley 上 Evans 讲义的历史直链，返回 404。Houston 的课程副本已打开用于候选比较。Aalto 教材第一次打开超时，后续同一 URL 的正文已打开并核对上述位置。未发现需报告的图谱关系疑点。

## 复核

`python docs/content-research/checks/sde.py` 使用标准库。主例均值 2、方差 3/4、极限方差 1；SD-E01、E02 用增量例复核；SD-E03 得漂移差商 2 并核对增长界；SD-E04 爆炸时间 1/2；SD-E05 两步均值 3/2、方差 15/16；SD-E06 多个时刻保持 (−1,1)；SD-E07 得 25；SD-E08 用多项式核对伴随展开；SD-E09 通量为零；SD-E10 细步 13/16、粗步 1、差 3/16；SD-E11 平稳方差 8/3、偏差 2/3；SD-E12 两项误差均为 1。
