# 复几何（complex-geometry）

- 范围。L6，几何与拓扑。复图、型分解、Hermitian 与 Kähler 条件、标准例与紧性结论。
- 共同核心。三套材料均以复图和外形式进入 Hermitian、Kähler 几何，使用射影空间连接局部正性和全局结构。
- 主要差异。Schnell 逐步推导复图、形式与 Fubini–Study 局部公式；Demailly 统一处理归一化、复环面及整体积分；Joyce 的课程按复流形、Kähler、Hodge 与线丛给出教学次序。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [CG-S · Schnell 教师正文](https://math.stonybrook.edu/~cschnell/pdf/notes/complex-manifolds.pdf) | 2026-12-01 | Definition 4.5、Proposition 4.6、Class 7–8 的算子与局部引理、Class 9 的 (9.5) 及 Fubini–Study、Theorem 14.3 前的商空间、𝒪(−1) 的纤维 |
| [CG-D · Demailly 作者讲义](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/mahdia.pdf) | 2026-12-01 | §0 正定与闭性、(0.2) 体积、(0.3) 非零类、(0.4) 射影度量、(0.5) 复环面、§1 的标架与 Hermitian 内积 |
| [CG-J · Joyce 课程作者主页](https://people.maths.ox.ac.uk/joyce/Nairobi2019/KahlerGeom.html) | 2026-12-01 | Synopses Lecture 1、3–6 |

## 待核验

无。所有正文引用均定位到实际所读位置。Schnell 讲义公式 (7.10) 的排版使用了 coker 字样，文内上同调定义据后续 Theorem 14.3 之前及其他例子中的正确写法采用 im。

## 复核

在含 SymPy 的 Python 环境运行 `python docs/content-research/checks/complex-geometry.py`。用确切偏导、复坐标与楔积复算，逐题打印。主例的点和半径均为自拟。

| 项目 | 结果 |
| --- | --- |
| 主例 | (1+i) 处 Hessian 系数 1/9，半径 3 的面积 9/10 |
| CG-E01–E04 | 双图坐标相乘为 1；Jacobian 行列式 1；实面积符号为正；∂̄ 系数 4、2i |
| CG-E05–E08 | 外积系数 −1；原函数导数得到 β；正定反例 dω 系数 2；w 图 16/25 拉回 1/25 |
| CG-E09–E12 | 环域面积 3/10；复环面体积 6；标架平方范数 3 与 3/2；边界项核对及一般 Stokes 证明 |

## 图谱关系

必要前置为复分析与光滑流形，直接后续为 Hodge 理论。本轮未发现须报告的疑似错误。
