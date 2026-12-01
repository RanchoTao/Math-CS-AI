# 开放式学习 v2 审核记录

## 来源与定位

本轮 2026-12-01 打开以下一手资料。Lehman–Stanley 用行为档案发动新颖性搜索，POET 同时产生环境并迁移策略，Enhanced POET 以比较策略表现刻画新环境，XLand 用程序生成训练任务与固定留出任务测量覆盖。共同核心是多样性、可学习任务与长期观察。Lehman–Stanley 的 PDF 为原文镜像，式 (1) 的求和索引与前句 k 个邻居的文字约定有出入，页面按文字定义明确取 k 项。

- [OE-N Abandoning Objectives: Evolution Through the Search for Novelty Alone](https://gwern.net/doc/reinforcement-learning/exploration/2011-lehman.pdf)，核对 §4、式 (1) 周围文字、§6.4。
- [OE-P Paired Open-Ended Trailblazer (POET)](https://arxiv.org/pdf/1901.01753)，核对 §3 的三类迭代、环境门槛和策略迁移。
- [OE-E Enhanced POET: Open-Ended Reinforcement Learning through Unbounded Invention of Learning Challenges and their Solutions](https://proceedings.mlr.press/v119/wang20l/wang20l.pdf)，核对 Figure 2 及其前后的 PATA-EC 定义。
- [OE-X Open-Ended Learning Leads to Generally Capable Agents](https://arxiv.org/html/2107.12808)，核对 §4.2 Evaluation Task Set、§6.2 Early generations 消融、§6.4.5。

## 待核验

[XLand arXiv PDF](https://arxiv.org/pdf/2107.12808) 超工具长度，实际打开 [HTML 全文](https://arxiv.org/html/2107.12808) 核对。

## 复核

运行 `python docs/content-research/checks/open-ended-learning.py`。主例算得 5/2、3/2 与增益 2/5。复核描述距离、截断、任务编号、成功率 1/2、迁移门槛、配对差 1/15、排序距离 2 和覆盖 3/4，累计新描述 4、6、6。E11 按四格设计和预算人工检查。

## 图谱

前置为人工生命、持续学习、强化学习，无直接后续。未发现需反馈的图谱疑点。
