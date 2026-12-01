# 自主科研系统 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。三项原始实现均用候选、执行反馈和后续决定组织闭环。The AI Scientist 从模板和假设生成到稿件，Agent Laboratory 从人工给定问题进入分阶段协作，AlphaEvolve 强调可执行评价器和演化档案。教学的误报推导和确认规则为本站设计。

- [AS-S The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/html/2408.06292v1)，核对 §3 与 §8 Common Failure Modes。
- [AS-L Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/html/2501.04227v1)，核对 §3.2 Plan Formulation、Running Experiments、Results Interpretation 与 §3.3 Report Writing。
- [AS-E AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/html/2506.13131v1)，核对 §2.4 Evaluation 与 §2.5 Evolution。

## 待核验

无。三项原始论文的相应正文均打开。

## 复核

运行 `python docs/content-research/checks/autonomous-science.py`。主例输出 271/1000、A、0。复核配对均值、独立误报 369/625、联合界 4/5、升级成本 12、预算余额 3、三个去重键、硬约束选择 B、确认均值 1/2、复现差 1/10。E01、E09、E11 按实验规格、封存时间和工件映射人工核验。

## 图谱

必要前置为智能体系统、AI for Science、机器学习实验设计。无直接后续，未发现需要反馈的依赖疑点。
