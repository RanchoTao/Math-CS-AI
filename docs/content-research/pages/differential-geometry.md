# 微分几何审核记录

## 来源

- [DG-T] 2026-11-30（JST）实开 Cambridge 的 David Tong 第 3 章，核对 §3.1.1 的正定度量与曲线长度，式 (3.106) 曲率符号、式 (3.110) 坐标联络、式 (3.118)–(3.121) 的平行移动与测地线，以及平直空间和球面例。[Cambridge 讲义](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S3.html)
- [DG-G] 同日实开 Georgia Tech 教师站和第 15 讲，核对 Theorem 0.6 的唯一性及近旁的无挠、度量相容条件。另读第 16 讲的测地距离作为旁证。[教师目录](https://ghomi.math.gatech.edu/LectureNotes/) [第 15 讲](https://ghomi.math.gatech.edu/LectureNotes/LectureNotes15G.pdf) [第 16 讲](https://ghomi.math.gatech.edu/LectureNotes/LectureNotes16G.pdf)
- [DG-L] 同日实开 Sigmundur Gudmundsson 的 Lund University 课程讲义 Penn 镜像，核对第 8 章 Definition 8.1、Definition 8.4、Lemma 8.5、Proposition 8.6 中的定义、平面基的选择和坐标计算。[Lund 课程讲义](https://www.cis.upenn.edu/~cis6100/Riemann.pdf)
- [DG-S] 同日实开 Shifrin 教材的 Duke 课程镜像。核对第 2 章 Theorem 3.1、Corollary 3.2、平面和圆柱的局部等距例。[Shifrin 讲义](https://sites.math.duke.edu/~psa/cls/421/Shifrin-DG.pdf)
- [DG-E] 同日实开 ETH Zürich 课程安排，核对第 3–5 周的度量、联络、测地线、曲率，以及第 8 周的局部长度最小化。[ETH 课程](https://metaphor.ethz.ch/x/2026/fs/401-3532-08L/)

Cambridge 以张量记号构造连接和曲率，并用平面与球面对照。Georgia Tech 证明联络存在唯一，再处理测地线的速度与参数。Lund 讲义给出截面曲率的基无关性和坐标表达。Shifrin 从第一基本形式追踪局部等距，ETH 将局部对象与完备性、比较等后续问题连接。本页采用重复出现的局部计算，嵌入曲面只用于直观示例。

## 出处核对

- 采用 R(X,Y)Z=∇ₓ∇ᵧZ−∇ᵧ∇ₓZ−∇_{[X,Y]}Z。截面分子取 g(R(X,Y)Y,X)，在该符号下球面为正。
- 主推导和例题自行选择局部对角度量。保留 Γ 的导数项和乘积项，避免因坐标系选择误判曲率。
- 测地线练习分别检查速度、仿射参数与较短的同端点弧。平行移动用沿路径的协变导数检查范数。

## 复核

运行 `python docs/content-research/checks/differential-geometry.py`。复算用标准库分数、一般的二维对角度量联络组装和定点三角计算，打印主例与 12 道题的结果。

- 主例核对 f=5/4、f′=3/4，系数 −15/16、3/5，截面曲率 −1 和长度平方 29。
- DG-E01–E03 核对基变换矩阵、长度平方 8、圆柱速度平方 37 与面积 6，以及极坐标曲率抵消。
- DG-E04–E07 核对纬线长度约 4.08104857、θ 加速度约 −0.43301270、三处经线残差为零、共形平面系数、径向移动的两端范数平方 13。
- DG-E08–E10 核对曲率 −1 和 −2/5，放大度量后球面曲率从 1/9 降至 1/36，长度比为 2，非仿射加速度经重参数化变成零。
- DG-E11 的计算同时运输两向量，内积保持 16。DG-E12 的长弧、补弧分别为 3π、π，赤道残差为浮点舍入量级。

## 待解决

- Georgia 作者站的新版 PDF 访问返回 404，标为待核验。正文采用实开且定理编号明确的 Duke 课程镜像。[Georgia 站候选](https://math.franklin.uga.edu/sites/default/files/users/user317/ShifrinDiffGeo.pdf)
- 未发现需要报告的图谱关系疑点。
