# 变分推断（variational-inference）

- 阶段与范围。L5，学习理论与概率推断。推导变分目标、均值场坐标更新，并比较不同随机估计和共享推断限制。
- 共同核心。Blei 等的综述和各原始算法都先指定候选族与 ELBO，再决定如何计算统计量或估计梯度。相同目标不保证每种近似族或初值能复现参考后验。
- 主要差异。Blei 等以均值场坐标更新解释基础，Ranganath 等估计得分梯度，Kucukelbir 等使用约束变换和路径梯度，Hoffman 等在有局部和全局变量的共轭模型里用子采样自然梯度。Kingma 与 Welling 说明共享识别模型的摊销处理。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [VI-B · Blei 等，Variational Inference: A Review for Statisticians](https://arxiv.org/pdf/1601.00670) | 2026-11-30 | §1 的方法比较，§2.2 式 (12)–(14)，§2.3 式 (15) 与图 1，§2.4 式 (17)–(18)、算法 1、图 2 |
| [VI-R · Ranganath 等，Black Box Variational Inference](https://proceedings.mlr.press/v33/ranganath14.pdf) | 2026-11-30 | §2 的得分梯度、蒙特卡洛估计与算法 1，§3.2 Control Variates |
| [VI-H · Hoffman 等，Stochastic Variational Inference](https://jmlr.org/papers/volume14/hoffman13a/hoffman13a.pdf) | 2026-11-30 | §2.1 局部及全局变量，§2.4 子采样、自然梯度和图 4 |
| [VI-A · Kucukelbir 等，ADVI 作者 HTML](https://arxiv.org/html/1603.00788) | 2026-11-30 | §2.3 中变换的联合密度、Jacobian 与对数变换 |
| [VI-K · Kingma 与 Welling，VAE 教程](https://arxiv.org/pdf/1906.02691) | 2026-11-30 | 卷首的 amortized inference 段，§2.1、§2.4.1–2.4.2 |
| [Stan 变换参考文档](https://mc-stan.org/docs/reference-manual/transforms.html) | 2026-11-30 | 标题与变换参考入口 |

## 待核验

- ADVI 的 JMLR 版及 arXiv PDF 能打开起始页，但后续定位报错，JMLR 的直接下载在本轮超时。完整定位采用读到正文的作者 HTML。 [JMLR PDF](https://jmlr.org/papers/volume18/16-107/16-107.pdf) · [arXiv PDF](https://arxiv.org/pdf/1603.00788)
- Blei 综述的 Columbia 镜像未作为正文定位，使用上表已读到具体位置的作者稿。 [Columbia 镜像](https://www.cs.columbia.edu/~blei/papers/BleiKucukelbirMcAuliffe2017.pdf)

## 复核

运行 `python docs/content-research/checks/variational-inference.py`。以分数算术核对归一化、矩阵逆和批量缩放，直接枚举 ELBO 及 KL，并用中心差分核对两类梯度。主例和 12 题各有输出。

| 项目 | 结果 |
| --- | --- |
| 主例 | 更新因子为 (1/3,2/3)，ELBO 从约 −0.569717 升至 −0.510826 |
| VI-E01–E04 | 精确后验间隙为零；点质量候选的正向 KL 均发散；外积模型表示精确；均值场方差 1/2，真方差 2/3 |
| VI-E05–E08 | 后更新概率约 0.715896，目标上升；得分梯度 ln3/4；路径梯度 (−2,−8)；变换密度在 y=0 达峰 |
| VI-E09–E12 | 估计全梯度 1495；共用后验成功率 1/2，摊销差 ln(5/4)；实例的下界间隙为 0.3、1.2；预测方差为 11/12 与 5/4 |

## 图谱关系

必要前置为 Bayesian 推断、最优化，直接后续为变分自编码器。本轮未发现须报告的疑似错误。
