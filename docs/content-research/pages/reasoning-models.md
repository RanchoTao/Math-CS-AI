# 推理模型 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Wang 等用多路径答案聚合，Lightman 等比较过程和结果监督，Snell 等按候选生成和验证计算分析推理预算，Huang 等对照有无正确性反馈的修订。共同核心是产生候选、验证、汇聚和对照。Huang 的结论按论文所评模型与任务解释。

- [RM-W Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/html/2203.11171)，核对 §2，Figure 1、答案汇聚与式 (1)。
- [RM-V Let’s Verify Step by Step](https://arxiv.org/html/2305.20050)，核对 §2.5–2.6、§3 Figure 3。
- [RM-S Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/html/2408.03314)，核对 §2 Proposer and Verifier、§3、§5.2 Figure 2。
- [RM-H Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/html/2310.01798)，核对 §2、§3.1–3.2 与 Tables 1–3。

## 待核验

[Self-Consistency PDF](https://arxiv.org/pdf/2203.11171) 超工具长度，使用实际打开的 arXiv HTML 正文。

## 复核

运行 `python docs/content-research/checks/reasoning-models.py`。主例覆盖 175/256，选中 35/64。精确复核 19/27、1/3、3 对 1 投票、27/32 多数、7/10 和 11/14、合法表达式、首错、15 次生成、13/20 修后正确率与 4 个预算候选。反馈和实验选择逐条人工核对。

## 图谱

必要前置为大语言模型、自动规划和 AI 评测，长程规划智能体为唯一直接后续。未发现需反馈的图谱疑点。
