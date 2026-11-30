# 隐私机器学习（privacy-ml）

- 阶段与范围。L5，安全、可信与 AI for Science。以隐私计算与机器学习为前置。范围为逐单位裁剪、随机更新、隐私预算、采样、联邦用户级保护和合成审计。
- 共同核心。Abadi 等从逐记录梯度给出裁剪和高斯更新，McMahan 等把保护单位扩为整个用户，Mironov 把同阶 RDP 累加再转换，Wang 等明确了子采样分析依赖的机制。所有保证均先约定相邻数据与输出。
- 主要差异。DP-SGD 与用户级联邦训练的贡献粒度不同。无抽样的高斯会计与无放回子采样定理的前提不同。Dwork 和 Roth 给定义与基本组合，Steinke 等解释有限审计和数学保证的证据分工。本页只分析自拟机制和预先给出的合成汇总。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [PML-D · The Algorithmic Foundations of Differential Privacy](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf) | 2026-11-30 | §2.3 Definition 2.4、Proposition 2.1、§3.5 Theorem 3.16 |
| [PML-S · Deep Learning with Differential Privacy](https://arxiv.org/pdf/1607.00133) | 2026-11-30 | §3.1 Algorithm 1，期望组大小、逐记录裁剪、在和上加噪以及隐私会计 |
| [PML-R · Rényi Differential Privacy](https://arxiv.org/pdf/1702.07476) | 2026-11-30 | Definition 4、Propositions 1、3、7，组合、转换和高斯位移的散度 |
| [PML-W · Subsampled Rényi Differential Privacy and Analytical Moments Accountant](https://proceedings.mlr.press/v89/wang19b/wang19b.pdf) | 2026-11-30 | §1 的抽样方式脚注和 Theorem 9 的无放回固定个数前提 |
| [PML-F · Learning Differentially Private Recurrent Language Models](https://arxiv.org/pdf/1710.06963) | 2026-11-30 | §1 的用户级邻接及 §2 Algorithm 1 的用户更新与裁剪 |
| [PML-A · Privacy Auditing with One (1) Training Run](https://proceedings.neurips.cc/paper_files/paper/2023/file/9a6f6e0d6781d1cb8689192408946d73-Paper-Conference.pdf) | 2026-11-30 | §1 式 (1) 后关于证明上界、审计下界与有限概率估计的说明 |

## 待核验

- 无。签入的六项一手来源均打开了原文，合成梯度、测试数值和固定权重为自拟。

## 复核

从仓库根目录运行 `python docs/content-research/checks/privacy-ml.py`。逐坐标重新计算裁剪、灵敏度和更新。预算、抽样概率、效用比例以有理数计算，RDP 转换使用自然对数，舍入到题面给定精度。脚本打印主例与全部 12 题。

| 项目 | 结果 |
| --- | --- |
| 主例 | 梯度和 (1/5,18/5)，噪声化平均 (1/6,1)，参数 (29/30,4/5) |
| PML-E01–E03 | 两种删用户变化 4 和 2，和的灵敏度界 3 和 6，编程例的平均 (3/10,−3/10) |
| PML-E04–E07 | α=4 的三步 RDP 量 3/2，候选 ε 最小约 3.035057；零参与概率约 0.364170；基本预算 (1.05,3×10⁻⁶) |
| PML-E08–E10 | 整体效用 86% 和 77%；合成审计平衡准确率 0.8；精确事件上界 0.21 |
| PML-E11–E12 | 固定权重下首末界 0.3、2.1，等权为 1；被裁剪比例 1/2 和 1/6；固定倍率时全批单步 RDP 界相同 |

## 图谱关系

必要前置为隐私计算和机器学习，直接后续为可信人工智能。本轮未发现须报告的疑似错误。
