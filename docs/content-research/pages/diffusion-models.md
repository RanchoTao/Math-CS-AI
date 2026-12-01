# 扩散模型审核记录

## 来源

- [DF-H] 2026-11-30（JST）实开 Ho、Jain、Abbeel 的原论文，核对 §2 式 (1)、(2)、(4)、(6)、(7)，§3.2 式 (11)–(12)，§3.4 式 (14) 与 Algorithms 1–2。[DDPM 原论文](https://arxiv.org/pdf/2006.11239)
- [DF-N] 同日实开 ICML 的 Nichol、Dhariwal 论文，核对 §3.2、式 (16) 与 Figure 5 的累计噪声调度对照。[改进 DDPM 论文](https://proceedings.mlr.press/v139/nichol21a/nichol21a.pdf)
- [DF-D] 同日实开 Song、Meng、Ermon 的 HTML 正文，核对 §4.1、§4.2，式 (12) 的无新噪声特例与附录 D.3 的跳步公式。[DDIM 原论文](https://arxiv.org/html/2010.02502)
- [DF-C] 同日实开 Ho、Salimans 的原论文，核对 §3.2、式 (6)、Algorithms 1–2、§4.1、Table 1 和 Figure 3 的引导强度比较。[无分类器引导论文](https://arxiv.org/pdf/2207.12598)
- [DF-M] 同日实开 MIT CSAIL 的 6.S184 课程页，核对课程简介及 Lab 2: Flow Matching and Score Matching。[MIT 课程](https://diffusion.csail.mit.edu/2026/index.html)

原始 DDPM 建立离散高斯链、后验和噪声学习。改进论文比较调度，DDIM 把学习与反向离散路径区分开，无分类器引导论文比较有条件和无条件的预测。MIT 课程把相关方法放进流匹配和分数匹配的大纲。本页以它们共有的噪声尺度、条件预测和从噪声向数据推进为主线。

## 出处核对

- 主推导将两条高斯因子配方。正文分别标明一步系数和累计系数，t=1 的先验退化在 DF-E04 处理。
- DDIM 的论文用 α 表示累计量，本页统一写 ᾱ。只演示确定性跳步，噪声预测保持不变用于手算回代。
- 无分类器引导保留原论文混合方向，本页以 s=1+w 改写并验证 s=0、1 两端。实验例使用自拟离散数据和模式计数。
- 终端高斯近似只比较人工双点数据的矩。采样输出与训练条件均值分开检查。

## 复核

运行 `python docs/content-research/checks/diffusion-models.py`。用分数、精确平方根和标准库复算例题及 12 道题。

- 主例 x₂=4/5，后验均值 229/160、方差 63/256。精度配方和噪声形式得到同一均值。
- DF-E01–E04 复核边际方差 3/5、信噪比、目标损失 9/16、退化点质量和两步后验精度 256/63。
- DF-E05–E08 复核指定噪声输出 0.43909325835、最小平方风险 3/4、Gaussian 条件目标 1、DDIM 跳步 19/20 和干净值回代。
- DF-E09–E12 复核插值和外推结果、批均方损失 5/16、终点二阶矩 28/25 与 7/4，以及两个样本集的命中率和覆盖率。

## 待解决

- DDIM 的 arXiv PDF 超出网页提取大小限制，OpenReview 会议版触发访问验证，两个入口标为待核验。已核对同一论文的 arXiv HTML 原文。[PDF 候选](https://arxiv.org/pdf/2010.02502) [OpenReview 候选](https://openreview.net/forum?id=St1giarCHLP)
- 未发现需要报告的图谱关系疑点。
