# Normalizing Flow（normalizing-flows）

- 阶段与范围。L5，生成模型与基础模型。使用生成模型和多元微积分前置，聚焦有限复合的同维可逆流。
- 共同核心。Papamakarios 等的综述、Real NVP、MAF 和 Glow 都把基分布、可逆变换及透明的体积计算组成规范密度。Flow++ 说明这个连续密度如何与离散像素质量发生联系。
- 主要差异。Real NVP 用固定分块让两方向简便，MAF 用细粒度条件依赖并偏向快速估密度，Glow 用可逆通道矩阵改善层间混合，Flow++ 改变去量化方案及层的参数化。本页用自拟二维算例，范围止于有限层、可复验的密度和浮点误差。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [NF-P · Normalizing Flows for Probabilistic Modeling and Inference](https://www.jmlr.org/papers/volume22/19-1028/19-1028.pdf) | 2026-11-30 | §2.1 换元、§2.3.1 最大似然、§3 和 Figure 2 有限复合、§4 的连续时间引入 |
| [NF-R · Density Estimation Using Real NVP](https://arxiv.org/pdf/1605.08803) | 2026-11-30 | §3.2 Coupling layers、§3.3 Properties、§3.4–3.5 的分块和复合 |
| [NF-M · Masked Autoregressive Flow](https://proceedings.neurips.cc/paper/2017/file/6c1da886822c67822bcf3679d04369fa-Paper.pdf) | 2026-11-30 | §3.1 Autoregressive models as normalizing flows、§3.2 Relationship with Inverse Autoregressive Flow |
| [NF-G · Glow](https://proceedings.neurips.cc/paper_files/paper/2018/file/d139db6a236200b21cc7f752979132d0-Paper.pdf) | 2026-11-30 | §3.2 Invertible 1 × 1 convolution，式 (9) |
| [NF-H · Flow++](https://proceedings.mlr.press/v97/ho19a/ho19a.pdf) | 2026-11-30 | §3.1.1–3.1.2 去量化、Jensen 下界、Table 1 的 bits/dim 口径 |

## 待核验

- 页面未采用待核验条目。

## 复核

在根目录运行 `python docs/content-research/checks/normalizing-flows.py`。用有理数和矩阵复算区间、变换与行列式。用中心差分对照二维导数，以独立中点积分核对 Jensen 例中的对数期望，以 Python 双精度实际运行极端尺度的往返。

| 项目 | 结果 |
| --- | --- |
| 主例 | (1,2)→(1,5)→(1,2)，正向行列式 2，对数密度约 −5.031024 |
| NF-E01–E04 | 均匀变换质量 1/3；降序变换密度约 0.183940；三层合成行列式 −6；交替耦合输出 (4,3)，logdet 0 |
| NF-E05–E08 | 通道 (5,5)、三处绝对行列式 125；自回归输出 (2,0,6)、行列式 6；三组往返和 logdet 相消通过；差分行列式约 2 |
| NF-E09–E12 | 均值 NLL 减少约 1.306853；量化格质量 7/8、中点密度 27/32；4 bits/dim；两个尺度的往返回收值约为 0 和 1 |

## 图谱关系

本轮未发现须报告的疑似错误。节点无直接后续。提到连续流仅用来界定范围，不作为必需前置。
