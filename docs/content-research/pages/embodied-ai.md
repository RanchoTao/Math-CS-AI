# 具身智能（embodied-ai）

- 范围。L6，决策、控制与具身智能。交互接口、部分可观测、视觉语言动作、闭环仿真、跨域评估。
- 共同核心。任务说明输入通道、动作空间和终态条件，策略根据传感信息采取动作。应逐回合评估、报告观察权限并对目标域做留出。
- 主要差异。Kaelbling 等给状态信念递推；Habitat 指定导航条件与 SPL；ALFRED 检查对象及目标条件；RT-1 说明动作 token；Tobin 等通过训练域随机化和消融衡量迁移。所有练习和主例为本地合成情景。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [EB-P · Kaelbling 等作者存档](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) | 2026-12-01 | §3.3 Computing belief states、§3.4 Finding an optimal policy |
| [EB-H · Habitat 论文](https://arxiv.org/pdf/1904.01201) | 2026-12-01 | §4 PointGoal 的 Task definition、传感、Episode specification、Evaluation 与场景切分 |
| [EB-A · ALFRED 论文](https://arxiv.org/pdf/1912.01734) | 2026-12-01 | §3.1 Expert Demonstrations，§5.1 Task Success 和 Goal-Condition Success |
| [EB-R · RT-1 全文 HTML](https://arxiv.org/html/2212.06817) | 2026-12-01 | Figure 1(a) 与 Action tokenization，Appendix B Model Card |
| [EB-D · Tobin 等的域随机化论文](https://arxiv.org/pdf/1703.06907) | 2026-12-01 | §III.A Domain randomization 与 §IV.C Ablation study |

## 待核验

- [SayCan 候选 PDF](https://arxiv.org/pdf/2204.01691) 超过网页工具解析大小，未用为引用。
- RT-1 的 PDF 同样超过解析大小，以上表确实读过的公开 HTML 全文定位。

## 复核

运行 `python docs/content-research/checks/embodied-ai.py`。用精确分数、网格寻路和逐步状态模拟复算主例与全部 12 题。

| 项目 | 结果 |
| --- | --- |
| 主例 | 提示概率 19/50，后验 7/19 与 12/19，未到锁定阈值 |
| EB-E01–E04 | 验证观察权限；后验 3/4、9/10；两态预测 7/10、3/10；箱 5，中心 3/8，误差 3/200 |
| EB-E05–E08 | 合法动作 2；最短路 4、SPL 2/3；平均 SPL 1/2；部分完成 2/3、全任务为零 |
| EB-E09–E12 | 成功率 16/25、576/625；留出差 3/10；校准后残差 7/4；接收 A，拒绝 B，保持停止 |

## 图谱关系

必要前置为机器人学、强化学习和多模态学习，暂无直接后续。本轮未发现须报告的疑似错误。
