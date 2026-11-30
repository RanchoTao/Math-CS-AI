# 偏微分方程（pde）

- 阶段与范围。L5，分析与方程。使用实分析 II、测度与积分和泛函分析，讲二阶类型、一阶输运、典型线性方程和弱 Dirichlet 解。
- 共同核心。Hunter 与 Simon 都从扩散、平衡和传播模型切入，MIT 明确用主矩阵和特征线找出结构，Trench 给出矩形边界的逐模态处理。共同关心方程、所给数据和解空间是否相容。
- 主要差异。MIT 的分类课注重主系数和标准型，Simon 通过明确模型解释解的特性，Hunter 用弱形式和能量论证存在与唯一。Trench 提供矩形显式公式。本页把它们用于自拟低维问题和反演稳定性检查。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PD-H · UC Davis Notes on Partial Differential Equations](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) | 2026-11-30 | §2.3.1 Theorems 2.17–2.18、§2.5 Theorems 2.23–2.24、§4.1、§4.5、§4.6、§4.7 Theorem 4.20、§5.1.3 Example 5.6、§6.6 能量计算 |
| [PD-W · UC Davis Chapter 7 Hyperbolic Equations](https://www.math.ucdavis.edu/~hunter/pdes/ch7.pdf) | 2026-11-30 | §7.1 的 d’Alembert 行波、依赖域、初边值和能量通量 |
| [PD-S · Stanford Lectures on PDE](https://math.stanford.edu/~lms/lecs-on-pde.pdf) | 2026-11-30 | Lecture 1 的 Laplace、§4 The Heat Equation 的分离模态、§8 The Wave Equation |
| [PD-C · MIT 18.152 Lecture 15](https://ocw.mit.edu/courses/18-152-introduction-to-partial-differential-equations-fall-2011/99308a127797b9626b2d9216af24b52e_MIT18_152F11_lec_15.pdf) | 2026-11-30 | Definition 3.0.1、Theorem 3.1 的主矩阵条件 |
| [PD-T · MIT 18.152 Lecture 24](https://ocw.mit.edu/courses/18-152-introduction-to-partial-differential-equations-fall-2011/29c6f7ee914a1d804899781f9f604f49_MIT18_152F11_lec_24.pdf) | 2026-11-30 | §1 Transport Equations 的 Proposition 1.0.1 与常系数例 |
| [PD-R · Trench §12.3 矩形 Laplace 方程正文](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/12:_Fourier_Solutions_of_Partial_Differential_Equations/12.03:_Laplace%27s_Equation_in_Rectangular_Coordinates) | 2026-11-30 | 矩形 Dirichlet 解的式 (12.3.8)；本页把 y 方向反射后使用 |
| [Stanford Vasy Math 220/CME 303 syllabus](https://math.stanford.edu/~andras/220-s.pdf) | 2026-11-30 | 9 月 21、23 日及 10 月 12–19 日的教学安排，作为范围比照 |
| [UC Davis PDE 课程索引](https://www.math.ucdavis.edu/~hunter/pdes/pdes.html) | 2026-11-30 | 核对章节目录和第 7 章正式入口 |
| [MIT 18.152 讲义索引](https://ocw.mit.edu/courses/18-152-introduction-to-partial-differential-equations-fall-2011/pages/lecture-notes/) | 2026-11-30 | 核对 L15 和 L24 讲义入口 |
| [Trinity 原教材记录](https://digitalcommons.trinity.edu/mono/9/) | 2026-11-30 | 核对作者和教材题名，正文使用已核对的开放节选 |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/pde.py`。用有理数多项式和显式微分核对 Poisson 例、Neumann 相容性和弱导数。用独立数值求积复验热与波能量、波速度积分和反向模态范数，并逐项核对边值函数与显式取值。

| 项目 | 结果 |
| --- | --- |
| 主例 | u(1/2)=3/8，两侧能量均为 4/5 |
| PDE-E01–E04 | 判别式 0、2、−y；输运值 0、6、1、3/2；拼接梯度 1 与 −1/2；热模态取值 769/512 |
| PDE-E05–E09 | 热能量 π/2；波取值 3π/4、依赖区间 [−3,5]；波模态总能 π；矩形取值约 0.324027；圆周值 1 到 3 |
| PDE-E10–E12 | 零均值 Neumann 两端 −1/12、1/12；弱导数积分 2；热反演两模态增益约 2.718 和 8103.084 |

## 图谱关系

已核对实分析 II、测度与积分和泛函分析三项直接前置，以及微局部分析、几何分析、物理仿真、计算物理、科学机器学习五项直接后续。本轮未发现须报告的疑似错误。
