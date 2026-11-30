# 几何处理审核记录

## 来源

- [GP-L] 2026-11-30（JST）实开 libigl Tutorial，核对 Mesh Representation、Per-face、Laplacian、Mass Matrix、Alternative Construction Of Laplacian、Harmonic Parametrization 与 Mesh Decimation。[libigl 官方教程](https://libigl.github.io/tutorial/)
- [GP-C] 同日实开 Keenan Crane 的离散微分几何课程页，核对曲面、参数化、曲率流与稀疏方程的应用范围。[CMU 课程资料](https://www.cs.cmu.edu/~kmcrane/Projects/DGPDEC/)
- [GP-D] 同日实开 Desbrun 等论文的 Berkeley 和 Stanford 课程镜像。核对 §2 显隐式积分、§2.5 的滤波解读和体积保留讨论。[Berkeley 镜像](https://people.eecs.berkeley.edu/~jrs/meshpapers/DesbrunMeyerSchroderBarr.pdf) [Stanford 镜像](https://graphics.stanford.edu/courses/cs164-10-spring/Handouts/ImplicitFairing.pdf)
- [GP-G] 同日实开 Garland 的作者目录与 Stanford 保存的原论文。核对 §4 候选合并位置、奇异情况及 §5 的平方距离代价。[作者资料](https://www.cs.cmu.edu/~garland/quadrics/) [论文原文](https://graphics.stanford.edu/courses/cs348a-01-winter/Papers/garland-heckbert.pdf)

libigl 从数组和可运行算法出发，Crane 用离散微分几何解释曲面量。Desbrun 等比较网格平滑的时间步，Garland–Heckbert 研究折叠候选和代价。页面选共同的局部几何、稀疏能量与误差核对，再将平滑和简化分别实算。

## 出处核对

- 本页选择半正定的刚度符号。使用其他库时先核对对角符号，再将质量矩阵放进时间步。
- 固定边界的能量推导检查每个连通分量有约束，避免以全 Laplace 矩阵可逆为前提。
- 正方形扇形的边值、所有小网格和二次代价点都是自拟。参数化的面朝向只检查局部，边折叠还需考虑其它面和邻接。

## 复核

运行 `python docs/content-research/checks/geometric-processing.py`。用精确分数从坐标组装平面余切刚度、集总质量，并求二元系统。

- 主例四条中心边权重均为 1，四条外边权重为 0，中心质量 4/3、调和值 3、能量 10、残差 0。
- GP-E01–E05 核对面积和朝向、边界计数、正负 3/8 的余切权重、L 作用及合计质量 6。
- GP-E06–E08 核对显式一步 (7/4,9/4,3)、隐式结果 (22/7,10/7) 的加权守恒，以及调和解 (12/5,18/5)。
- GP-E09–E11 核对正负有符号面积、代价 2 和 0、翻面和退化。
- GP-E12 对相同起点得到中心 19/5、−9，对应能量 282/25 与 298。初始能量 42，最小 10。

## 待解决

- ETH 的 SIGGRAPH 综合讲义 PDF 超过网页提取上限，标为待核验。页面使用成功读取的独立课程和原论文。[ETH 候选](https://cgl.ethz.ch/teaching/former/cgc06/Notes/sg06-course.pdf)
- 未发现需要报告的图谱关系疑点。
