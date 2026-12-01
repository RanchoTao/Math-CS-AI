# 物理仿真（physical-simulation）

- 阶段与范围。L5，图形学与人机交互。必要前置为数值分析、偏微分方程及计算机图形学。页面覆盖刚体接触、布料离散和网格流体。
- 共同核心。Witkin 和 Baraff 从状态、力及碰撞边界解释运动，Bridson 等将接触处理加入质量–弹簧网格，Stam 将流体推进拆成网格平流和散度修正。Box2D 和 MuJoCo 文档展示模拟步长、积分器和约束在软件中的作用。
- 主要差异。刚体采用速度跳变和持续支撑，布料还要考虑共享顶点、拉伸和剪切，流体需要控制相邻单元的散度。页面使用平移接触、简化布料边和周期网格做数学检查。所有数值为教学算例。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PS-P · Witkin Particle System Dynamics](https://www.cs.cmu.edu/~baraff/sigcourse/notesc.pdf) | 2026-11-30 | §2 Phase Space、§4.2 的成对弹簧与沿边阻尼 |
| [PS-R · Baraff 刚体接触讲义](https://www.cs.cmu.edu/afs/cs.cmu.edu/user/baraff/www/pbm/rigid2.pdf) | 2026-11-30 | §8 的法向相对速度、冲量、力臂和恢复律；§9 Resting Contact |
| [PS-C · Bridson 等的布料论文](https://graphics.stanford.edu/papers/cloth-sig02/cloth.pdf) | 2026-11-30 | §3 Cloth Model、§4 Limiting the Strain and Strain Rate、§6 Proximity and Collision Detection |
| [PS-F · Stam Stable Fluids](https://graphics.stanford.edu/courses/cs448-01-spring/papers/stam.pdf) | 2026-11-30 | §2.1 势场投影，§2.2 Method of Solution 与 Figure 2，§2.3 Periodic Boundaries |
| [PS-B · Box2D Simulation 文档](https://box2d.org/documentation/md_simulation.html) | 2026-11-30 | Simulation、Friction、Bullets 中的扫掠与 TOI、Simulation loop |
| [PS-I · MuJoCo Computation 文档](https://mujoco.readthedocs.io/en/stable/computation/index.html) | 2026-11-30 | Numerical integration 的式 (2)–(4)，与 Integrators 选项 |
| [SIGGRAPH 1997 课程索引](https://www.cs.cmu.edu/~baraff/sigcourse/) | 2026-11-30 | 核对粒子与刚体章节归属 |
| [UBC 流体课索引](https://www.cs.ubc.ca/~rbridson/fluidsimulation/) | 2026-11-30 | 已打开页面并核对 2007 与旧版入口，具体位置见待核验项 |

## 待核验

- UBC 2007 和 2006 流体讲义入口可定位，打开后未能稳定取得所需章节；页面采用本轮核对过原文位置的 Stam 论文。 [2007 PDF](https://www.cs.ubc.ca/~rbridson/fluidsimulation/fluids_notes.pdf) · [2006 PDF](https://www.cs.ubc.ca/~rbridson/fluidsimulation/2006/fluids_notes.pdf)
- 另一流体 PDF 镜像和 IIT Delhi 质量–弹簧作业入口未取到原文，未用来标注事实。 [流体镜像](https://perso.liris.cnrs.fr/nicolas.pronost/UUCourses/GamePhysics/literature/Fluid%20Simulation.pdf) · [IIT Delhi 作业](https://www.cse.iitd.ac.in/~narain/courses/1801-col865/assignments/a1-mass-spring-systems.html)

## 复核

在根目录运行 `python docs/content-research/checks/physical-simulation.py`。用精确有理数计算冲量、步进、布料受力、分段扫掠及插值。用有理数消元独立求压力，重算散度，并核对实测式收敛阶的教学数据。

| 项目 | 结果 |
| --- | --- |
| 主例 | 冲量 3 N·s、速度 3/2 和 3，总动量 6，动能由 9 降为 27/4 |
| PS-E01–E04 | 重力位置 3.1、3、3.05；弹簧能量 5/2、13/8、8/5；节点力 2、−2；两种恢复系数动能 5/2、1/4 |
| PS-E05–E08 | 线与角速度增量 (0,3)、3/2；摩擦阈值 6；薄板接触时间段 [0.05,0.06]；平流后总和 12 |
| PS-E09–E12 | 压力 (4/3,−2/3,−2/3)，投影后散度零；迎风步长上限 0.02；边长改变量 −0.15；观测阶 1 |

## 图谱关系

已核对数值分析、偏微分方程与计算机图形学三项直接前置。没有直接后续；计算物理和动画仅作范围衔接。本轮未发现须报告的疑似错误。
