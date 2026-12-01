# 基于物理的渲染（rendering）

- 阶段与范围。L5，图形学与人机交互。以真空或非参与介质中的稳态表面反射为模型，推导可见性、材质、光传输与路径采样。
- 共同核心。PBRT 的表面传输推导、Berkeley 的直接光到路径追踪、Stanford 的蒙特卡洛路径章节都把出射量拆为发射和反射，用可见性或求交连接端点，并根据采样密度作估计。
- 主要差异。PBRT 细化面积与立体角转换、路径估计器和 MIS，Berkeley 提供课程伪代码与采样策略对比，Stanford 用反弹级数解释递归和解。Kajiya 原文从表面间运输与散射建立统一方程。算例采用表面和离散小模型，可独立精算。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [RE-L · PBRT, The Light Transport Equation](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/The_Light_Transport_Equation) | 2026-11-30 | §13.1.1 式 (13.1)、Figure 13.1；§13.1.2 解析基准；§13.1.3 式 (13.2)–(13.3) 的表面形式 |
| [RE-T · PBRT, Path Tracing](https://pbr-book.org/4ed/Light_Transport_I_Surface_Reflection/Path_Tracing) | 2026-11-30 | 末端发射点采样、NEE、式 (13.7) 和紧接的吞吐量实现说明 |
| [RE-M · PBRT, Improving Efficiency](https://pbr-book.org/4ed/Monte_Carlo_Integration/Improving_Efficiency) | 2026-11-30 | §2.2 Importance Sampling、Multiple Importance Sampling 式 (2.13)–(2.14)、§2.2.4 Russian Roulette |
| [RE-R · PBRT, Radiometry](https://pbr-book.org/4ed/Radiometry,_Spectra,_and_Color/Radiometry) | 2026-11-30 | §4.1 的 Radiant Intensity、Irradiance、Radiance |
| [RE-B · Berkeley CS 184/284A Lecture 13](https://cs184.eecs.berkeley.edu/sp26/assets/lectures/13-global-illumination-path-tracing.pdf) | 2026-11-30 | BRDF、The Reflection Equation、两种 Direct Lighting Pseudocode、Path Tracing Overview |
| [RE-H · Stanford, Monte Carlo Path Tracing](https://graphics.stanford.edu/courses/cs348b-01/course29.hanrahan.pdf) | 2026-11-30 | §1.1 Solving the Rendering Equation，反射算子、递归和迭代级数 |
| [Kajiya, The Rendering Equation](https://www.cs.cmu.edu/afs/cs/academic/class/15462-s13/www/lec_slides/86kajiyaRenderingEquation.pdf) | 2026-11-30 | §1 式 (1)、§2 表面运输量及模型边界 |

## 待核验

- 无。六项选入页面的一手资料及 Kajiya 原文均打开核对。

## 复核

运行 `python docs/content-research/checks/rendering.py`。用有理数复算估计和方差，直接对射线方程与法线校验。用固定种子重跑均匀半球的均值分布，用二项分布枚举再核对两种小面积灯样本预算。脚本打印主例和所有 12 题。

| 项目 | 结果 |
| --- | --- |
| 主例 | 漫反射真值 6/5，均匀方向的选定样本 3/5 和 9/5 |
| RE-E01–E04 | 辐照度 9/2 W/m²；球交参数 3/2 和 7/2；反射比例 2/3、3/2；立体角密度 15/2 sr⁻¹ |
| RE-E05–E08 | 两箱重要性样本方差 4 与 0；均匀半球均值方差 3/400；遮挡场景抽灯方差 108 与 36；路径样本 17/5 |
| RE-E09–E12 | 轮盘赌方差 50/3；两策略 MIS 方差 3/2；小帽样本均值标准误 3/10、3/20；路径截断偏差 −1/4 |

## 图谱关系

必要前置为计算机图形学、概率论和数值分析，暂无直接后续。对动画和物理仿真的说明是同群应用。本轮未发现须报告的疑似错误。
