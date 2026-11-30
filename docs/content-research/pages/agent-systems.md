# 智能体系统（agent-systems）

- 阶段与范围。L6，世界模型、智能体与数字生命。观察、约束执行、重新检查和重复评估通过本地合成库存演示。
- 共同核心。ReAct、Anthropic 的工程模式及两个评估基准都包含状态或观察、动态动作和外部反馈。成功判定需要来自环境的独立证据。
- 主要差异。ReAct 实验比较交错动作与观察，Anthropic 区分固定工作流和动态控制，AWS 详述重复请求与事务效果。τ-bench 检查终态和多次全成，AgentBoard 用轨迹进度诊断失败。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AS-R · Yao 等，ReAct 原稿](https://arxiv.org/pdf/2210.03629) | 2026-12-01 | §2 的行动、观察及状态演进 |
| [AS-A · Anthropic Engineering](https://www.anthropic.com/research/building-effective-agents) | 2026-12-01 | What are agents?，Building blocks, workflows, and agents 的 Agents，Appendix 2 工具契约 |
| [AS-W · AWS Builders’ Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) | 2026-12-01 | Reducing client complexity 的唯一键与 ACID、Same client request ID, different intent |
| [AS-T · τ-bench 作者原稿](https://arxiv.org/pdf/2406.12045) | 2026-12-01 | §2 的终态奖励、Pass^k metric 的组合估计 |
| [AS-B · AgentBoard 作者原稿](https://arxiv.org/pdf/2401.13178) | 2026-12-01 | §2.1 的状态与行动、图 2，§2.2 的 Fine-grained Progress Rate |
| [AIMA 作者目录](https://aima.cs.berkeley.edu/contents.htm) | 2026-12-01 | Chapter 2 Intelligent Agents 主题与章节入口，未用于逐条定义 |

## 待核验

无。采用的五个正文位置均在本轮重新打开。Anthropic 的旧工程路径曾跳转至上表的研究路径。

## 复核

运行 `python docs/content-research/checks/agent-systems.py`。脚本在顺序模拟环境中运行路线搜索、验证、合成转移和重新查询。分数与组合枚举复核指标。主例和 12 题均打印。原子事务与并发在页面作为假设陈述。

| 项目 | 结果 |
| --- | --- |
| 主例 | 初始 (3,1) 变为 (1,3)，响应丢失后同键返回，守恒为 4，只一次提交 |
| AS-E01–E04 | 两个相容库存位置；路线长 2 和 3；三种数量通过、库存不足、结构失败；验证前后为 (3,1) 和 (1,3) |
| AS-E05–E08 | 同键重复和冲突均无新效果，K8 后 (0,4)；按失效类型处理；已用 450 ms，剩 50 ms；自由文本不影响授权 |
| AS-E09–E12 | 最高进度 3/4，终态 1/2，成功 0；频率 3/5、3/10、9/10；两个策略相差 5 个百分点与 2 次调用；故障试验区分 0 与 1 次提交 |

## 图谱关系

必要前置为大语言模型、自动规划、软件工程。直接后续为智能体记忆系统、工具使用与程序执行、长程规划智能体、多智能体系统、自主科研系统。本轮未发现须报告的疑似错误。
