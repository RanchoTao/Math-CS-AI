# 机器人学（robotics）

- 阶段与范围。L5，决策、控制与具身智能。讲从位姿、几何和动力学到估计、规划和反馈的接口，采用平面机械臂和合成底盘场景。
- 共同核心。Lynch 与 Park、Stanford 的 Khatib、MIT 的 Tedrake 都先固定模型和参考坐标，再建立运动、动力学或控制的可验证关系。Durrant-Whyte 与 Bailey 补充独立的定位建图和观测接口。
- 主要差异。Lynch 与 Park 用几何统一正逆运动学及构型规划，Stanford 根据关节、任务和视觉组织控制，Tedrake 明确全驱动条件并用轨迹优化处理动态约束。SLAM 教程强调联合后验、数据关联和路标的不确定性。本页用作教学的差速车、两连杆、框图和数值输入均为自拟。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [RO-M · Modern Robotics, 作者版更新预印本](https://hades.mech.northwestern.edu/images/2/25/MR-v2.pdf) | 2026-11-30 | 第 2 章 Figure 2.12；§3.3.1；第 5 章平面例与 Figure 5.3、§5.3；§6.1；§8.1.2；§9.2.2；§10.2.1、§10.2.4.1；§11.4.1；§13.3.1.2 |
| [RO-S · Stanford CS223A / ME320](https://khatib.stanford.edu/teaching/cs223a/) | 2026-11-30 | 页面范围的 Vision-based Control，课表的 Forward Kinematics、Dynamics、Joint Space Control 与 Operational Space Control |
| [RO-D · Fully-actuated vs Underactuated Systems](https://underactuated.mit.edu/intro.html) | 2026-11-30 | Feedback Cancellation on the Double Pendulum、Trajectory Tracking in State Space |
| [RO-O · Trajectory Optimization](https://underactuated.mit.edu/trajopt.html) | 2026-11-30 | Direct Collocation 的分段轨迹和动态约束，作为课外对照 |
| [RO-F · Simultaneous Localisation and Mapping (SLAM): Part I](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/Durrant-Whyte_Bailey_SLAM-tutorial-I.pdf) | 2026-11-30 | §III Figure 1、§III-B 的联合后验与预测、修正；§IV 的算法入口 |
| [Northwestern Modern Robotics 课程与书站](https://modernrobotics.northwestern.edu/nu-gm-book-resource/) | 2026-11-30 | 核验讲义章次与附属资料 |
| [MIT Underactuated Robotics 入口](https://underactuated.csail.mit.edu/underactuated.html?chapter=drake) | 2026-11-30 | 确认作者与重定向，正文由上述两章核对 |

## 待核验

- MIT 的 Manipulation 课程首页和 CMU 16-311 Qatar 课程页读取超时，未用摘要当正文；MIT 的 `robot.html` 候选地址无法访问。页面使用已核实的 MIT 单章及其他机构资料。 [Manipulation 课程](https://manipulation.mit.edu/) · [CMU 16-311](https://web2.qatar.cmu.edu/~gdicaro/16311/) · [MIT 候选页](https://underactuated.mit.edu/robot.html)

## 复核

运行 `python docs/content-research/checks/robotics.py`。重算位置、解析 Jacobian、有限差分和逆解。对力矩、估计和计时使用有理数或精确公式，对格点路线再运行 BFS 独立对照。脚本打印主例和 12 题结果。

| 项目 | 结果 |
| --- | --- |
| 主例 | 末端 (2,1)，行列式 2，速度 (0,1)，与中心有限差分相符 |
| RO-E01–E04 | 工具点世界坐标 (2,4)；两支逆解回代正确；最小范数速率 (3/5,1/5)；阻尼结果 (6/11,2/11) |
| RO-E05–E08 | 力矩 13、换给定力矩得加速度 −1；误差根 −1±i√3；位姿 (1,−0.9,π/2+0.1)；后验 (17/5,4/5) |
| RO-E09–E12 | 锚定图 (1,3,6)；A* 与 BFS 都得 5；两种时间尺度峰值对照；终点 RMSE 约 0.03536 m、0.09192 m |

## 图谱关系

必要前置为控制理论、计算机视觉、状态估计与滤波，直接后续为具身智能。本轮未发现须报告的疑似错误。
