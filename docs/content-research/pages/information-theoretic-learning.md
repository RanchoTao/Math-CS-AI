# 信息论学习视角（information-theoretic-learning）

- 阶段与范围。L5，学习理论与概率推断。以图谱中的信息论、统计学习理论为先修，将学习问题约化为可复算的有限联合分布。
- 四种一手实现。Dive into Deep Learning 把交叉熵与标签预测联系起来，并证明条件互信息和数据处理性质；Tishby 等给出信息瓶颈的压缩与相关性目标；Grünwald 从可解码的码长选择统计模型；Xu 和 Raginsky 用算法输入输出的互信息约束期望泛化差。共同核心是先定义概率模型与信息量，再明确哪种代价对应预测、编码或泛化。
- 主要差异。瓶颈中的 I(X;T) 针对单个输入及表示，泛化界中的 I(S;W) 针对整份训练样本及学习输出，MDL 的模型标签还需按码表实际描述。本页用有限候选和显式概率表区分这三类量，不将压缩论述推广到所有深层网络。

## 本轮打开的一手来源

| 来源 | 核验日期 | 实际核对的位置 |
| --- | --- | --- |
| [IL-CE · D2L Entropy, Cross-Entropy, and KL Divergence](https://d2l.ai/chapter_mdl-information-theory/mdl-information-theory.html) | 2026-11-30 | §37.1.2.1–37.1.2.3，式 (37.1.4)、(37.1.5)，以及 §37.1.3.1 的总体分类损失 |
| [IL-MI · D2L Mutual Information](https://d2l.ai/chapter_mdl-information-theory/mdl-mutual-information.html) | 2026-11-30 | §37.6.1.2 与 §37.6.2.1–37.6.2.2，互信息、链式法则和数据处理 |
| [IL-IB · Tishby、Pereira、Bialek, The Information Bottleneck Method](https://arxiv.org/pdf/physics/0004057) | 2026-11-30 | 式 (15) 和 effective distortion measure 原文段落 |
| [IL-D · Grünwald, A Tutorial Introduction to the Minimum Description Length Principle](https://arxiv.org/pdf/math/0406077) | 2026-11-30 | §2.2.2 Kraft 不等式、§2.4 两段 MDL、§2.4.1 数据码长 |
| [IL-G · Xu、Raginsky, NeurIPS 2017](https://proceedings.neurips.cc/paper_files/paper/2017/file/ad71c82b22f4f65b9398f76d8be4c615-Paper.pdf) | 2026-11-30 | Theorem 1 以及样本、次高斯与期望风险的限定 |
| [D2L Score-Based Comparisons](https://d2l.ai/chapter_mdl-information-theory/mdl-scores.html) | 2026-11-30 | 打开课程章节并追到交叉熵的原文页；本篇以 §37.1 定位 |
| [D2L 作者站同版互信息页面](https://d2l.smola.org/chapter_mdl-information-theory/mdl-mutual-information.html) | 2026-11-30 | 核对章节后选用实际打开的 d2l.ai 地址 |
| [NeurIPS 旧论文地址](https://papers.neurips.cc/paper/6846-information-theoretic-analysis-of-generalization-capability-of-learning-algorithms.pdf) | 2026-11-30 | 跳转到已打开的官方论文文件，正文用落地地址 |

## 待核验

本页没有采用待核验条目。

## 复核

在仓库根目录运行 `python docs/content-research/checks/information-theoretic-learning.py`。脚本用有理数枚举输入及噪声，使用联合概率与边缘乘积独立核对互信息。对数和平方根的近似保留浮点断言；所有有限例子系自拟。

| 项目 | 结果 |
| --- | --- |
| 主例 | 率 (0,1,1,2)，信息瓶颈目标约 (0,−0.132331,1,0.867669)，给定候选中选择 A |
| IL-E01–E05 | 熵 0.811278、交叉熵 1、KL 0.188722；两次翻转造成 0.143156 bit 信息损失；异或的两个单独互信息均 0；支持破缺给无穷 KL；两分组的率 1，预测代价分别约 0.811278 和 1 |
| IL-E06–E08 | MDL 总长 22、21 bit；有序序列的理想总长 5、4.245112，上取整后同为 5；Kraft 和 7/8、5/4 |
| IL-E09–E10 | 样本互信息 2、0，真值 0；枚举 16 份训练样本得到风险差 1/8，I(S;W)=ln 2，界约 0.294353 |
| IL-E11–E12 | 独立分布下预测损失 1.736966 bit；类别合并前后互信息约 0.344361、0.311278 bit |

## 图谱关系

本轮未发现须报告的疑似错误。没有直接后续节点，页内相关应用使用同群边界说明。
