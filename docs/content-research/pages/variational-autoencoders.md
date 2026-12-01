# 变分自编码器（variational-autoencoders）

- 阶段与范围。L5，生成模型与基础模型。主题为连续潜变量模型、近似后验、重参数化、生成和诊断。
- 共同核心。Kingma 与 Welling 的原始论文、Rezende 等的独立实现和作者教程均把可学习的识别模型与潜变量生成模型结合，优化变分下界并沿随机变量求梯度。
- 主要差异。Kingma 与 Welling 的原始论文给出小批量估计和解析 Gaussian KL，Rezende 等从层次生成模型推广随机反传。作者教程区分换元、边际估计和优化问题，He 等用后验、互信息和有效维度诊断坍塌。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [VA-K · Kingma 与 Welling，Auto-Encoding Variational Bayes](https://arxiv.org/pdf/1312.6114) | 2026-11-30 | §2.2 式 (1)–(3)，§2.3、Algorithm 1，§2.4，§3 的观察似然，以及 Appendix B 的解析 KL 与 Appendix C 的似然背景 |
| [VA-R · Rezende 等，PMLR 原稿](https://proceedings.mlr.press/v32/rezende14.pdf) | 2026-11-30 | §3.1 Gaussian Backpropagation、§3.2 的位置尺度扩展，§4.1 变分目标 |
| [VA-I · Kingma 与 Welling，An Introduction to Variational Autoencoders](https://arxiv.org/pdf/1906.02691) | 2026-11-30 | §2.1、图 2.1，§2.2，§2.4.1–2.4.2，§2.5，§2.6–2.8 |
| [VA-H · He 等，Lagging Inference Networks and Posterior Collapse](https://arxiv.org/pdf/1901.05534) | 2026-11-30 | §2.2 的全坍塌与部分坍塌，§4.2 的互信息，§6.1 指标与 §6.2 的实验 |
| [Kingma 与 Welling 原稿摘要](https://arxiv.org/abs/1312.6114) | 2026-11-30 | 原稿版本、作者和摘要 |
| [Rezende 等 PMLR 论文页](https://proceedings.mlr.press/v32/rezende14.html) | 2026-11-30 | 作者、会议与识别模型摘要 |
| [VAE 教程摘要](https://arxiv.org/abs/1906.02691) | 2026-11-30 | 教程作者与正文入口 |

## 待核验

- He 等论文的 OpenReview 入口给出浏览器挑战。页面引用已打开并核对的作者 arXiv 原稿。 [OpenReview 入口](https://openreview.net/forum?id=Sy2fzU9gl)

## 复核

运行 `python docs/content-research/checks/variational-autoencoders.py`。脚本用二阶矩、分数和对数密度复核解析结果，并以固定噪声做中心差分。主例和 12 题各有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 真后验 N(1,1/2)，下界与对数边际均约 −2.265512 |
| VA-E01–E04 | 离散后验 (3/7,4/7)，下界差约 0.010310；两类重建似然；Gauss KL 为 29/8；路径梯度 (−2,3) 经差分验证 |
| VA-E05–E08 | 固定样本平均 4/3，总体期望 2；批平均 5；两条采样路线的解码均值为 1 和 2；坍塌例平均负下界 ln2 |
| VA-E09–E12 | 条件 KL 与互信息均 ln2，聚合 KL 为 0；插值输出 (−5,−7/2,−2,1)；阈值维数为 1、3，KL 和 0.46、0.57；固定生成模型的次优后验差约 1.153426 |

## 图谱关系

必要前置为变分推断和生成模型，暂无直接后续。本轮未发现须报告的疑似错误。
