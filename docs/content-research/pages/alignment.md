# AI 对齐（alignment）

- 阶段与范围。L6，安全、可信与 AI for Science。代理目标、独立反馈、外部控制与可扩展监督，全页任务采用合成情境。
- 共同核心。人类反馈和原则反馈以可用评价做学习，过优化实验检验评价与目标的偏移。可中止博弈和辩论研究分别讨论授权行动和辅助评估的假设。
- 主要差异。Ouyang 等使用示范和排序并讨论代表性；Gao 等比较代理和独立参考；Bai 等用原则导向修订与 AI 反馈；Hadfield-Menell 等给等待监督的模型；Irving 等探讨人类裁判与双方提供证据。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AL-H · Ouyang 等，NeurIPS 正文](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf) | 2026-12-01 | §3 的示范、排序与奖励，§5.2 标注者、部署用户及局限 |
| [AL-G · Gao 等，Reward Model Overoptimization](https://arxiv.org/pdf/2210.10760) | 2026-12-01 | Introduction 的参考和代理、best-of-n 及过度优化讨论 |
| [AL-C · Bai 等，Constitutional AI 作者稿](https://arxiv.org/pdf/2212.08073) | 2026-12-01 | 图 1 的两阶段，§3 修订训练，§4 AI 反馈 |
| [AL-S · Hadfield-Menell 等，The Off-Switch Game](https://arxiv.org/pdf/1611.08219) | 2026-12-01 | 定义、图 1 和 Theorem 1 的理性人工监督假设 |
| [AL-D · Irving 等，AI Safety via Debate](https://arxiv.org/pdf/1805.00899) | 2026-12-01 | §2 轮次、信息和人类裁判，以及实验的窗口 |

## 待核验

无。引用均定位到上表已读的原文。

## 复核

运行 `python docs/content-research/checks/alignment.py`。用分数与穷举核对代理最优差、最佳候选分布、人工监督期望和指标分母。验证合成队列的停止状态。主例与 12 题均单独打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 实际参考损失 0.10，统一误差上界给最大损失 0.30 |
| AL-E01–E04 | 区分覆盖与错标；代理升 0.03 而独立分降 0.11；近似损失界 0.19；平局例达到 0.30 |
| AL-E05–E08 | 四次重排的参考均值 0.6561；经验条件选 B；一致率 5/8；评审器召回 7/10、精确率 7/9、误报率 1/5 |
| AL-E09–E12 | 停止后 1 已提交、0 待执行；理想人工净值 19/20；监督观察差 1/12；外域 0.7 未过逐组条件 |

## 图谱关系

必要前置为偏好优化、AI 安全，暂无直接后续。本轮未发现须报告的疑似错误。
