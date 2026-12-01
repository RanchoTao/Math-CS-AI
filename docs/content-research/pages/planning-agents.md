# 长程规划智能体 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。ReAct 用动作观测更新上下文，ToT 比较分解、评估与分支搜索，LATS 在可回放环境内结合终点反馈与树搜索。三套实现共有的是把中间决策和成功证据分离。回报更新采用 LATS §3.2 与 Appendix A 中按同一节点计数的公式，从而规避 §4.2 回传段的下标含混。

- [PL-R ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/pdf/2210.03629)，核对 §2 与 Figure 1，理路、动作、观测和例外更新。
- [PL-T Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/html/2305.10601)，核对 §3 Thought decomposition、State evaluator 与 Algorithms 1–2。
- [PL-L Language Agent Tree Search Unifies Reasoning, Acting, and Planning in Language Models](https://arxiv.org/html/2310.04406)，核对 §3.2、§4.2 Figure 2、Appendices A–B。

## 待核验

无，三份来源的相应章节均可读。

## 复核

运行 `python docs/content-research/checks/planning-agents.py`。主例最短后缀 A→C→G 为 3，总成本 5。脚本复核回执数 2、完工时刻 7、关闭两边时总成本 6、预算 3 对 4、节点 9 对 7、回报 3/4、去重状态与净改善 1/5。定性题逐项检查模拟和终点边界。

## 图谱

必要前置是智能体系统、自动规划、推理模型，无直接后续。推理模型同在 L7 且在撰写队列稍后，教材学习依赖仍按图谱标注。未发现图谱错误。
