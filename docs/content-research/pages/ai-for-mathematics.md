# AI for Mathematics（ai-for-mathematics）

- 阶段与范围。L6，安全、可信与 AI for Science。侧重形式陈述、前提与证书，加入有限构造与反例。
- 共同核心。LeanDojo、ProofNet、miniF2F 和 FunSearch 都显式规定候选如何表达、搜索或产生及怎样接受。Lean 教材补充形式证书和公理核查。
- 主要差异。ProofNet 对照自然语言和形式陈述，LeanDojo 研究可见性检索与搜索，miniF2F 针对跨系统题集。FunSearch 的核验器评价可计算构造，有效候选仍需独立上界才构成最优性结论。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [AM-L · Lean 4 教材 Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) | 2026-12-01 | §3.1–3.2 命题、类型与证明项 |
| [AM-A · Lean 4 教材 Axioms and Computation](https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/) | 2026-12-01 | §12 的 #print axioms 与 Quot.sound |
| [AM-D · Yang 等，LeanDojo](https://arxiv.org/pdf/2306.15626) | 2026-12-01 | accessible premises、novel_premises、战术交互、ReProver 评估和搜索 |
| [AM-P · Azerbayev 等，ProofNet](https://arxiv.org/pdf/2302.12433) | 2026-12-01 | §4.1 自动形式化，实验的 typecheck rate 及语义准确率 |
| [AM-M · Zheng 等，miniF2F](https://arxiv.org/pdf/2109.00110) | 2026-12-01 | 跨系统题目、测试与验证集合及基线 |
| [AM-F · Romera-Paredes 等，FunSearch 作者 PDF](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/Mathematical-discoveries-from-program-search-with-large-language-models.pdf) | 2026-12-01 | 图 1、Specification 的 evaluate、程序库和核验循环 |
| [Lean 4 Tactics](https://lean-lang.org/theorem_proving_in_lean4/Tactics/) | 2026-12-01 | §5.1 的 apply、exact 和局部目标 |
| [FunSearch 作者项目文章](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/) | 2026-12-01 | 作者介绍与原稿入口 |

## 待核验

- AlphaGeometry 的出版商链接返回不可访问的身份跳转，本页采用已读到正文的其它独立实现。 [Nature 页面](https://www.nature.com/articles/s41586-023-06747-5)

## 复核

运行 `python docs/content-research/checks/ai-for-mathematics.py`。用可读的本地 Python 程序复验受限原子逻辑、前提检索、精确组合和有限实例。没有把这套小检查器当作 Lean 内核。主例和 12 题逐项打印。

| 项目 | 结果 |
| --- | --- |
| 主例 | 证书长度 2、3；无可用边的直接尝试拒绝 |
| AM-E01–E04 | 整数选 z−1，自然数改写在 0 失败；类型应用得 R；双前提搜索最少 2/3 步；召回 1/2，首倒数 1/3 |
| AM-E05–E08 | 四证书接受两条；pass@3=4/5；题族重叠 1 降至 0；最小反例 n=10、值 121 |
| AM-E09–E12 | 逐项得 0–36 的平方序列；有效构造最优为 3；总通过 55%，分组约 88.89%、27.27%；严格依赖只允许一项 |

## 图谱关系

必要前置为定理证明与证明助手、大语言模型和神经符号 AI。暂无直接后续，本轮未发现须报告的疑似错误。
