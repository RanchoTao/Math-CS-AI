# 离线强化学习（offline-rl）

- 阶段与范围。L5，决策、控制与具身智能。使用强化学习和因果推断两项直接前置，讨论固定日志下的策略优化、支持与因果条件及独立评估。
- 共同核心。Levine 等的教程、BCQ 与 CQL 都讨论新策略和采集数据偏离导致的价值误估。Jiang 与 Li 的估计利用回报模型和日志校正，Kausik 等明确了未观测混杂时的识别限制。
- 主要差异。BCQ 约束可选动作，CQL 改变价值学习目标，FQE 和 DR 评估固定策略，混杂分析关注日志是否足以识别目标。页面以自拟有限过程和假设数据演示，未把离线数值解释成上线表现。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [OR-L · Offline Reinforcement Learning 教程](https://arxiv.org/pdf/2005.01643) | 2026-11-30 | §2.3、Theorem 2.1、§3.1 的式 (5) 与逐决策估计、§4.2–4.3 |
| [OR-B · Off-Policy Deep Reinforcement Learning without Exploration](https://proceedings.mlr.press/v97/fujimoto19a/fujimoto19a.pdf) | 2026-11-30 | §3、§3.1 外推误差，§4.1 的有限 MDP 与约束 |
| [OR-C · Conservative Q-Learning for Offline Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2020/file/0d2b2061826a5df3221116a5085a6052-Paper.pdf) | 2026-11-30 | CQL(ℋ) 式 (4)、Theorems 3.2–3.3 的策略值陈述和条件 |
| [OR-J · Doubly Robust Off-policy Value Evaluation](https://proceedings.mlr.press/v48/jiang16.pdf) | 2026-11-30 | §3.2.1、§3.2.2 式 (4)–(7)、§3.3 式 (8) 和独立性要求、§4.1 |
| [OR-K · Offline Policy Evaluation and Optimization Under Confounding](https://proceedings.mlr.press/v238/kausik24a/kausik24a.pdf) | 2026-11-30 | §1、§3 Theorem 1、§3.1 FQE and Confounded FQE |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/offline-rl.py`。用有理数精确检查路径权重、Bellman 备份、策略期望、DR 和混杂表，用中心差分验证 CQL 正则偏导，并枚举所有回合重抽样。日志数据均为课堂构造。

| 项目 | 结果 |
| --- | --- |
| 主例 | 两条前缀权重 (3/2,3)、(1/2,1/3)，逐决策与整轨迹均值 14/3、37/6 |
| OR-E01–E04 | 受限策略 (2/3,1/3,0)；不可识别目标值 −1、3；备份 9.1、2.8；行为最优 NLL 约 0.562335 |
| OR-E05–E08 | 总变差 1/2，约束最优值 1.9；CQL 偏导 (−3/4,3/4)；编程拒绝零行为概率；普通、归一、截权估计 26/3、13/3、4，ESS 2 |
| OR-E09–E12 | 直接与 DR 的单条输出 11/4、17/4，DR 期望 13/4；FQE 目标 19/5；条件/干预/加权结果 1、1/2、1；重抽 67/256 个非正结果 |

## 图谱关系

已核对强化学习和因果推断两项前置。该节点没有直接后续。本轮未发现须报告的疑似关系错误。
