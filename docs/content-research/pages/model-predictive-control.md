# 模型预测控制（model-predictive-control）

- 阶段与范围。L5，决策、控制与具身智能。保留最优控制、数值分析的先修，以给定离散名义模型、滚动求解和硬约束为中心。
- 三套以上实现。Rawlings、Mayne、Diehl 从有限时域模型建立递归可行性及稳定条件；Boyd 从优化问题结构分析快速求解；Tedrake 比较状态显式转录与消元，并展示重新规划；OSQP 示例展示一个实际迭代循环。ETH Zürich 的课程范围核对了约束、名义稳定和鲁棒专题的层次。共同核心是根据当前状态构造有限时域问题，只执行首步，再处理下一状态和约束。
- 主要差异。理论教材强调末端假设；优化讲义关注稀疏结构和用时；代码示例需要检查求解状态并更新初始状态等式。本页采用严格可复算的标量模型，对鲁棒和实时保证只说明适用边界。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PC-R · Rawlings、Mayne、Diehl, Model Predictive Control](https://sites.engineering.ucsb.edu/~jbraw/mpc/MPC-book-2nd-edition-5th-printing.pdf) | 2026-11-30 | Getting Started 的硬软约束，§2.4 Assumption 2.14、末端移位与价值下降、Theorem 2.19，§2.6 末端集合条件 |
| [PC-B · Boyd, EE364b MPC slides](https://web.stanford.edu/class/ee364b/lectures/mpc_slides.pdf) | 2026-11-30 | 线性凸控制，MPC problem structure 与 Fast MPC 的热启动、近似求解 |
| [PC-T · Tedrake, Underactuated Robotics, Trajectory Optimization](https://underactuated.mit.edu/trajopt.html) | 2026-11-30 | Direct Transcription、Direct Shooting，以及 Receding-horizon MPC 的首步执行与递归可行描述 |
| [PC-O · OSQP MPC example](https://osqp.org/docs/examples/mpc.html) | 2026-11-30 | 开头的线性二次问题与 Python 示例中的 warm_starting、Check solver status、Update initial state |
| [PC-E · ETH Zürich Model Predictive Control](https://idsc.ethz.ch/education/lectures/model-predictive-control.html) | 2026-11-30 | 课程范围中的 receding horizon、constraint satisfaction、stability 和 robust MPC |

## 待核验

本页没有采用待核验条目。

## 复核

在仓库根目录运行 `python docs/content-research/checks/model-predictive-control.py`。脚本以有理数求一维限制问题、对二次目标作差分并解小型线性方程，枚举有限控制及验证约束和代价。耗时与扰动是自拟教学数据。

| 项目 | 结果 |
| --- | --- |
| 主例 | 输入 −1、−2/3；后继 1、1/3；最优代价 7、5/3，移位候选 2 |
| PC-E01–E04 | 无约束最优 −4/5、代价 104/5；一步可行域 绝对值≤8/5；消元和递推吻合；二阶矩阵行列式 20，最小代价 8/5 |
| PC-E05–E08 | 末端下降 −3/8；扰动后原移位末态 3/2 越界；松弛 1/5、代价 59/25；速率约束最优 16/25 |
| PC-E09–E12 | 跟踪权重交点 1/2；一步收紧到绝对值≤4/5；三次按时共五次；时域 1、2、3 分别有 0、1、3 个可行候选 |

## 图谱关系

本轮未发现须报告的疑似错误。无直接后续节点，鲁棒分析和状态估计仅用作同群的学习边界。
