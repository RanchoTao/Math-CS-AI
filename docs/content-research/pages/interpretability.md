# 可解释性（interpretability）

- 阶段与范围。L5，安全、可信与 AI for Science。按图谱从深度学习和统计学习理论出发，写局部归因、内部机制干预与可验证的解释评估。
- 一手实现与共同核心。积分梯度论文为有基线的归因提供积分和完备性检查，LIME 对局部邻域定义可解释代理，scikit-learn 以评估集的评分差定义置换重要性。Meng 等的因果追踪用内部状态恢复检验模型内证据。共同点是在固定模型和目标之下定义参照、改变部件、度量变化。Adebayo 等和 Doshi-Velez、Kim 分别为随机化对照和评价层次补足方法依据。
- 主要差异。路径归因用梯度，代理用外部扰动和近似模型，置换用总体指标，干预向模型内部替换激活。因此分别报告适用问题、扰动边界和结论口径。色阶及总和断言仅作诊断证据。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [XI-IG · Sundararajan、Taly、Yan, Axiomatic Attribution for Deep Networks](https://proceedings.mlr.press/v70/sundararajan17a/sundararajan17a.pdf) | 2026-11-30 | §3 Our Method: Integrated Gradients 的式 (1) 与 Proposition 1，§5 Selecting a Benchmark、Computing Integrated Gradients |
| [XI-L · Ribeiro、Singh、Guestrin, LIME](https://www.kdd.org/kdd2016/papers/files/rfp0573-ribeiroA.pdf) | 2026-11-30 | local fidelity 与 global fidelity 段落，§3 的开头及 §3.2 Fidelity-Interpretability Trade-off |
| [XI-P · scikit-learn Permutation feature importance](https://scikit-learn.org/stable/modules/permutation_importance.html) | 2026-11-30 | §5.2.1 的基准减置换评分与 §5.2.3 的强相关情形 |
| [XI-R · Adebayo 等, Sanity Checks for Saliency Maps](https://proceedings.neurips.cc/paper_files/paper/2018/file/294a8ed24b1ad22ec2e7efea049b8737-Paper.pdf) | 2026-11-30 | §3 参数随机化、§3.1 视觉和定量比较、§4 数据随机化 |
| [XI-C · Meng 等，Locating and Editing Factual Associations in GPT](https://rome.baulab.info/) | 2026-11-30 | How to Locate Factual Retrieval 的受扰动与恢复机制 |
| [XI-E · Doshi-Velez、Kim, Towards A Rigorous Science of Interpretable Machine Learning](https://arxiv.org/pdf/1702.08608) | 2026-11-30 | §3.1–3.3 区分实际任务、可简化任务与功能代理指标 |

## 待核验

本页没有采用待核验条目。

## 复核

在仓库根目录运行 `python docs/content-research/checks/interpretability.py`。脚本用有理数计算路径求积、加权回归和置换，实际执行状态替换与定量比较。示例数据、权重和模型均为自拟。

| 项目 | 结果 |
| --- | --- |
| 主例 | 路径求积给出 (10,4)，原分数变化 14，完备性残差 0 |
| XI-E01–E04 | 线性归因 (6,−3)；终点归因和 12 对积分和 6；两基线给 (0,6)、(6,0)；左点与中点误差 11/4、1/8 |
| XI-E05–E07 | 代理斜率 2、截距 −1/2、均方误差 1/4；单例置换降幅 1、0；重复特征单列降 1/2，成组降 1 |
| XI-E08–E10 | 加性恢复 4/7、3/7、1，乘性单处恢复为零、联合为 1；重置余弦 −7/√65 |
| XI-E11–E12 | 三组逐图归一化均相同；忠实度 1、3/4 与任务准确率 1/2、3/4；Jaccard 1/3 |

## 图谱关系

本轮未发现须报告的疑似错误。可信人工智能为直接后续，页内说明对照实验及评价边界。
