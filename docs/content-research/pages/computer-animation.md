# 计算机动画审核记录

## 来源

本轮于 2026-11-30（东京时间）核对三套独立的动画教学实施。CMU 把关键帧、程序驱动与模拟放在动画技术中对照，动力学讲义给出积分次序。Stanford 从动画曲线和关节层级推进到蒙皮，并在动画与仿真课程中并列碰撞和动态模型。UC Riverside 的 CS 231 将关键帧、绑定、运动学和模拟组织在一起，再单讲刚体与变形。共同核心为时序插值、骨架姿态、蒙皮和离散状态更新。Illinois 和 Khronos 的一手文本提供双连杆、四元数符号及逆绑定的精确定位。

- [AN-C] CMU 技术动画课讲义，核对 Keyframing、3D Keyframing: setup 和 Keyframing vs. Motion Capture 的对照。2026-11-30。[原讲义](https://graphics.cs.cmu.edu/nsp/course/15464-s19/www/lectures/lec02IntroAnimation.pdf)
- [AN-D] CMU 15-462/662 的动力学与时间积分，核对 Forward Euler 对当前状态求导、摆的能量变化与 Symplectic Euler 的先速度后位置。2026-11-30。[原讲义](https://15462.courses.cs.cmu.edu/spring2023content/lectures/21_dynamics/21_dynamics_slides.pdf)
- [AN-S] Stanford CS248 Spring 2018，核对 Forward kinematics 的双连杆层级与 Linear blend skinning equation 的权重和顶点表达。2026-11-30。[原讲义](https://graphics.stanford.edu/courses/cs248-18-spring-content/lectures/13_kinematics/13_kinematics_slides.pdf)
- [AN-K] Stanford CS248 动画曲线与样条课件，核对 Animation Homework 页的时间、姿态和插值，以及 Bézier 曲线入门。2026-11-30。[原讲义](https://web.stanford.edu/class/cs248/pdf/class_05_animation_curves_and_splines.pdf)
- [AN-U] UC Riverside CS 231 Spring 2026，核对 Course Summary 及 Schedule 中关键帧和插值、绑定与运动学、基础/刚体模拟。2026-11-30。[课程页](https://www.cs.ucr.edu/~craigs/courses/2026-spring-cs-231/index.html)
- [AN-R] Kris Hauser 的 Robotic Systems，核对 2R manipulator 的 Figure 2、长度平方、余弦范围和 atan2 两支。正文沿用一般角差式。折叠且第二段更长时，未转末端朝向负轴，按该式补偿，未照搬伪代码第 4 步。脚本覆盖这一边界。2026-11-30。[教材](https://motion.cs.illinois.edu/RoboticSystems/InverseKinematics.html)
- [AN-Q] Illinois CS 418，核对 §5 轴角和 §6 Slerp 中 q 与 −q、选符号的 qlerp。2026-11-30。[原讲义](https://courses.grainger.illinois.edu/cs418/fa2025/text/quaternions.html)
- [AN-B] Khronos glTF Tutorials，核对 The skin 的逆绑定及 The joint matrices 中从各骨坐标到当前全局的两步。2026-11-30。[原教程](https://github.khronos.org/glTF-Tutorials/gltfTutorial/gltfTutorial_020_Skins.html)
- 另实开 Stanford CS248B 当前课程、Winter 2022 的 CS248 课程讲义列表及 CMU 的 2013 动画讲义，用于共同范围核查。2026-11-30。[Stanford 转介页](https://stanford-cs248b.github.io/) · [CS248B Fall 2026](https://stanford-cs248b.github.io/autumn26/) · [CS248 Winter 2022](https://gfxcourses.stanford.edu/cs248/winter22/lecture/) · [CMU 2013 讲义](https://www.cs.cmu.edu/~15464-s13/lectures/lecture3/lec03.pdf)

## 出处核对

- 关键帧定义与读法对应 [AN-K] 的 Animation Homework 和 Bezier Curves。正向运动学及世界角误区对应 [AN-S] Forward kinematics 的组合变换。
- 逆向运动学、可达性推导与原创按钮算例对应 [AN-R] 2R manipulator 的 Figure 2 和公式。采用 x 轴起算、相对肘角约定。
- 蒙皮公式用 [AN-S] Linear blend skinning equation。逆绑定误区由 [AN-B] The skin 和 The joint matrices 定位。
- q 与 −q 的区别对应 [AN-Q] §5–6。辛欧拉定义和能量误区定位 [AN-D] Forward Euler 与 Symplectic Euler。

## 复核

运行 `python docs/content-research/checks/computer-animation.py`。积分用 Fraction，三角角度用 Python 浮点和复数正向计算，标量坐标和主例第二支另以精确分数复核。

- 主例角度 (0°,90°)、(约 73.7398°,−90°) 的末端均为 (4,3)，肘分别 (4,0) 与 (28/25,96/25)。复算 2,704 个长度与整数目标组合，并核对折叠端点和原点的无限解情况。
- AN-E01 插值参数 3/8 与 1，位置 5、10。AN-E02 缓动系数 5/32、位置 5/4，端速 0；线性位置 2、端速 8。AN-E03 短弧转 +20°、中点 180°，直接平均是 0°。AN-E04 普通平均零，内积 −1，调整后单位结果 (0,0,0,1)。
- AN-E05 肘 (0,2)、末端 (1,2)。AN-E06 只有第 2、3 个目标可达，肘角 180° 和 0°。AN-E07 得 (0°,90°)、(90°,−90°)，两支回代，(3,0) 被拒绝。AN-E08 混合得 (3,5/2)，统一平移测试通过。
- AN-E09 旧能 2，显式一步为 (1,−1)、能量 5/2，辛欧拉为 (3/4,−1)、能量 13/8。AN-E10 位移 [2/5,7/10,9/10]，有符号误差 −3/20。AN-E11 试探 −3/50，投影速度 1/2，动能比 1/4。AN-E12 细步终点 39/40，粗细误差为 3/20、3/40，比值 2。
- 项目检查两条肘角分支在 11 个插值触点回到目标，末端误差小于 10⁻¹²，并拒绝距离 8 的目标。同一 t=1 下以步长 1/4、1/8 跑弹簧，脚本打印精确终态和能量。

## 待核验

- 正文来源均已核验。CMU 2023、2021 技术动画课程主页与 2024 图形学讲义列表返回 502，CMU 通用课程列表超时。实际采用上列已读课件。 [2023 主页](https://graphics.cs.cmu.edu/nsp/course/15464-s23/www/) · [2021 主页](https://graphics.cs.cmu.edu/nsp/course/15464-s21/www/) · [2024 讲义列表](https://15462.courses.cs.cmu.edu/spring2024/lectures) · [通用课程列表](https://graphics.cs.cmu.edu/courses/)

## 图谱与边界

- L4，必要前置为计算机图形学、动力系统，无直接后续。人形动作只作为骨架表示，页内主证明限定二维连杆。复杂形变、碰撞和连续体深入问题交由同群物理仿真。未发现图谱关系疑点。
